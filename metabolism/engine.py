import logging
from core.dna import DNA

class MetabolismEngine:
    """
    Processes file data into ATP (Energy) based on DNA traits.
    """
    def __init__(self, dna: DNA):
        self.dna = dna
        self.energy = 50.0  # Initial energy (max 100.0)
        self.is_starving = False
        self.latency_multiplier = 1.0

    def process_file(self, file_meta: dict) -> float:
        """
        Eats a file and returns the ATP gained.
        Size and age influence the energy yield.
        """
        # Base energy from size (scaled up for IMPACT)
        base_yield = min(file_meta['size'] / 512, 15.0) 
        
        # Age multiplier: older files are much more "rich"
        age_bonus = max(1.0, min(file_meta['age'] / 1800, 3.0))
        
        atp_gained = base_yield * age_bonus * self.dna.voracity
        self.energy = min(100.0, self.energy + atp_gained)
        
        logging.info(f"Consumed {file_meta['name']} -> Gained {atp_gained:.2f} ATP. Current Energy: {self.energy:.2f}")
        return atp_gained

    def tick(self, ram_usage: float) -> bool:
        """
        Perform one metabolic cycle. 
        If energy is 0, it consumes RAM (simulated by increased metabolic cost).
        Returns True if alive, False if dead.
        """
        cost = self.dna.metabolic_rate
        
        # Resource-linked Latency: 
        # High energy = 1.0 (fast), Low energy = up to 5.0 (slow)
        self.latency_multiplier = max(1.0, 5.0 - (self.energy / 20.0))

        if self.energy <= 0:
            self.is_starving = True
            cost *= 3.0 # Biological penalty for starvation
        else:
            self.is_starving = False

        self.energy -= cost
        
        if self.energy < -50.0: # Buffer before total death
            return False
        return True
