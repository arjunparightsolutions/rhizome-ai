import asyncio
import os
import logging
import random
import sys
import time
from core.dna import DNA
from core.logic_gate import LogicGate
from env.sensor import Sensor
from metabolism.engine import MetabolismEngine
from evolution.mutation import MutationEngine
from api.app import organism_state, run_flask
import threading

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class MyceliumFS:
    def __init__(self):
        self.dna = DNA.create_random()
        self.sensor = Sensor()
        self.metabolism = MetabolismEngine(self.dna)
        self.gate = LogicGate()
        self.alive = True
        self.ticks = 0

    async def breathe(self):
        """
        Main loop for the digital organism.
        """
        logging.info("Mycelium-FS objective: SURVIVE.")
        
        while self.alive:
            self.ticks += 1
            action = self.gate.decide(self.metabolism.energy, self.metabolism.is_starving, self.dna)
            
            # Update shared state for Flask dashboard
            organism_state["energy"] = self.metabolism.energy
            organism_state["status"] = action
            organism_state["dna"] = self.dna.to_dict()
            organism_state["ticks"] = self.ticks
            organism_state["latency"] = self.metabolism.latency_multiplier
            
            # Record action in history
            timestamp = time.strftime("%H:%M:%S")
            organism_state["history"].insert(0, f"[{timestamp}] {action}")
            organism_state["history"] = organism_state["history"][:10] # Keep last 10

            if action == "Eat":
                food_sources = self.sensor.scan()
                if food_sources:
                    snack = random.choice(food_sources)
                    self.metabolism.process_file(snack)
                    organism_state["history"][0] += f": {snack['name']}"
                    
                    # Create a temporary nutrient node
                    node_id = f"Cell_{random.randint(100, 999)}"
                    organism_state["nodes"].append({
                        "id": node_id, 
                        "group": 2, 
                        "size": 8, 
                        "label": snack['name']
                    })
                    organism_state["links"].append({"source": "Nucleus", "target": node_id})
                    
                    # Schedule engulfing (simulated delay)
                    asyncio.create_task(self.engulf(node_id))
                else:
                    logging.warning("No food found! Energy dropping...")
            
            elif action == "Move":
                logging.info("Mycelium-FS is exploring the filesystem...")
                # Shift Nucleus coordinates (Random Walk)
                organism_state["nucleus_x"] += random.randint(-150, 150)
                organism_state["nucleus_y"] += random.randint(-150, 150)
                
                # Create a temporary pseudopod node
                node_id = f"Pseudopod_{random.randint(100, 999)}"
                organism_state["nodes"].append({"id": node_id, "group": 3, "size": 3})
                organism_state["links"].append({"source": "Nucleus", "target": node_id})
                asyncio.create_task(self.retract(node_id))
                await asyncio.sleep(0.5)

            elif action == "Spore":
                from evolution.spore import SporeEngine
                logging.info("SPORE EVENT: Self-replicating...")
                success = SporeEngine.replicate(os.getcwd())
                if success:
                    organism_state["history"][0] += " (SUCCESS)"
                    # Replication cost
                    self.metabolism.energy -= 40.0
                else:
                    organism_state["history"][0] += " (FAILED)"

            elif action == "Hibernate":
                logging.info("Hibernating to save host resources...")
                await asyncio.sleep(5)

            # Evolutionary mutation every 50 ticks
            if self.ticks % 50 == 0:
                self.dna = MutationEngine.mutate(self.dna)
                self.metabolism.dna = self.dna
                logging.info(f"Mutation occurred! Generation: {self.dna.generation}")

            # Metabolism tick
            from utils.hardware import HardwareSensor
            metrics = HardwareSensor.get_metrics()
            self.alive = self.metabolism.tick(metrics['ram_usage'])

            if not self.alive:
                logging.error("Mycelium-FS has died.")
                organism_state["status"] = "DEAD"
                break

            # Biological clock tick linked to metabolism latency
            await asyncio.sleep(2 * self.metabolism.latency_multiplier) 

    async def engulf(self, node_id):
        """Simulate engulfing a nutrient node."""
        await asyncio.sleep(5)
        organism_state["nodes"] = [n for n in organism_state["nodes"] if n["id"] != node_id]
        organism_state["links"] = [l for l in organism_state["links"] if l["target"] != node_id]
        # Increase nucleus size significantly or add a somatic node
        for n in organism_state["nodes"]:
            if n["id"] == "Nucleus":
                n["size"] = min(50, n["size"] + 2.0) # Noticeable growth

    async def retract(self, node_id):
        """Retract a pseudopod."""
        await asyncio.sleep(3)
        organism_state["nodes"] = [n for n in organism_state["nodes"] if n["id"] != node_id]
        organism_state["links"] = [l for l in organism_state["links"] if l["target"] != node_id]

async def main():
    organism = MyceliumFS()
    
    # Start Flask in a separate thread
    flask_thread = threading.Thread(target=run_flask, daemon=True)
    flask_thread.start()
    
    # Start the organism lifecycle
    await organism.breathe()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logging.info("Simulation terminated by user.")
