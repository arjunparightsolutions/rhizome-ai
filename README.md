# Rhizome AI: The Self-Morphing Neural Substrate

Rhizome is a revolutionary, self-evolving neural network library built on PyTorch. Unlike traditional deep learning models that rely on fixed architectures (like static layers in Transformers or CNNs), Rhizome **grows its own topology** during training. It is inspired by the biological concept of **Autopoiesis**—the capability of a system to produce and maintain itself.

![Rhizome GUI Connection Overview](test.png)
*Visualizing the dynamic connection between nodes and output.*

## 🧬 What is Rhizome?

At its core, Rhizome treats a neural network not as a rigid matrix, but as a living substrate. It starts with a minimal "skeleton" and, based on the loss signals it receives, decides where to add new neurons (Oscillators, Filters, etc.) or prune inefficient connections. This allows the network to "discover" specialized architectures that are optimized for specific tasks without human intervention.

## ⚖️ Merits vs. Demerits

### Merits
- **Architectural Discovery**: Automatically finds the best sub-structures for a problem, often outperforming human-designed "static" models in niche tasks.
- **Efficiency**: Only grows where necessary. Instead of massive, dense layers, Rhizome creates sparse, efficient graphs.
- **Dynamic Adaptation**: Can adapt to shifting data distributions by regrowing or pruning parts of its brain in real-time.
- **Hardware Agnostic**: Built on PyTorch, it seamlessly handles GPU (CUDA) acceleration even as the graph changes.

### Demerits
- **Training Stability**: Because the topology changes, traditional learning rates and optimizers need careful tuning (managed by the `MetabolicOptimizer`).
- **Initial Overhead**: The logic required to manage graph growth and decay adds a small computational overhead compared to static matrix multiplications.
- **Complexity**: Debugging a self-morphing graph is more complex than debugging a fixed layer stack.

## 🚀 Why This Matters

### For Developers
Rhizome removes the "black box" of architecture search. Instead of manually testing 50 different layer configurations, developers can seed a Rhizome substrate and let it evolve the solution. It’s perfect for AGI research, robotics, and complex signal processing.

### For Current Systems
Current AI systems are "frozen" once trained. Rhizome-based systems are "liquid." They can continue to evolve and adapt after deployment, making them ideal for edge computing and long-term autonomous agents.

## 🛠️ Installation & Usage

### 💻 For Developers

**Prerequisites**: Python 3.8+, PyTorch 2.0+

1. **Clone and Install**:
   ```bash
   git clone https://github.com/arjun-p-a/rhizome-ai.git
   cd rhizome-ai
   pip install -e .
   ```

2. **Quick Start Snippet**:
   ```python
   from rhizome import Evolve, MetabolicOptimizer
   import torch

   # Initialize a self-morphing substrate
   model = Evolve(input_size=128, output_size=10)
   optimizer = MetabolicOptimizer(model, lr=1e-3)

   # Standard PyTorch-like loop, but with meta-evolution
   for data, target in loader:
       output = model(data)
       loss = torch.nn.functional.mse_loss(output, target)
       
       optimizer.step(loss) # Model internally decides to Grow, Decay, or Prune
   ```

### 🖥️ For Non-Developers

If you just want to see Rhizome in action, you can run the provided example GUI which visualizes the growth in real-time.

1. **Install Dependencies**:
   Ensure you have Python installed, then run:
   ```bash
   pip install torch torchvision torchaudio numpy matplotlib
   ```

2. **Run the Visualization**:
   ```bash
   python examples/genius_rhizome.py
   ```
   You will see a window reflecting the state of the neural substrate as it processes data, similar to the image below:

![Rhizome Substrate Nodes](test2.png)
*Detailed view of the neural substrate nodes and their interactions.*

## 🗺️ Roadmap
- [ ] Integration with Reinforcement Learning environments.
- [ ] Distributed growth across multiple GPUs.
- [ ] Web-based dashboard for remote substrate monitoring.

---
*Created by Arjun P A - Pushing the boundaries of Autopoietic AI.*
