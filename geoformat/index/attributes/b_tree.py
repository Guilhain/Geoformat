import geoformat

class BTreeNode:
    """
    Represents a node in a B-tree. Each node can contain between (t-1) and (2t-1) keys,
    except for the root which can have fewer when the tree is still small.

    Attributes:
        t (int): The minimum degree of the B-tree.
        leaf (bool): True if this node is a leaf node (has no children), False otherwise.
        keys (list): A sorted list of keys (for example, tuples like (i_feat, name)).
        children (list): A list of references to child BTreeNode objects.
                         The number of children is always one more than the number of keys
                         if the node is not a leaf.
    """

    def __init__(self, t, leaf=False):
        """
        Initializes a BTreeNode.

        Args:
            t (int): The minimum degree for this node.
            leaf (bool): Whether this node is a leaf (no children).
        """
        self.t = t
        self.leaf = leaf
        self.keys = []  # Will hold the keys (e.g., [(i_feat, name), (i_feat, name), ...])
        self.children = []  # Will hold references to child nodes if it's not a leaf


class BTree:
    """
    Represents a B-tree data structure with a given minimum degree `t`.
    A B-tree keeps keys in sorted order and ensures that all leaves are
    at the same depth. It balances itself by splitting nodes that exceed
    their capacity when new keys are inserted.

    Attributes:
        t (int): The minimum degree of the B-tree.
                 Each node (except root) must have at least (t-1) keys and at most (2t-1) keys.
        root (BTreeNode): The root node of the B-tree, which might be a leaf in a small tree.
    """

    def __init__(self, t):
        """
        Initializes a B-tree with a given minimum degree.

        Args:
            t (int): The minimum degree of the B-tree.
        """
        self.t = t
        # Start with an empty root that is a leaf.
        self.root = BTreeNode(t, leaf=True)

    def insert(self, key):
        """
        Inserts a new key into the B-tree, maintaining the B-tree properties.
        If the root node is full (has 2t-1 keys) before insertion,
        the root is split and the tree height increases by one.

        Args:
            key (any): The key to be inserted. This could be a simple integer
                       or a tuple like (i_feat, name). By default, the code compares
                       key[0] if it is a tuple.
        """
        root = self.root

        # If the root is full, split it first.
        if len(root.keys) == 2 * self.t - 1:
            # Create a new node that will become the new root
            new_root = BTreeNode(self.t, leaf=False)
            # The old root becomes the first child of the new root
            new_root.children.append(root)

            # Split the old root, which is at index 0 in new_root.children
            self.split_child(new_root, 0)

            # Update the root reference
            self.root = new_root

            # Insert the key into the newly adjusted tree
            self.insert_non_full(self.root, key)
        else:
            # If the root is not full, just insert in non-full node
            self.insert_non_full(root, key)

    def insert_non_full(self, node, key):
        """
        Inserts a new key into a node that is known to have space for it (not full).

        If `node` is a leaf, the key is inserted directly, preserving sorted order.
        If `node` is not a leaf, find the correct child to descend into, splitting
        that child if necessary before continuing.

        Args:
            node (BTreeNode): The node that is not full, where the insertion will start.
            key (any): The key to insert.
        """
        if node.leaf:
            # Insert the key into the sorted list of keys in the leaf node.
            i = len(node.keys) - 1
            # We assume if the key is a tuple (i_feat, name), we compare i_feat (key[0])
            key_id = key[0] if isinstance(key, tuple) else key

            # Move backward until we find the correct position to insert
            while i >= 0:
                current_id = node.keys[i][0] if isinstance(node.keys[i], tuple) else node.keys[i]
                if current_id > key_id:
                    i -= 1
                else:
                    break
            # Insert the key into the correct position
            node.keys.insert(i + 1, key)
        else:
            # The node is an internal node; we need to find the child to descend into.
            i = len(node.keys) - 1
            key_id = key[0] if isinstance(key, tuple) else key

            # Locate the child index where the key must be inserted
            while i >= 0:
                current_id = node.keys[i][0] if isinstance(node.keys[i], tuple) else node.keys[i]
                if current_id > key_id:
                    i -= 1
                else:
                    break
            i += 1  # Child index is one more than the position found

            # If the chosen child is full, split it first
            if len(node.children[i].keys) == 2 * node.t - 1:
                self.split_child(node, i)

                # After splitting, decide which child to go into.
                # Compare again with the promoted key at index i in the current node.
                if isinstance(key, tuple):
                    if key[0] > node.keys[i][0]:
                        i += 1
                else:
                    if key > node.keys[i]:
                        i += 1

            # Recursively insert into the chosen (and now non-full) child
            self.insert_non_full(node.children[i], key)

    def split_child(self, parent, index):
        """
        Splits a full child of the parent node at the given index into two nodes.
        The median key from the full child is moved up into the parent,
        and the child is split into two separate nodes (left and right of the median).

        Args:
            parent (BTreeNode): The parent node containing the child to be split.
            index (int): The index of the child within parent's 'children' list.
        """
        t = self.t
        node_to_split = parent.children[index]

        # Create a new node that will hold the right half of node_to_split's keys
        new_node = BTreeNode(t, leaf=node_to_split.leaf)

        # The median key is at position t-1 in the node_to_split
        median_key = node_to_split.keys[t - 1]

        # new_node takes the keys to the right of the median
        new_node.keys = node_to_split.keys[t:]  # from t to the end
        # node_to_split keeps the keys to the left of the median
        node_to_split.keys = node_to_split.keys[:t - 1]

        # If the original child is not a leaf, split its children as well
        if not node_to_split.leaf:
            new_node.children = node_to_split.children[t:]
            node_to_split.children = node_to_split.children[:t]

        # Insert the median key into the parent at the correct position
        parent.keys.insert(index, median_key)
        # Insert the new_node (right child) into the parent's children list
        parent.children.insert(index + 1, new_node)

if __name__ == '__main__':

    # TODO insert only i_feat and field_name
    # TODO add method to get value
    # TODO add possibility to make index on multi field_name

    catalog_geolayer = geoformat.csv_to_geolayer(
        path="/home/x2025202@ratpsmart.local/code/potagis/potagis/data/catalog.csv",
        delimiter=";",
        force_field_conversion=True,
        field_name_filter=["nom"]
    )

    print(catalog_geolayer)