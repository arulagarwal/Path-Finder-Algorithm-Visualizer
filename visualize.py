import matplotlib.pyplot as plt
import numpy as np

route_labels = [
    "Route 1: 55 St Stephen to 269 Shawmut",
    "Route 2: Ruggles to 225 Centre",
    "Route 3: 1623 Tremont to Mass Ave @ Harrison",
    "Route 4: 103 Brookside to Washington @ Cobden"
]

x = np.arange(1, 5)

times_astar = [0.0015, 0.0009, 0.0025, 0.0014]
times_dijkstra = [0.0187, 0.0110, 0.0291, 0.0033]

memory_astar = [0.73, 0.06, 1.45, 1.25]
memory_dijkstra = [12.08, 2.41, 26.31, 2.20]

steps_astar = [145, 13, 214, 31]
steps_dijkstra = [986, 717, 1332, 303]

def plot_line(y1, y2, ylabel, title, filename):
    fig, ax = plt.subplots(figsize=(12, 6)) 

    ax.plot(x, y1, marker='o', linestyle='-', label='A*')
    ax.plot(x, y2, marker='s', linestyle='-', label='Dijkstra')

    ax.set_title(title)
    ax.set_xlabel("Routes")
    ax.set_ylabel(ylabel)
    ax.set_xticks(x)
    ax.set_xticklabels([f"Route {i}" for i in x])
    ax.grid(False)
    ax.legend(loc='upper left')

    for i, label in enumerate(route_labels):
        y_pos = 0.92 - i * 0.08  
        plt.figtext(1.02, y_pos, label, ha='left', va='center', fontsize=9)

    plt.tight_layout()
    plt.savefig(filename, bbox_inches='tight')
    plt.close()

plot_line(times_astar, times_dijkstra, 'Seconds', 'Pathfinding Time', 'time_comparison.png')
plot_line(memory_astar, memory_dijkstra, 'Memory (MB)', 'Memory Usage', 'memory_comparison.png')
plot_line(steps_astar, steps_dijkstra, 'Nodes Explored', 'Steps Explored', 'steps_comparison.png')
