from geoformat.obj.graph.graph import GraphNetwork
from typing import Union
def dijkstra_algorithm(graph_network: GraphNetwork, node_start: Union[int, str], node_end: Union[int, str]):

    current_node = node_start
    distance_table = {}
    # while
    distance_table = {}
    check_node_id = {node_start}
    for i, neighbor_node_id in enumerate(graph_network.get_links_from_node(node_id=current_node)):
        link_id = (current_node, neighbor_node_id)
        link_cost = graph_network.get_link_cost(link_id=(current_node, neighbor_node_id))
        distance_table[link_cost] = link_id
        check_node_id.update([neighbor_node_id])

        if i == 0:
            min_cost = link_cost
        else:
            if link_cost < min_cost:
                min_cost = link_cost

    print(distance_table)
    print(min_cost)
    print(check_node_id)
    print('-----------------')
    print()
    print('step 2')
    current_node = distance_table[min_cost][-1]
    for i, neighbor_node_id in enumerate(graph_network.get_links_from_node(node_id=current_node)):
        if neighbor_node_id not in check_node_id:
            link_id = (current_node, neighbor_node_id)
            link_cost = graph_network.get_link_cost(link_id=(current_node, neighbor_node_id))
            new_dist = min_cost + link_cost

            check_node_id.update([neighbor_node_id])
            if link_cost < min_cost:
                min_cost = link_cost

    print(distance_table)
    print(min_cost)
    print(check_node_id)


def create_table(graph_network: GraphNetwork):

    return {node_x: {node_y: None for node_y in graph_network.nodes} for node_x in graph_network.nodes}



def create_line(graph_network: GraphNetwork, check_node: set, previous_line: dict=None, ):

    line =  {}
    for node in graph_network.nodes:
        if node not in check_node:
            dist = None
            line[node] =  dist

    return line


def get_min_distance_node(table, node_check):

    min_cost = None
    for node_id in table:
        if node_id not in node_check:
            for node_id_iteration in table[node_id]:
                node_iteration_cost = node_id_iteration['cost']
                if min_cost is None:
                    min_cost = node_iteration_cost
                    min_node = node_id
                else:
                    if node_iteration_cost < min_cost:  # TODO <= if == we have to check this node too
                        min_cost = node_iteration_cost
                        min_node = node_id

    return min_node, min_cost

def from_table_get_node_id(table, node_end):
    for i in table:
        for node_id, node_param in i.items():
            #print(node_id, node_param)
            if node_param and node_id == node_end:
                yield  node_param


def get_min_cost_origin(table, node_end):
    min_cost = None
    for node_id_iteration in table[node_end]:
        node_id_cost = node_id_iteration['cost']
        node_id_origin = node_id_iteration['origin']
        if min_cost is None:
            min_cost = node_id_cost
            min_cost_node_id_origin  = node_id_origin
        else:
            if node_id_cost < min_cost:
                min_cost = node_id_cost
                min_cost_node_id_origin = node_id_origin

    return min_cost_node_id_origin


def get_min_path(table, node_start, node_end):

    path = [node_end]
    node_transit = None
    while node_transit != node_start:
        node_transit = get_min_cost_origin(table=table, node_end=node_end)
        path.append(node_transit)
        node_end = node_transit
    path.reverse()
    return path

def dijkstra_algorithm2(graph_network: GraphNetwork, node_start: Union[int, str], node_end: Union[int, str]):

    # table = create_table(graph_network=graph_network)
    table = {}
    step = 0
    node_current = node_start
    current_distance = 0
    node_check = {node_start}

    while node_current != node_end:
        # get current node
        if step > 0:
            node_current, current_distance = get_min_distance_node(table=table, node_check=node_check) # TODO PUT return condition in while

        print(f'step: {step}', node_current, current_distance, node_check)
        for node_id in graph_network.get_links_from_node(node_id=node_current):
            if node_id not in node_check:
                link_id = (node_current, node_id)
                link_cost = graph_network.get_link_cost(link_id=link_id)

                if node_id not in table:
                    table[node_id] = []
                table[node_id].append({"origin": node_current, "cost": current_distance + link_cost, 'step': step})  # TODO save only if cost is < than existing cost

        node_check.update([node_current])
        step += 1

    print(table)

    path = get_min_path(table=table, node_start=node_start, node_end=node_end)

    return current_distance, path


if __name__ == '__main__':
    # graph = {
    #     "A": {'B': 85, 'C': 217, 'E': 173},
    #     "B": {'A': 85, 'F': 80},
    #     "C": {'A': 217, 'G': 186, 'H': 103},
    #     "D": {'H': 183},
    #     "E": {'A': 173, 'J': 502},
    #     "F": {'B': 80, 'I': 250},
    #     "G": {'C': 186},
    #     "H": {'C': 103, 'D': 183},
    #     "I": {'F': 250, 'J': 84},
    #     "J": {'E': 502, 'I': 84}
    # }
    #
    # network = GraphNetwork()
    # for node, links in graph.items():
    #     network.add_links(node_id=node, links=links)
    # print('PATH', dijkstra_algorithm2(graph_network=network, node_start='A', node_end='J'))
    #

    graph2 = {
        "A": {'B': 1, 'C': 2},
        "B": {'A': 1, 'D': 2, 'F': 3},
        "C": {'A': 2, 'D': 3, 'E': 4},
        "D": {'B': 2, 'C': 3, 'F': 3, 'E': 2, 'G': 3},
        "E": {'C': 4, 'D': 2, 'G': 5},
        "F": {'B': 3, 'D': 3, 'G': 4},
        "G": {'D': 3, 'E': 5, 'F': 4},
    }
    network2 = GraphNetwork()
    for node, links in graph2.items():
        network2.add_links(node_id=node, links=links)

    print('PATH', dijkstra_algorithm2(graph_network=network2, node_start='A', node_end='G'))
