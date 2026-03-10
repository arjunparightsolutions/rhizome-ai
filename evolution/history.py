class GenerationHistory:
    """
    Tracks the lineage and success of Mycelium-FS generations.
    """
    def __init__(self):
        self.history = []

    def record(self, dna_dict, ticks_survived):
        self.history.append({
            "dna": dna_dict,
            "survival": ticks_survived
        })

    def get_summary(self):
        return f"Total Generations: {len(self.history)}"
