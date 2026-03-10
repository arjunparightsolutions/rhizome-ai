import torch
import time
import math
from rhizome import Evolve, MetabolicOptimizer, start_visualizer

# 1. Start Visualizer Dashboard (Genius V2)
start_visualizer()

# 2. Initialize Substrate
# We are challenging Rhizome to solve a periodic wave problem
# Standard MLPs struggle with this without manual architecture tuning
model = Evolve(input_size=1, output_size=1)
metabolic_opt = MetabolicOptimizer(model, lr=0.01, growth_threshold=0.005)

# Synthetic Problem: Periodic Wave Approximation
# f(x) = sin(x) + 0.5 * sin(3x)
x_train = torch.linspace(0, 2 * math.pi, 100).view(-1, 1)
y_train = torch.sin(x_train) + 0.5 * torch.sin(3 * x_train)

print("--- RHIZOME RESEARCH PROTOCOL ACTIVATED ---")
print("Target: Multi-frequency Wave Approximation")
print("Visit http://localhost:5000 to observe 'Oscillator' neuron recruitment.")

try:
    for epoch in range(5000):
        outputs = model(x_train)
        loss = torch.nn.functional.mse_loss(outputs, y_train)
        
        metabolic_opt.step(loss)
        
        if epoch % 20 == 0:
            time.sleep(0.05)
            # Find specialized neurons to report
            osc_count = list(model.node_types.values()).count("Oscillator")
            print(f"Epoch {epoch} | Loss: {loss.item():.6f} | Nodes: {len(model.nodes)} | Oscillators: {osc_count}", end='\r')

    print("\n\n--- EVOLUTION COMPLETE ---")
    model.save_skeleton("genius_substrate.json")
    print("Persistent visualizer at http://localhost:5000")
    input("Press ENTER to conclude research...")

except KeyboardInterrupt:
    print("\nEvolution halted by user.")
