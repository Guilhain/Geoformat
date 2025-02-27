class GraphNetwork:
    def __init__(self, graph_dict: dict=None):
        """
        Initialize the graph network.

        Parameters
        ----------
        graph_dict : dict, optional
            The graph object in the following format:
                {
                    node_id_1: { node_id_2: cost, node_id_3: cost, ... },
                    node_id_2: { node_id_1: cost, node_id_3: cost, ... },
                    ...
                }
            Default is None.
        """
        self._graph = {}
        if graph_dict is not None:
            self.build_graph_from_dict(graph_dict)

    def add_node(self, node_id):
        """
        Add a node to the graph.

        Parameters
        ----------
        node_id : any hashable type
            The node identifier.

        Raises
        ------
        ValueError
            If the node already exists.
        """
        if node_id not in self._graph:
            self._graph[node_id] = {}
        else:
            raise ValueError(f"Node {node_id} already exists.")

    def _create_node_if_not_exists(self, node_id, create_node_if_not_exists: bool):
        """
        Ensure that a node exists in the graph. If it does not exist, create it if allowed.

        Parameters
        ----------
        node_id : any hashable type
            The identifier of the node to check.
        create_node_if_not_exists : bool
            If True, create the node if it does not exist; otherwise, raise a ValueError.

        Raises
        ------
        ValueError
            If the node does not exist and create_node_if_not_exists is False.
        """
        if node_id not in self._graph:
            if create_node_if_not_exists:
                self.add_node(node_id)
            else:
                raise ValueError(f"Node {node_id} does not exist.")

    def add_link(self, node_id, linked_node_id, link_cost, create_node_if_not_exists=False):
        """
        Add a link (edge) from node_id to linked_node_id with the specified link_cost.

        Parameters
        ----------
        node_id : any hashable type
            The starting node identifier.
        linked_node_id : any hashable type
            The destination node identifier.
        link_cost : numeric
            The cost associated with the link.
        create_node_if_not_exists : bool, optional
            If True, create the nodes if they do not already exist;
            if False, raise a ValueError if a node is missing.
        """
        self._create_node_if_not_exists(node_id=node_id, create_node_if_not_exists=create_node_if_not_exists)
        self._create_node_if_not_exists(node_id=linked_node_id, create_node_if_not_exists=create_node_if_not_exists)
        self._graph[node_id][linked_node_id] = link_cost

    def add_links(self, node_id, links, create_node_if_not_exists=False):
        """
        Add links to a node in the graph.

        Parameters
        ----------
        node_id : any hashable type
            The node identifier.
        links : dict
            The links for the node in the form { linked_node: cost, ... }.
        create_node_if_not_exists : bool, optional
            If True, create the node (and its linked nodes) if they do not exist.
            If False, raise an error if the node does not exist.
        """
        for link_node_id, cost in links.items():
            self.add_link(
                node_id=node_id,
                linked_node_id=link_node_id,
                link_cost=cost,
                create_node_if_not_exists=create_node_if_not_exists
            )

    def get_links_from_node(self, node_id):
        """
        Generator that yields the nodes connected to the given node.

        Parameters
        ----------
        node_id : any hashable type
            The node identifier.

        Yields
        ------
        linked_node : any hashable type
            A node that is connected to the given node.
        """
        if node_id in self._graph:
            for link_node_id in self._graph[node_id]:
                yield link_node_id
        else:
            raise KeyError(f"Node {node_id} does not exist.")

    def get_link_cost(self, link_id):
        """
        Return the cost of the link.

        Parameters
        ----------
        link_id : tuple or list of two elements
            (origin, destination)

        Returns
        -------
        cost : numeric
            The cost associated with the link.
        """
        return self._graph[link_id[0]][link_id[1]]

    def build_graph_from_dict(self, graph_object):
        """
        Build the graph from a dictionary.

        Parameters
        ----------
        graph_object : dict
            The graph object in the specified format.
        """
        for node_id, links in graph_object.items():
            self.add_links(node_id, links, create_node_if_not_exists=True)

    def _get_min_cost_node(self, table, node_check):
        """
        Retrieve the node with the minimum cost from the table among the unchecked nodes.

        Parameters
        ----------
        table : dict
            A dictionary containing for each node a dict:
                { "origin": [origin_node(s)], "cost": cost, "step": [step(s)] }.
        node_check : set
            A set of nodes that have already been processed.

        Returns
        -------
        (min_node, min_cost) : tuple
            The node with the minimum cost and its cost.
        """
        min_cost = None
        min_node = None
        for node_id, data in table.items():
            if node_id not in node_check:
                node_cost = data["cost"]
                if min_cost is None or node_cost < min_cost:
                    min_cost = node_cost
                    min_node = node_id
        return min_node, min_cost

    def _write_result_in_table(self, table, node_current, node_id, current_cost_plus_link_cost, step):
        """
        Update the result table with the cost to reach node_id via node_current.

        Parameters
        ----------
        table : dict
            The result table.
        node_current : any hashable type
            The current node.
        node_id : any hashable type
            The node to update.
        current_cost_plus_link_cost : numeric
            The total cost to reach node_id via node_current.
        step : int
            The current step.

        Returns
        -------
        table : dict
            The updated table.
        """
        result = {
            "origin": [node_current],
            "cost": current_cost_plus_link_cost,
            "step": [step],
        }
        if node_id not in table:
            table[node_id] = result
        else:
            if table[node_id]["cost"] > current_cost_plus_link_cost:
                table[node_id] = result
            elif table[node_id]["cost"] == current_cost_plus_link_cost:
                table[node_id]["origin"].append(node_current)
                table[node_id]["step"].append(step)
        return table

    def _get_min_path(self, table, node_start, node_end, multi_path, path=None):
        """
        Generator to yield the minimal path(s) from node_start to node_end by backtracking through the table.

        Parameters
        ----------
        table : dict
            The result table built by the Dijkstra algorithm.
        node_start : any hashable type
            The starting node.
        node_end : any hashable type
            The destination node.
        multi_path : bool
            If True, yields all minimal paths.
            If False, yields only the first minimal path found.
        path : list, optional
            The current path (used in recursion).

        Yields
        ------
        path : list
            A minimal path from node_start to node_end.
        """
        if path is None:
            path = [node_end]
        if node_end != node_start:
            if node_end not in table:
                # No path found
                return
            for origin_node in table[node_end]["origin"]:
                new_path = path + [origin_node]
                yield from self._get_min_path(table, node_start, origin_node, multi_path, new_path)
                # If multi_path is False, break after the first result.
                if not multi_path:
                    break
        else:
            yield path[::-1]  # Reverse the path

    def dijkstra_algorithm(self, node_start, node_end, multi_path=False):
        """
        Apply Dijkstra's algorithm to compute the shortest path(s) between node_start and node_end.

        Parameters
        ----------
        node_start : any hashable type
            The starting node.
        node_end : any hashable type
            The destination node.
        multi_path : bool, optional
            If True, returns all shortest paths.
            If False, returns only the first shortest path found.

        Returns
        -------
        (current_cost, path_list) : tuple
            current_cost : numeric
                The minimal cost to reach node_end.
            path_list : list
                A list of shortest path(s) found.
        """
        table = {}
        step = 0
        node_current = node_start
        current_cost = 0
        node_check = {node_start}

        # Loop until node_end is processed
        while node_current != node_end:
            if step > 0:
                node_current, current_cost = self._get_min_cost_node(table, node_check)
                if node_current is None:
                    raise ValueError("No path found.")
            # Process all links from the current node
            for node_id in self.get_links_from_node(node_current):
                if node_id not in node_check:
                    link_cost = self.get_link_cost((node_current, node_id))
                    current_cost_plus_link_cost = current_cost + link_cost
                    table = self._write_result_in_table(
                        table, node_current, node_id, current_cost_plus_link_cost, step
                    )
            node_check.add(node_current)
            step += 1

        # Reconstruct the path(s)
        path_list = list(self._get_min_path(table, node_start, node_end, multi_path))
        return current_cost, path_list

    def export_to_mermaid(self, orientation="TD", directed=True) -> str:
        """
        Export the GraphNetwork to Mermaid format.

        Parameters
        ----------
        orientation : str, optional
            The layout orientation of the Mermaid diagram (e.g., "TD" for top-down, "LR" for left-right). Default is "TD".
        directed : bool, optional
            If True, use directed arrows (-->), otherwise use undirected links (---). Default is True.

        Returns
        -------
        str
            A string representing the graph in Mermaid format.
        """
        lines = [f"graph {orientation}"]
        for origin, links in self._graph.items():
            for destination, cost in links.items():
                if directed:
                    lines.append(f"    {origin} -->|{cost}| {destination}")
                else:
                    # To avoid duplicate undirected edges, we print an edge only once.
                    if str(origin) <= str(destination):
                        lines.append(f"    {origin} ---|{cost}| {destination}")
        return "\n".join(lines)

# Example usage
if __name__ == "__main__":
    # Define a graph as a dictionary
    graph_data = {
        'A': {'B': 1, 'C': 4},
        'B': {'A': 1, 'C': 2, 'D': 5},
        'C': {'A': 4, 'B': 2, 'D': 1},
        'D': {'B': 5, 'C': 1}
    }

    # Create the GraphNetwork object
    graph = GraphNetwork(graph_data)

    # Find the shortest path(s) from A to D
    cost, paths = graph.dijkstra_algorithm('A', 'D', multi_path=True)
    print("Minimal cost:", cost)
    print("Path(s):", paths)
