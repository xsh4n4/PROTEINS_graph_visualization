# Protein Graph Visualization

This project visualizes protein interaction networks using **Python**, **NetworkX**, and **Matplotlib**. Each protein network is represented as a graph, where nodes correspond to proteins and edges represent interactions between them.

The project focuses on visualizing protein interaction networks using computational tools. Protein networks are represented as graphs, where nodes correspond to individual proteins and edges represent interactions between them. The workflow begins with loading datasets containing node and edge information, which include identifiers, optional labels, and a graph ID to distinguish different protein networks. A specific protein network is selected by filtering the dataset using its graph ID. The selected nodes and edges are then used to construct a graph in NetworkX, a Python library for network analysis. Optional attributes, such as labels, can be added to nodes to improve readability. The graph is visualized using Matplotlib, employing layout algorithms like the spring layout to position nodes for clarity, and customizing node size, color, and edge appearance. Finally, the visualization is saved as a high-resolution image, providing a clear and interpretable representation of the protein interaction network.

## Features

- Load protein nodes and edges from CSV files.
- Generate subgraphs for specific proteins based on `graph_id`.
- Display node labels if available.
- Save protein graphs as high-resolution PNG images.

## Requirements

- Python 3.8+
- Pandas
- NetworkX
- Matplotlib

Install the required packages with pip:

```bash
pip install pandas networkx matplotlib

project/
│
├─ nodes.csv          # Node information: node_id, node_label, graph_id
├─ edges.csv          # Edge information: source, target, graph_id
├─ plots/             # Directory where generated graph images are saved
└─ plot_graph.py      # Python script for plotting graphs

