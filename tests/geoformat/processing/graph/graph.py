sample_graph_dict = {
        'A': {'B': 1, 'C': 4},
        'B': {'A': 1, 'C': 2, 'D': 5},
        'C': {'A': 4, 'B': 2, 'D': 1},
        'D': {'B': 5, 'C': 1}
    }

empty_graph_dict = {}

one_node_graph_dict = {'A': {}}

negative_weight_graph_dict = {
    'A': {'B': -1, 'C': 4},
    'B': {'A': -1, 'C': 2, 'D': 5},
    'C': {'A': 4, 'B': 2, 'D': 1},
    'D': {'B': 5, 'C': 1}
}

cycle_graph_dict = {
    'A': {'B': 1},
    'B': {'C': 1},
    'C': {'A': 1}
}

disconnected_nodes_graph_dict = {
    'A': {'B': 1},
    'B': {'C': 1},
    'C': {},
    'D': {}
}

zero_weight_graph_dict = {
    'A': {'B': 0, 'C': 4},
    'B': {'A': 0, 'C': 2, 'D': 5},
    'C': {'A': 4, 'B': 2, 'D': 1},
    'D': {'B': 5, 'C': 1}
}

complete_graph_dict = {
    'A': {'B': 1, 'C': 2, 'D': 3},
    'B': {'A': 1, 'C': 4, 'D': 5},
    'C': {'A': 2, 'B': 4, 'D': 6},
    'D': {'A': 3, 'B': 5, 'C': 6}
}

no_edges_graph_dict = {
    'A': {},
    'B': {},
    'C': {},
    'D': {}
}

bidirectional_graph_dict = {
    'A': {'B': 1, 'C': 4},
    'B': {'A': 1, 'C': 2, 'D': 5},
    'C': {'A': 4, 'B': 2, 'D': 1},
    'D': {'B': 5, 'C': 1}
}
