# Rhizome: Self-Morphing Neural Substrate

Rhizome is a self-evolving neural network library built on PyTorch. Unlike static models with fixed layers, Rhizome **grows** its own architecture during training.

### Why 'Skeleton Innovation' is the key to AGI?
Standard AGI attempts focus on scaling fixed architectures (Transformers). Rhizome focuses on **Autopoiesis**—the ability of a system to produce and maintain itself. By allowing the network topology to evolve autonomously based on loss signals, Rhizome can 'discover' specialized sub-structures for complex tasks that human engineers might never design.

## Quick Start

```python
from rhizome import Evolve, MetabolicOptimizer

# Initialize a starting skeleton
model = Evolve(input_size=128, output_size=10)
optimizer = MetabolicOptimizer(model)

# Training loop
for data, target in loader:
    output = model(data)
    loss = criterion(output, target)
    optimizer.step(loss) # Model internally decides to Grow/Decay
```

## Features
- **Dynamic Graph Updates**: Morph topology without breaking gradients.
- **Hardware Agnostic**: Automatic `.to('cuda')` handling for dynamic components.
- **Topological Serialization**: Export weights + the 3D map of the graph.
