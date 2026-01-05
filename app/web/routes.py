from flask import request, jsonify, render_template, current_app
from . import web_bp
from app.algorithms.astar import astar_steps
from app.algorithms.dijkstra import dijkstra_steps
from ..utils.graph_utils import get_adjacency_list


@web_bp.route('/')
def index():
    return render_template('index.html')


@web_bp.route('/nodes')
def nodes():
    G = current_app.config['GRAPH']
    return jsonify([
        {"id": n, "lat": G.nodes[n]['y'], "lng": G.nodes[n]['x']}
        for n in G.nodes
    ])


@web_bp.route('/route', methods=['POST'])
def route():
    data = request.json
    start = int(data['start'])
    goal = int(data['goal'])
    algo = data.get('algo', 'astar')

    G = current_app.config['GRAPH']  # Get the graph once
    adj = get_adjacency_list(G)

    try:
        if algo == 'dijkstra':
            steps, path, metrics = dijkstra_steps(adj, start, goal)  # Dijkstra doesn't need G
        else:
            steps, path, metrics = astar_steps(adj, start, goal, G)  # Pass G to A*

        print(
            f"Algorithm: {algo}, Time taken: {metrics['time']:.4f} seconds, Memory used: {metrics['memory']:.2f} MB")

        return jsonify({"steps": steps, "path": path, "metrics": metrics})
    
    except Exception as e:
        print(f"Error in {algo} algorithm: {str(e)}")
        return jsonify({"error": str(e), "steps": [], "path": [], "metrics": {"time": 0, "memory": 0}}), 500


@web_bp.route('/boundary')
def boundary():
    return jsonify(current_app.config['BOUNDARY'])