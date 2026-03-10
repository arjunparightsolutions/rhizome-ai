import torch
import torch.nn as nn
import networkx as nx
import json
import uuid

class Evolve(nn.Module):
    """
    Rhizome Evolve V2.1: A true graph-based neural substrate.
    Purged of architectural 'idiotisms'.
    """
    def __init__(self, input_size, output_size):
        super(Evolve, self).__init__()
        self.input_size = input_size
        self.output_size = output_size
        
        # We use ModuleDict to allow dynamic growth without breaking the computational graph
        self.nodes = nn.ModuleDict({
            "input": nn.Linear(input_size, 16),
            "output": nn.Linear(16, output_size)
        })
        
        # Internal state tracking
        self.topology = nx.DiGraph()
        self.node_types = {"input": "Integrator", "output": "Integrator"}
        
        self.topology.add_node("input", type="input", size=16)
        self.topology.add_node("output", type="output", size=output_size)
        self.topology.add_edge("input", "output")
        
        self.device = torch.device("cpu")

    def forward(self, x):
        """
        True Topological Propagation.
        Supports complex branching, merging, and specialized activations.
        """
        # 1. Get execution order
        try:
            order = list(nx.topological_sort(self.topology))
        except nx.NetworkXUnfeasible:
            # Cycle detected (shouldn't happen in DiGraph for Feedforward)
            order = list(self.topology.nodes())

        # 2. State storage for manifold integration
        activations = { "input": x }
        
        # 3. Traverse the substrate
        for node_id in order:
            if node_id == "input":
                # Initial transformation from input tensor
                activations["input"] = self.apply_activation("input", self.nodes["input"](x))
                continue
            
            # Aggregate inputs from all parent nodes
            parents = list(self.topology.predecessors(node_id))
            if not parents: continue
            
            # Sum inputs (Manifold Integration)
            node_input = torch.zeros_like(activations[parents[0]])
            for p in parents:
                node_input = node_input + activations[p]
                
            # Compute this node's activation
            if node_id in self.nodes:
                raw_out = self.nodes[node_id](node_input)
                activations[node_id] = self.apply_activation(node_id, raw_out)
            else:
                # Identity pass-through for topological nodes without layers
                activations[node_id] = node_input

        return activations["output"]

    def apply_activation(self, node_id, x):
        n_type = self.node_types.get(node_id, "Integrator")
        if n_type == "Integrator":
            return torch.relu(x)
        elif n_type == "Oscillator":
            return torch.sin(x)
        elif n_type == "Filter":
            return x * torch.sigmoid(x)
        return x

    def grow(self, parent_node_id, n_type="Integrator"):
        """
        Mitosis: Spawns a new hidden node and updates topology.
        """
        new_node_id = f"node_{str(uuid.uuid4())[:8]}"
        self.node_types[new_node_id] = n_type
        
        # Add new linear layer
        # Hidden nodes match the latent dimension (16)
        self.nodes[new_node_id] = nn.Linear(16, 16).to(self.device)
        
        # Update Topology
        self.topology.add_node(new_node_id, type="hidden", size=16, subtype=n_type)
        self.topology.add_edge(parent_node_id, new_node_id)
        
        # Always ensure hidden nodes eventually lead to output
        if new_node_id != "output":
            self.topology.add_edge(new_node_id, "output")
            
        return new_node_id

    def to(self, *args, **kwargs):
        device, dtype, non_blocking, convert_to_format = torch._C._nn._parse_to(*args, **kwargs)
        if device is not None:
            self.device = device
        return super(Evolve, self).to(*args, **kwargs)

    def save_skeleton(self, path):
        data = {
            "topology": nx.node_link_data(self.topology),
            "node_types": self.node_types,
            "input_size": self.input_size,
            "output_size": self.output_size
        }
        with open(path, 'w') as f:
            json.dump(data, f)
        torch.save(self.state_dict(), path + ".pt")
