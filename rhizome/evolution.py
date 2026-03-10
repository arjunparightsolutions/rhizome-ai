import torch
import logging
import random

class MetabolicOptimizer:
    """
    Rhizome Optimizer V2.1: Integrated with Substrate Evolution.
    Synchronizes gradients and parameters as the model morphs.
    """
    def __init__(self, model, lr=1e-3, growth_threshold=0.01):
        self.model = model
        self.lr = lr
        self.growth_threshold = growth_threshold
        self.loss_history = []
        self.step_count = 0
        self.refresh_optimizer()

    def refresh_optimizer(self):
        """
        Architectural Fix: Rebuilds the optimizer to include new neurons.
        """
        self.optimizer = torch.optim.Adam(self.model.parameters(), lr=self.lr)
        logging.info("MetabolicOptimizer: Substrate synced. Optimizer refreshed.")

    def step(self, loss):
        from .visualizer import update_visualizer
        
        self.optimizer.zero_grad()
        loss.backward()
        self.optimizer.step()
        
        self.loss_history.append(loss.item())
        if len(self.loss_history) > 100:
            self.loss_history.pop(0)

        self.step_count += 1
        update_visualizer(self.model, loss.item(), self.step_count)
        
        if self.step_count % 100 == 0:
            self.check_metabolism()

    def check_metabolism(self):
        # 1. Homeostatic Scaling
        with torch.no_grad():
            for name, param in self.model.named_parameters():
                if 'weight' in name:
                    norm = torch.norm(param)
                    if norm > 15.0:
                        param.data.mul_(15.0 / norm)
        
        # 2. Growth Logic (Smart Mitosis)
        if len(self.loss_history) < 100: return
        
        start_avg = sum(self.loss_history[:10]) / 10
        end_avg = sum(self.loss_history[-10:]) / 10
        improvement = (start_avg - end_avg) / (start_avg + 1e-9)
        
        if improvement < self.growth_threshold:
            # Learning Hot-Spot: Grow from the node with the highest average gradient
            best_node = "input"
            max_grad = 0
            for node_id, layer in self.model.nodes.items():
                if node_id == "output": continue
                if layer.weight.grad is not None:
                    g_norm = torch.norm(layer.weight.grad).item()
                    if g_norm > max_grad:
                        max_grad = g_norm
                        best_node = node_id
            
            n_type = random.choice(["Integrator", "Oscillator", "Filter"])
            logging.info(f"MetabolicOptimizer: Mitosis at hot-spot '{best_node}' -> type {n_type}")
            self.model.grow(best_node, n_type=n_type)
            self.refresh_optimizer() # SYNC THE NEW NEURON
            
        # 3. Synaptic Pruning (Apoptosis)
        to_prune = []
        for node_id, layer in self.model.nodes.items():
            if node_id in ["input", "output"]: continue
            # Prune if importance (weight magnitude) is negligible
            if torch.abs(layer.weight.data).mean() < 0.0005:
                to_prune.append(node_id)
                
        if to_prune:
            for node_id in to_prune:
                logging.info(f"MetabolicOptimizer: Apoptosis on dead node {node_id}")
                del self.model.nodes[node_id]
                if node_id in self.model.topology:
                    self.model.topology.remove_node(node_id)
                if node_id in self.model.node_types:
                    del self.model.node_types[node_id]
            self.refresh_optimizer() # SYNC AFTER PRUNING
