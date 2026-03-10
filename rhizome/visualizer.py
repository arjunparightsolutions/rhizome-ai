import torch
from flask import Flask, render_template, jsonify
import threading
import logging
import networkx as nx
import os

# Disable individual flask logs to keep terminal clean
log = logging.getLogger('werkzeug')
log.setLevel(logging.ERROR)

app = Flask(__name__, template_folder='templates')

# Shared state for the visualizer
viz_state = {
    "nodes": [],
    "links": [],
    "loss": 0.0,
    "step": 0,
    "history": []
}

@app.route('/')
def index():
    return render_template('dashboard.html')

@app.route('/api/status')
def get_status():
    return jsonify({
        "energy": 100 - (viz_state["loss"] * 100), # Mocked energy from loss
        "status": "Evolving",
        "history": viz_state["history"],
        "nodes": viz_state["nodes"],
        "links": viz_state["links"],
        "latency": 1.0,
        "loss": viz_state["loss"],
        "step": viz_state["step"]
    })

def update_visualizer(model, loss, step):
    """
    Updates the global viz_state with the current model topology.
    """
    viz_state["loss"] = loss
    viz_state["step"] = step
    
    # Convert NetworkX topology to D3 format
    new_nodes = []
    for node_id, data in model.topology.nodes(data=True):
        group = 1 if data.get('type') == 'input' else (3 if data.get('type') == 'output' else 2)
        new_nodes.append({
            "id": node_id,
            "group": group,
            "size": 12 if group == 2 else 18,
            "label": node_id
        })
    
    new_links = []
    for u, v in model.topology.edges():
        # Find weight magnitude if it's a direct connection
        # (Simplified: check if u is a key in nodes and v is output or another node)
        weight = 0.5
        try:
            if u in model.nodes:
                # Approximate weight from the linear layer parameters
                w_tensor = model.nodes[u].weight.data
                weight = float(torch.abs(w_tensor).mean())
        except:
            pass
            
        new_links.append({
            "source": u, 
            "target": v,
            "weight": min(weight * 10, 5.0) # Scaled for visualization
        })
        
    viz_state["nodes"] = new_nodes
    viz_state["links"] = new_links
    
    if step % 100 == 0:
        viz_state["history"].insert(0, f"Step {step}: Loss {loss:.4f} | Topology Size: {len(new_nodes)}")
        viz_state["history"] = viz_state["history"][:10]

def start_visualizer(port=5000):
    """
    Starts the Rhizome Visualizer in a separate thread.
    """
    def run():
        app.run(port=port, use_reloader=False, host='0.0.0.0')
    
    thread = threading.Thread(target=run, daemon=True)
    thread.start()
    print(f"Rhizome Visualizer started at http://localhost:{port}")
