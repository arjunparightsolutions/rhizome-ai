from flask import Flask, render_template, jsonify
import threading
import time

app = Flask(__name__)

# Global state to be updated by the organism thread
organism_state = {
    "energy": 50.0,
    "location": "c:/Users/Arjun P A/Desktop/Exp 3",
    "status": "Sleeping",
    "dna": {},
    "history": [],
    "nodes": [{"id": "Nucleus", "group": 1, "size": 15}],
    "links": [],
    "latency": 1.0,
    "nucleus_x": 0,
    "nucleus_y": 0
}

@app.route('/')
def index():
    return render_template('dashboard.html')

@app.route('/api/status')
def get_status():
    return jsonify(organism_state)

def run_flask():
    app.run(port=5000, use_reloader=False)

if __name__ == '__main__':
    run_flask()
