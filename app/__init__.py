from flask import Flask
import osmnx as ox
import json
import os


def create_app():
    app = Flask(__name__, template_folder="templates")

    # Load or create Boston graph
    graph_file = "res/boston_drive.graphml"
    if os.path.exists(graph_file):
        G = ox.load_graphml(graph_file)
    else:
        G = ox.graph_from_place("Boston, Massachusetts, USA", network_type="drive")
        G = ox.truncate.largest_component(G, strongly=True)
        ox.save_graphml(G, graph_file)

    # Store graph and boundary in app config for access across modules
    app.config['GRAPH'] = G
    boston_shape = ox.geocode_to_gdf("Boston, Massachusetts, USA")
    app.config['BOUNDARY'] = json.loads(boston_shape.to_json())["features"][0]["geometry"]

    # Register blueprints
    from app.web.routes import web_bp
    app.register_blueprint(web_bp)

    return app