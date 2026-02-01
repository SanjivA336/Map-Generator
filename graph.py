import networkx as nx

class NodeGraph:
    def __init__(self):
        self.G = nx.DiGraph()

    def add_node(self, node):
        # store the node object as attribute
        self.G.add_node(node.id, obj=node, name=getattr(node, "name", str(node)))

    def add_edge(self, source_id, target_id, **attrs):
        self.G.add_edge(source_id, target_id, **attrs)

    def get_node(self, node_id):
        return self.G.nodes[node_id]['obj']

    def get_children(self, node_id):
        return [self.G.nodes[n]['obj'] for n in self.G.successors(node_id)]

    def get_parents(self, node_id):
        return [self.G.nodes[n]['obj'] for n in self.G.predecessors(node_id)]

    def display_graph(self, show_edge_attr=None):
        import matplotlib.pyplot as plt
        import networkx as nx

        pos = nx.spring_layout(self.G)
        labels = {n: self.G.nodes[n]['name'] for n in self.G.nodes}
        nx.draw(self.G, pos, with_labels=True, labels=labels, node_color='lightblue', node_size=1500)

        if show_edge_attr:
            edge_labels = {(u, v): d.get(show_edge_attr, '') for u, v, d in self.G.edges(data=True)}
            nx.draw_networkx_edge_labels(self.G, pos, edge_labels=edge_labels)

        plt.show()


