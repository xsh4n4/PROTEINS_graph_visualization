# convert_proteins.py
import os
import pandas as pd

DATA_DIR = "PROTEINS"   # folder with PROTEINS_A.txt etc.

# helper to read flexible delimiter (comma, space, or both)
def read_pair_file(path, names):
    return pd.read_csv(path, sep=r'[,\s]+', engine='python', header=None, names=names)

# 1) edges
edges_path = os.path.join(DATA_DIR, "PROTEINS_A.txt")
edges = read_pair_file(edges_path, names=["src", "dst"])

# 2) graph indicator (node -> graph id)
gi = pd.read_csv(os.path.join(DATA_DIR, "PROTEINS_graph_indicator.txt"),
                 header=None, names=["graph_id"])

# 3) graph labels (one per graph)
graph_labels = pd.read_csv(os.path.join(DATA_DIR, "PROTEINS_graph_labels.txt"),
                           header=None, names=["graph_label"])

# 4) node labels (categorical) - optional
node_labels_path = os.path.join(DATA_DIR, "PROTEINS_node_labels.txt")
if os.path.exists(node_labels_path):
    node_labels = pd.read_csv(node_labels_path, header=None, names=["node_label"])
else:
    node_labels = pd.DataFrame({"node_label": []})

# 5) node attributes (continuous) - optional
node_attr_path = os.path.join(DATA_DIR, "PROTEINS_node_attributes.txt")
if os.path.exists(node_attr_path) and os.path.getsize(node_attr_path) > 0:
    node_attrs = pd.read_csv(node_attr_path, header=None, sep=r'[,\s]+', engine='python')
    # rename to feat_0, feat_1, ...
    node_attrs.columns = [f"feat_{i}" for i in range(node_attrs.shape[1])]
else:
    node_attrs = pd.DataFrame()

# Build nodes df
num_nodes = len(gi)
nodes = pd.DataFrame({
    "id": range(1, num_nodes + 1),
    "graph_id": gi["graph_id"].astype(int)
})

# attach optional node_label
if len(node_labels) == num_nodes:
    nodes["node_label"] = node_labels["node_label"]
else:
    nodes["node_label"] = pd.NA

# attach attributes (if present)
if not node_attrs.empty:
    nodes = pd.concat([nodes, node_attrs.reset_index(drop=True)], axis=1)

# attach graph-level label to nodes (map graph id -> graph label)
# graph_labels lines correspond to graph ids 1..G in order
graph_id_to_label = {i+1: int(graph_labels.iloc[i,0]) for i in range(len(graph_labels))}
nodes["graph_label"] = nodes["graph_id"].map(graph_id_to_label)

# Save
edges.to_csv("edges.csv", index=False)
nodes.to_csv("nodes.csv", index=False)

print("Saved edges.csv and nodes.csv")
print("Nodes:", nodes.shape, "Edges:", edges.shape)
