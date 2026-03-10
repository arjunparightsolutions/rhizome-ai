from dataclasses import dataclass, asdict
import random

@dataclass
class DNA:
    """
    Defines the behavioral traits and metabolic parameters of Mycelium-FS.
    """
    voracity: float  # How much energy it gains from files (multiplier)
    metabolic_rate: float  # Energy consumed per tick
    mutation_chance: float  # Probability of DNA change per generation
    risk_appetite: float  # tendency to eat larger/older files
    longevity: int  # Max ticks before natural death
    generation: int = 1
    # Neural Weights: [Energy, CPU_Temp, File_Count] mapped to [Eat, Move, Hibernate]
    synaptic_map: list = None 

    def __post_init__(self):
        if self.synaptic_map is None:
            # 3 inputs x 3 outputs matrix
            self.synaptic_map = [[random.uniform(-1, 1) for _ in range(3)] for _ in range(3)]

    @classmethod
    def create_random(cls):
        return cls(
            voracity=random.uniform(0.5, 2.0),
            metabolic_rate=random.uniform(0.1, 0.5),
            mutation_chance=0.1,
            risk_appetite=random.uniform(0.1, 1.0),
            longevity=random.randint(500, 2000)
        )

    def to_dict(self):
        return asdict(self)
