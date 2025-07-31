import pytest

from geoformat.processing.graph.dijkstra import GraphNetwork

from tests.geoformat.processing.graph.graph import (
    sample_graph_dict,
    empty_graph_dict,
    one_node_graph_dict,
    negative_weight_graph_dict,
    cycle_graph_dict,
    disconnected_nodes_graph_dict,
    zero_weight_graph_dict,
    complete_graph_dict,
    no_edges_graph_dict,
    bidirectional_graph_dict,
)

# 1. Test add_node
@pytest.mark.parametrize("node_id", ['X', 'Y', 42])
def test_add_node(node_id):
    g = GraphNetwork()
    g.add_node(node_id)
    assert node_id in g._graph
    with pytest.raises(ValueError):
        g.add_node(node_id)


# 2. Test add_links with auto-creation
@pytest.mark.parametrize("node_id, links, expected_links", [
    ('A', {'B': 10, 'C': 20}, {'B': 10, 'C': 20}),
    (1, {2: 5, 3: 15}, {2: 5, 3: 15})
])
def test_add_links_auto(node_id, links, expected_links):
    g = GraphNetwork()
    g.add_node(node_id)
    g.add_links(node_id, links, create_node_if_not_exists=True)
    for link in expected_links:
        assert link in g._graph
    assert g._graph[node_id] == expected_links


# 3. Test add_links without auto-creation (should raise error)
def test_add_links_no_auto():
    g = GraphNetwork()
    g.add_node('A')
    with pytest.raises(ValueError):
        g.add_links('A', {'B': 10}, create_node_if_not_exists=False)


# 4. Test get_links_from_node with different graphs
@pytest.mark.parametrize("graph_dict, node, expected_links", [
    (sample_graph_dict, 'A', ['B', 'C']),
    ({'X': {'Y': 3}, 'Y': {'X': 3}}, 'X', ['Y'])
])
def test_get_links_from_node(graph_dict, node, expected_links):
    g = GraphNetwork(graph_dict)
    links = list(g.get_links_from_node(node))
    assert set(links) == set(expected_links)
    with pytest.raises(KeyError):
        list(g.get_links_from_node("NonExistent"))


# 5. Test get_link_cost
@pytest.mark.parametrize("graph_dict, link, expected_cost", [
    (sample_graph_dict, ('A', 'B'), 1),
    ({'A': {'B': 2}, 'B': {'A': 2}}, ('A', 'B'), 2)
])
def test_get_link_cost(graph_dict, link, expected_cost):
    g = GraphNetwork(graph_dict)
    assert g.get_link_cost(link) == expected_cost


# 6. Test build_graph_from_dict
@pytest.mark.parametrize("graph_dict", [
    ({'A': {'B': 1}, 'B': {'A': 1}}),
    ({'X': {'Y': 10}, 'Y': {'X': 10}}),
    sample_graph_dict,
    empty_graph_dict,
    one_node_graph_dict,
    negative_weight_graph_dict,
    cycle_graph_dict,
    disconnected_nodes_graph_dict,
    zero_weight_graph_dict,
    complete_graph_dict,
    no_edges_graph_dict,
    bidirectional_graph_dict,
])
def test_build_graph_from_dict(graph_dict):
    g = GraphNetwork()
    g.build_graph_from_dict(graph_dict)
    assert g._graph == graph_dict


# 7. Test dijkstra_algorithm for various graphs
@pytest.mark.parametrize("graph_dict, start, end, multi_path, expected_cost, expected_paths, expect_exception", [
    # sample_graph_dict: expected cost 4, path [['A', 'B', 'C', 'D']]
    (sample_graph_dict, 'A', 'D', False, 4, [['A', 'B', 'C', 'D']], None),
    # one_node_graph_dict: from A to A should yield cost 0, path [['A']]
    (one_node_graph_dict, 'A', 'A', False, 0, [['A']], None),
    # negative_weight_graph_dict: expected cost 2, path [['A', 'B', 'C', 'D']]
    (negative_weight_graph_dict, 'A', 'D', False, 2, [['A', 'B', 'C', 'D']], None),
    # cycle_graph_dict: from A to C, expected cost 2, path [['A', 'B', 'C']]
    (cycle_graph_dict, 'A', 'C', False, 2, [['A', 'B', 'C']], None),
    # disconnected_nodes_graph_dict: no path from A to D → exception
    (disconnected_nodes_graph_dict, 'A', 'D', False, None, None, ValueError),
    # zero_weight_graph_dict: expected cost 3, path [['A', 'B', 'C', 'D']]
    (zero_weight_graph_dict, 'A', 'D', False, 3, [['A', 'B', 'C', 'D']], None),
    # complete_graph_dict: expected cost 3, path [['A', 'D']]
    (complete_graph_dict, 'A', 'D', False, 3, [['A', 'D']], None),
    # no_edges_graph_dict: no path from A to B → exception
    (no_edges_graph_dict, 'A', 'B', False, None, None, ValueError),
    # bidirectional_graph_dict: same as sample_graph_dict
    (bidirectional_graph_dict, 'A', 'D', False, 4, [['A', 'B', 'C', 'D']], None),
])
def test_dijkstra_algorithm_extended(graph_dict, start, end, multi_path, expected_cost, expected_paths, expect_exception):
    g = GraphNetwork(graph_dict)
    if expect_exception is not None:
        with pytest.raises(expect_exception):
            g.dijkstra_algorithm(start, end, multi_path=multi_path)
    else:
        cost, paths = g.dijkstra_algorithm(start, end, multi_path=multi_path)
        assert cost == expected_cost
        assert paths == expected_paths


# 8. Test internal _get_min_cost_node
@pytest.mark.parametrize("table, node_check, expected_min_node, expected_min_cost", [
    (
        {'B': {'origin': ['A'], 'cost': 3, 'step': [1]},
         'C': {'origin': ['A'], 'cost': 4, 'step': [1]}},
        {'A'},
        'B',
        3
    ),
    (
        {'X': {'origin': ['Z'], 'cost': 10, 'step': [1]},
         'Y': {'origin': ['Z'], 'cost': 5, 'step': [2]}},
        {'Z'},
        'Y',
        5
    )
])
def test_internal_get_min_cost_node(table, node_check, expected_min_node, expected_min_cost):
    g = GraphNetwork()
    min_node, min_cost = g._get_min_cost_node(table, node_check)
    assert min_node == expected_min_node
    assert min_cost == expected_min_cost


# 9. Test internal _write_result_in_table using parameterization
@pytest.mark.parametrize("updates, expected_result", [
    (
        # Each tuple: (node_current, node_id, cost, step)
        [('A', 'B', 5, 1), ('C', 'B', 3, 2), ('D', 'B', 3, 3)],
        {'origin': ['C', 'D'], 'cost': 3, 'step': [2, 3]}
    )
])
def test_internal_write_result_in_table(updates, expected_result):
    g = GraphNetwork()
    table = {}
    for update in updates:
        table = g._write_result_in_table(table, *update)
    assert table['B'] == expected_result


# 10. Test internal _get_min_path with parameterization
@pytest.mark.parametrize("table, start, end, multi_path, expected_paths", [
    (
        # Simple linear path: A -> B -> C -> D
        {
            'B': {'origin': ['A'], 'cost': 1, 'step': [1]},
            'C': {'origin': ['B'], 'cost': 3, 'step': [2]},
            'D': {'origin': ['C'], 'cost': 4, 'step': [3]},
        },
        'A', 'D', True,
        [['A', 'B', 'C', 'D']]
    ),
    (
        # Graph with two minimal paths:
        {
            'B': {'origin': ['A'], 'cost': 1, 'step': [1]},
            'C': {'origin': ['A'], 'cost': 1, 'step': [1]},
            'D': {'origin': ['B', 'C'], 'cost': 2, 'step': [2, 2]},
        },
        'A', 'D', True,
        [['A', 'B', 'D'], ['A', 'C', 'D']]
    )
])
def test_internal_get_min_path(table, start, end, multi_path, expected_paths):
    g = GraphNetwork()
    paths = list(g._get_min_path(table, start, end, multi_path))
    # To avoid differences in order, we sort the lists before comparing.
    assert sorted(paths) == sorted(expected_paths)


# 11. Tests for the _create_node_if_not_exists method
@pytest.mark.parametrize("node_id", ['X', 'Y', 42])
def test_create_node_if_not_exists_creates(node_id):
    """
    Test that _create_node_if_not_exists creates the node when it does not exist and auto-creation is allowed.
    """
    g = GraphNetwork()
    # Node should not exist initially
    assert node_id not in g._graph
    g._create_node_if_not_exists(node_id, create_node_if_not_exists=True)
    assert node_id in g._graph


def test_create_node_if_not_exists_raises_error():
    """
    Test that _create_node_if_not_exists raises a ValueError if the node does not exist and auto-creation is disabled.
    """
    g = GraphNetwork()
    with pytest.raises(ValueError):
        g._create_node_if_not_exists('Z', create_node_if_not_exists=False)


def test_create_node_if_not_exists_existing_node():
    """
    Test that _create_node_if_not_exists does nothing (and does not raise an error) if the node already exists.
    """
    g = GraphNetwork()
    g.add_node('W')
    g._create_node_if_not_exists('W', create_node_if_not_exists=False)
    assert 'W' in g._graph


# 12. Tests for the add_link method
def test_add_link_auto_create_nodes():
    """
    Test that add_link successfully adds a link and auto-creates both nodes if they do not exist.
    """
    g = GraphNetwork()
    g.add_link('A', 'B', 7, create_node_if_not_exists=True)
    assert 'A' in g._graph
    assert 'B' in g._graph
    assert g._graph['A']['B'] == 7


def test_add_link_without_auto_creation_raises_error():
    """
    Test that add_link raises a ValueError when a node does not exist and auto-creation is disabled.
    """
    g = GraphNetwork()
    g.add_node('A')
    with pytest.raises(ValueError):
        g.add_link('A', 'B', 10, create_node_if_not_exists=False)


def test_add_link_overwrite_existing_link():
    """
    Test that add_link can overwrite an existing link with a new cost.
    """
    g = GraphNetwork()
    g.add_link('A', 'B', 5, create_node_if_not_exists=True)
    assert g._graph['A']['B'] == 5
    # Overwrite the link from A to B with a new cost.
    g.add_link('A', 'B', 8, create_node_if_not_exists=False)
    assert g._graph['A']['B'] == 8
