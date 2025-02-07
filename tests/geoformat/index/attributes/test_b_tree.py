import unittest

from tests.data.geolayers.seed_catalog import seed_catalog
from geoformat.index.attributes.b_tree import (
    BTree,
    BTreeNode
)

class TestBTreeInsertion(unittest.TestCase):
    def setUp(self):
        """
        This method is called before each test.
        We initialize a B-tree of minimum degree t=3 (as an example).
        """
        self.t = 3
        self.btree = BTree(t=self.t)

    def test_insert_in_empty_tree(self):
        """
        Insert a single element into an empty B-tree.
        - Verify that the root now contains 1 key.
        - Verify that the root remains a leaf.
        """
        self.assertEqual(len(self.btree.root.keys), 0,
                         "Initially, the B-tree should be empty.")

        self.btree.insert((0, "mache"))
        self.assertEqual(len(self.btree.root.keys), 1,
                         "After inserting one key, the root should contain 1 key.")
        self.assertTrue(self.btree.root.leaf,
                        "The root should remain a leaf after inserting only one key.")

    def test_insert_in_tree_len_2(self):
        """
        Insert a two elements into an empty B-tree.
        - Verify that the root now contains 1 key.
        - Verify that the root remains a leaf.
        """
        self.assertEqual(len(self.btree.root.keys), 0,
                         "Initially, the B-tree should be empty.")

        self.btree.insert((0, "mache"))
        self.btree.insert((1, "bleuet"),)
        self.assertEqual(len(self.btree.root.keys), 2,
                         "After inserting one key, the root should contain 2 keys.")
        self.assertTrue(self.btree.root.leaf,
                        "The root should remain a leaf after inserting only one key.")


    def test_insert_in_tree_len_3(self):
        """
        Insert a three elements into an empty B-tree.
        - Verify that the root now contains 1 key.
        - Verify that the root remains a leaf.
        """
        self.assertEqual(len(self.btree.root.keys), 0,
                         "Initially, the B-tree should be empty.")

        self.btree.insert((0, "mache"))
        self.btree.insert((1, "bleuet"))
        self.btree.insert((3, "artichaut"))
        self.assertEqual(len(self.btree.root.keys), 3,
                         "After inserting one key, the root should contain 3 keys.")
        self.assertTrue(self.btree.root.leaf,
                        "The root should remain a leaf after inserting only one key.")

    def test_insert_multiple_no_split(self):
        """
        Test 2: Insert multiple elements that do NOT trigger a split
        (i.e., fewer than 2t-1 = 5 inserts for t=3).
        - Insert 3 or 4 keys and verify the order of keys in the root.
        - Verify that the root contains all the keys and remains a leaf.
        """
        data = [
            (1, "bleuet"),
            (0, "mache"),
            (3, "artichaut"),
            (2, "tomate cerise")
        ]

        for item in data:
            self.btree.insert(item)

        # The root should have at most 4 keys and still be a leaf
        self.assertTrue(self.btree.root.leaf,
                        "The root should remain a leaf if we haven't exceeded 4 inserts.")
        self.assertEqual(len(self.btree.root.keys), 4,
                         "The root should contain the 4 inserted keys.")

        # Check ordering by i_feat
        sorted_keys = sorted(data, key=lambda x: x[0])
        self.assertListEqual(self.btree.root.keys, sorted_keys,
                             "Keys in the root should be sorted by i_feat.")

    def test_insert_trigger_split(self):
        """
        Test 3: Insert enough elements to trigger at least
        one split of the root.
        - For t=3, the root can hold at most 5 keys (2t-1).
        - At the 6th element, a split should occur.
        - Verify that the root is no longer a leaf.
        - Verify that the root does not exceed 2t-1 keys after the split.
        """
        data = [
            (10, "radis"),
            (5, "coquelicots"),
            (7, "cornichon"),
            (6, "tomates melange"),
            (3, "artichaut"),
            (12, "tournesol")  # The 6th insertion should trigger a split
        ]

        for item in data:
            self.btree.insert(item)

        # After 6 insertions, there should have been at least one split
        self.assertFalse(self.btree.root.leaf,
                         "After a split, the root should no longer be a leaf.")
        self.assertTrue(len(self.btree.root.keys) <= 2 * self.t - 1,
                        "The root must not exceed 5 keys (for t=3).")

        # Additional check: verify each node's size constraints
        self._check_btree_node_sizes(self.btree.root)

    def test_insert_full_dataset(self):
        """
        Test 4: Insert the full provided dataset.
        - We do not yet check for specific key lookups (no search implemented).
        - We do check that the B-tree structure remains valid:
          * No node exceeds 2t-1 keys.
          * Keys within each node remain sorted.
        """
        data_field_name = "nom"
        for i_feat, feature in seed_catalog["features"].items():
            self.btree.insert((i_feat, feature["attributes"][data_field_name]))

        # Check B-tree structure validity
        self._check_btree_node_sizes(self.btree.root)
        self._check_btree_node_order(self.btree.root)

    # =========================================================================
    # Utility methods for checking B-tree structure
    # =========================================================================
    def _check_btree_node_sizes(self, node):
        """
        Recursively ensures that each node respects the B-tree size constraints:
        t-1 <= len(node.keys) <= 2t-1 (except possibly the root).
        """
        if node is not self.btree.root:  # The root can have fewer than t-1 keys
            self.assertGreaterEqual(len(node.keys), self.t - 1,
                                    f"A non-root node must have at least {self.t - 1} keys.")
        self.assertLessEqual(len(node.keys), 2 * self.t - 1,
                             f"A node must not exceed {2 * self.t - 1} keys.")

        if not node.leaf:
            # For an internal node, the number of children should be keys + 1
            self.assertEqual(len(node.children), len(node.keys) + 1,
                             "For an internal node, the number of children must be len(keys) + 1.")

            # Recursively check children
            for child in node.children:
                self._check_btree_node_sizes(child)

    def _check_btree_node_order(self, node):
        """
        Checks that the keys in a node are sorted by their first element (i_feat).
        Then, it calls itself recursively on the children.
        """
        for i in range(len(node.keys) - 1):
            key_i = node.keys[i][0]
            key_next = node.keys[i + 1][0]
            self.assertLess(key_i, key_next,
                            "Keys in a node must be strictly increasing by their i_feat.")

        if not node.leaf:
            for child in node.children:
                self._check_btree_node_order(child)


if __name__ == '__main__':
    unittest.main()
