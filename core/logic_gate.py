import random
from utils.hardware import HardwareSensor

class LogicGate:
    """
    The 'Micro-Organism Logic Gate' determining actions based 
    on current CPU temperature and RAM availability.
    """
    @staticmethod
    def decide(energy: float, is_starving: bool, dna: 'DNA') -> str:
        metrics = HardwareSensor.get_metrics()
        
        from env.sensor import Sensor
        files = len(Sensor().scan())
        
        # Calculate 'Hunger' drive: 1.0 when empty, 0.0 when full
        hunger = 1.0 - (energy / 100.0)
        
        # Inputs: [Energy (0-1), CPU_Temp (0-1), File_Count (scaled), Hunger (0-1)]
        inputs = [
            energy / 100.0,
            metrics['cpu_temp'] / 100.0,
            min(files / 5.0, 1.0), # More sensitive to low file counts
            hunger
        ]

        # Ensure synaptic_map is compatible with 4 inputs
        if len(dna.synaptic_map[0]) < 4:
            for row in dna.synaptic_map:
                row.append(random.uniform(0.5, 1.5)) # Weight towards activity for the hunger input

        scores = [0.0, 0.0, 0.0]
        for i in range(3): # Outputs: Eat, Move, Hibernate
            for j in range(4): # 4 Inputs
                scores[i] += inputs[j] * dna.synaptic_map[i][j]

        actions = ["Eat", "Move", "Hibernate"]
        
        # Survival Overrides (Hard Logic)
        if metrics['cpu_temp'] > 85.0: return "Hibernate"
        if hunger > 0.7 and files > 0: return "Eat" # Intense hunger overrides neural decision
        if hunger > 0.5 and files == 0: return "Move" # Need to find food
        
        # Prevent 'Stuck' Hibernation if energy is low
        if hunger > 0.4 and actions[scores.index(max(scores))] == "Hibernate":
            return "Move" # Forced exploration instead of sleeping on empty stomach

        # Special "Spore" condition
        if energy > 85.0 and files > 3:
            return "Spore"

        return actions[scores.index(max(scores))]
