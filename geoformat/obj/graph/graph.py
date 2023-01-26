from typing import Union, Dict, Optional, Set, Tuple

class GraphNetwork:
    """
    Store graph network compose to node and links between nodes with heuristic.

    """

    def __init__(self):
        self._graph: Dict[Union[int, str], Dict[Union[int, str], float]] = {}

    def add_node(self, node_id: Union[int, str], links: Optional[Dict[Union[int, str], float]] = None):

        if node_id not in self._graph:
            self._graph[node_id] = {}
            if links:
                self.add_links(node_id=node_id, links=links)
        else:
            raise


    def add_links(self, node_id: Union[int, str], links: Dict[Union[int, str], float], create_node_if_not_exists=True):


        if node_id not in self._graph:
            if create_node_if_not_exists is True:
                self.add_node(node_id=node_id)
            else:
                raise
        for link_node_id, cost in links.items():
            if link_node_id not in self._graph:
                if create_node_if_not_exists is True:
                    self.add_node(node_id=link_node_id)
                else:
                    raise

            self._graph[node_id][link_node_id] = cost

    def get_links_from_node(self, node_id: Union[int, str]):

        if node_id in self._graph:
            for link in self._graph[node_id]:
                yield link
        else:
            raise

    def get_link_cost(self, link_id: tuple):

        return self._graph[link_id[0]][link_id[1]]

    def build_graph_with_dict(self, graph_dict: dict):
        for node, links in graph_dict.items():
            self.add_links(node_id=node, links=links, create_node_if_not_exists=True)

    @property
    def nodes(self) -> set:
        return set(self._graph.keys())

    @property
    def link_id(self) -> set:
        link_id_set: Set[Tuple[Union[str, int], Union[str, int]]] = set()
        for node_id in self._graph:
            for link in self.get_links_from_node(node_id=node_id):
                for link_node_id in link:
                    link_id_set.update([(node_id, link_node_id)])

        return link_id_set

    def __repr__(self):
        return self._graph

    def __str__(self):
        return str(self.__repr__())

    def __dict__(self):
        return self._graph


if __name__ == '__main__':
    graph = {
        'A': {'B': 5, 'C': 2},
        'B': {'C': 2, 'D': 3},
        'C': {'B': 3, 'D': 7},
        'D': {'E': 7},
        'E': {'D': 9}}

    network = GraphNetwork()
    for node, links in graph.items():
        network.add_links(node_id=node, links=links)

    print(network.nodes)
    print(network)
    print(network.__dict__() == graph)

    print(list(network.get_links_from_node('A')))

    # TODO add option oriented / non oriented 
    # TODO add negative / non-negative create option
    # TODO add metadata information like oriented / non oriented AND negative / positiv cost