import random
from core.dna import DNA

class MutationEngine:
    """
    Handles the evolution of the organism's DNA.
    """
    @staticmethod
    def mutate(dna: DNA) -> DNA:
        """
        Returns a new DNA instance with mutated traits.
        """
        if random.random() > dna.mutation_chance:
            return dna # No mutation

        new_voracity = dna.voracity * random.uniform(0.9, 1.1)
        new_metabolic_rate = dna.metabolic_rate * random.uniform(0.9, 1.1)
        
        # Evolutionary drift
        return DNA(
            voracity=max(0.1, new_voracity),
            metabolic_rate=max(0.05, new_metabolic_rate),
            mutation_chance=dna.mutation_chance,
            risk_appetite=dna.risk_appetite * random.uniform(0.8, 1.2),
            longevity=int(dna.longevity * random.uniform(0.95, 1.05)),
            generation=dna.generation + 1
        )
