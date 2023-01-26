from geoformat.obj.graph.graph import GraphNetwork
from typing import Union, Optional


def get_min_cost_node(table, node_check):
    min_cost = None
    for node_id in table:
        if node_id not in node_check:
            node_cost = table[node_id]["cost"]
            if min_cost is None:
                min_cost = node_cost
                min_node = node_id
            else:
                if node_cost < min_cost:
                    min_cost = node_cost
                    min_node = node_id

    return min_node, min_cost


def from_table_get_node_id(table, node_end):
    for i in table:
        for node_id, node_param in i.items():
            if node_param and node_id == node_end:
                yield node_param


def get_min_cost_origin(table, node_end, multi_path):
    for node_id_origin in table[node_end]["origin"]:
        yield node_id_origin
        # get only the first result if multi_path is False
        if multi_path is False:
            break


def get_min_path(table, node_start, node_end, multi_path, path=[]):

    if not path:
        path = [node_end]
    if node_end != node_start:
        node = node_end
        for origin_node in table[node]["origin"]:
            new_path = path + [origin_node]
            for result in get_min_path(
                table=table,
                node_start=node_start,
                node_end=origin_node,
                multi_path=multi_path,
                path=new_path,
            ):
                yield result
            # get only the first result if multi_path is False
            if multi_path is False:
                break
    else:
        path.reverse()
        yield path


def write_result_in_table(
    table, node_current, node_id, current_cost_plus_link_cost, step
):
    # write result in table
    link_id_param = {
        "origin": [node_current],
        "cost": current_cost_plus_link_cost,
        "step": [step],
    }
    # first entry in table
    if node_id not in table:
        table[node_id] = link_id_param
    # check if link_cost is inferior to
    else:
        if table[node_id]["cost"] > current_cost_plus_link_cost:
            table[node_id] = link_id_param
        elif table[node_id]["cost"] == current_cost_plus_link_cost:
            table[node_id]["origin"].append(node_current)
            table[node_id]["step"].append(node_current)

    return table


def dijkstra_algorithm(
    graph_network: GraphNetwork,
    node_start: Union[int, str],
    node_end: Union[int, str],
    multi_path: Optional[bool] = False,
    verbose=True,
):

    table = {}
    step = 0
    node_current = node_start
    current_cost = 0
    node_check = {node_start}

    while node_current != node_end:
        # get current node
        if step > 0:
            node_current, current_cost = get_min_cost_node(
                table=table, node_check=node_check
            )
        if verbose is True:
            print(f"step: {step}", node_current, current_cost, node_check)
        for node_id in graph_network.get_links_from_node(node_id=node_current):
            if node_id not in node_check:
                link_id = (node_current, node_id)
                link_cost = graph_network.get_link_cost(link_id=link_id)
                current_cost_plus_link_cost = current_cost + link_cost
                table = write_result_in_table(
                    table=table,
                    node_current=node_current,
                    node_id=node_id,
                    current_cost_plus_link_cost=current_cost_plus_link_cost,
                    step=step,
                )

        if verbose is True:
            print("\t", table)
        node_check.update([node_current])
        step += 1

    if verbose is True:
        print(table)

    path_list = []
    for path in get_min_path(
        table=table, node_start=node_start, node_end=node_end, multi_path=multi_path
    ):
        path_list.append(path)

    return current_cost, path_list


if __name__ == "__main__":
    graph_1 = {
        "A": {"B": 85, "C": 217, "E": 173},
        "B": {"A": 85, "F": 80},
        "C": {"A": 217, "G": 186, "H": 103},
        "D": {"H": 183},
        "E": {"A": 173, "J": 502},
        "F": {"B": 80, "I": 250},
        "G": {"C": 186},
        "H": {"C": 103, "D": 183, "J": 167},
        "I": {"F": 250, "J": 84},
        "J": {"E": 502, "H": 167, "I": 84},
    }

    network_1 = GraphNetwork()
    network_1.build_graph_with_dict(graph_dict=graph_1)
    shortest_path_1 = dijkstra_algorithm(
        graph_network=network_1, node_start="A", node_end="J", multi_path=True
    )
    print("PATH", shortest_path_1)

    graph2 = {
        "A": {"B": 1, "C": 2},
        "B": {"A": 1, "D": 2, "F": 3},
        "C": {"A": 2, "D": 3, "E": 4},
        "D": {"B": 2, "C": 3, "F": 3, "E": 2, "G": 3},
        "E": {"C": 4, "D": 2, "G": 5},
        "F": {"B": 3, "D": 3, "G": 4},
        "G": {"D": 3, "E": 5, "F": 4},
    }
    network2 = GraphNetwork()
    network2.build_graph_with_dict(graph_dict=graph2)
    shortest_path_2 = dijkstra_algorithm(
        graph_network=network2, node_start="A", node_end="G", multi_path=True
    )
    print("PATH", shortest_path_2)

    graph3 = {
        "A": {"B": 5, "C": 2},
        "B": {"C": 2, "D": 3},
        "C": {"B": 3, "D": 7},
        "D": {"E": 7},
        "E": {"D": 9},
    }

    network3 = GraphNetwork()
    network3.build_graph_with_dict(graph_dict=graph3)

    shortest_path_3 = dijkstra_algorithm(
        graph_network=network3, node_start="A", node_end="E", multi_path=False
    )
    print("PATH", shortest_path_3)

    # two path possible
    shortest_path_3_bis = dijkstra_algorithm(
        graph_network=network3, node_start="A", node_end="E", multi_path=True
    )
    print("PATH", shortest_path_3_bis)

    graph4 = {
        "a": {"b": 5, "c": 2},
        "b": {"a": 5, "c": 7, "d": 8},
        "c": {"a": 2, "b": 7, "d": 4, "e": 8},
        "d": {"b": 8, "c": 4, "e": 6, "f": 4},
        "e": {"c": 8, "d": 6, "f": 3},
        "f": {"e": 3, "d": 4},
    }

    network4 = GraphNetwork()
    network4.build_graph_with_dict(graph_dict=graph4)
    shortest_path_4 = dijkstra_algorithm(
        graph_network=network4, node_start="a", node_end="f", multi_path=True
    )
    print("PATH", shortest_path_4)

    if shortest_path_1 == (487, [["A", "C", "H", "J"]]):
        print("shortest_path_1", "OK")
    else:
        print("shortest_path_1", "NOK")
    if shortest_path_2 == (6, [["A", "B", "D", "G"]]):
        print("shortest_path_2", "OK")
    else:
        print("shortest_path_2", "NOK")
    if shortest_path_3 == (15, [["A", "B", "D", "E"]]):
        print("shortest_path_3", "OK")
    else:
        print("shortest_path_3", "NOK")

    if shortest_path_3_bis == (15, [["A", "B", "D", "E"], ["A", "C", "B", "D", "E"]]):
        print("shortest_path_3_bis", "OK")
    else:
        print("shortest_path_3_bis", "NOK")
    if shortest_path_4 == (10, [["a", "c", "d", "f"]]):
        print("shortest_path_4", "OK")
    else:
        print("shortest_path_4", "NOK")
