import torch
import time
from rhizome import Evolve, MetabolicOptimizer, start_visualizer

# 1. Start Visualizer Dashboard
start_visualizer()

# 2. Initialize Substrate
model = Evolve(input_size=2, output_size=1)
metabolic_opt = MetabolicOptimizer(model, lr=0.01)

# Synthetic Problem: XOR (Non-linear)
inputs = torch.tensor([[0,0], [0,1], [1,0], [1,1]], dtype=torch.float32)
targets = torch.tensor([[0], [1], [1], [0]], dtype=torch.float32)

print("Substrate initialized. Visit http://localhost:5000 to see evolution.")

for epoch in range(5000): # More epochs for a longer 'life'
    outputs = model(inputs)
    loss = torch.nn.functional.mse_loss(outputs, targets)
    
    metabolic_opt.step(loss)
    
    if epoch % 20 == 0:
        time.sleep(0.1) # Slower for cinematic effect
        print(f"Epoch {epoch} | Loss: {loss.item():.4f} | Nodes: {len(model.nodes)}", end='\r')

# 3. Save the evolved brain
model.save_skeleton("xor_rhizome.json")
print("\nEvolved brain saved as xor_rhizome.json")
print("Visualizer is still live at http://localhost:5000")
input("Press ENTER to terminate the substrate...")
