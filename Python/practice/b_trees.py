# Code to implement a B-tree
# Programmed by Olac Fuentes
# Modified by Diego Aguirre on October 9, 2019


from _typeshed import NoneType
import matplotlib.pyplot as plt


class BTreeNode:
    # Constructor
    def __init__(self, keys=[], children=[], is_leaf=True, max_num_keys=5):
        self.keys = keys
        self.children = children
        self.is_leaf = is_leaf
        if max_num_keys < 3:  # max_num_keys must be odd and greater or equal to 3
            max_num_keys = 3
        if max_num_keys % 2 == 0:  # max_num_keys must be odd and greater or equal to 3
            max_num_keys += 1
        self.max_num_keys = max_num_keys

    def is_full(self):
        return len(self.keys) >= self.max_num_keys


class BTree:
    # Constructor
    def __init__(self, max_num_keys=5):
        self.max_num_keys = max_num_keys
        self.root = BTreeNode(max_num_keys=max_num_keys)

    # ------------- START PROBLEM 1 -------------
    def largest_at_depth(self, d):
        # base case 1: empty tree
        if self is None:
            return None
        # base case 2: depth is 0
        if d == 0:
            return self.keys[-1]

        # recursive step:
        return self.children[-1].largest_at_depth(d-1)
    # --------------- END PROBLEM 1 --------------

    # ------------- START PROBLEM 2 -------------
    def num_nodes_at_depth(self, d):
        # base case 1: empty tree
        if self is None:
            return 0
        # base case 2: depth is 0
        if d == 0:
            return 1
        
        # recursive step:
        sum_of_nodes = 0
        for child in self.children:
            sum += child.num_nodes_at_depth(d-1)
        
        return sum_of_nodes

    # --------------- END PROBLEM 2 --------------

    # ------------- START PROBLEM 3 -------------
    def key_depth(self, k):
        # base case: node is empty
        if self is None:
            return 0
        # base case 2: key is in tree
        if k in self.keys:
            return 1
        
        # recursive step:
        depth = 0
        for child in self.children:
            depth += child.key_depth(k)
        return depth

    # --------------- END PROBLEM 3 --------------

    # ------------- START PROBLEM 4 -------------
    def num_full_nodes(self):
        # base case: empty node
        if self is None:
            return 0
        # base case 2: node is full
        if len(self.keys) == self.max_num_keys:
            return 1
        
        # recursive step:
        full_nodes = 0
        for child in self.children:
            return child.num_full_nodes()
        return full_nodes
    # --------------- END PROBLEM 4 --------------
  
    # ------------- START PROBLEM 5 -------------
    def num_keys_larger_than(self, k):
        # base case: empty node
        if self is None:
            return 0
        
        # recursive step:
        # count the number of values larger than k in current node
        count = 0
        for key in self.key:
            if key > k:
                count += 1
        # count the number of values larger than k in child nodes
        children_count = 0
        for child in self.children:
            children_count += child.num_keys_larger_than(k)
        
        # return total count
        return count + children_count

    # --------------- END PROBLEM 5 --------------
  
    def find_child(self, k, node):
        # Determines value of c, such that k must be in subtree node.children[c], if k is in the BTree
        for i in range(len(node.keys)):
            if k < node.keys[i]:
                return i
        return len(node.keys)

    def insert_internal(self, i, node):

        # node cannot be Full
        if node.is_leaf:
            self.insert_leaf(i, node)
        else:
            k = self.find_child(i, node)
            if node.children[k].is_full():
                m, l, r = self.split(node.children[k])
                node.keys.insert(k, m)
                node.children[k] = l
                node.children.insert(k + 1, r)
                k = self.find_child(i, node)
            self.insert_internal(i, node.children[k])

    def split(self, node):

        mid = node.max_num_keys // 2
        if node.is_leaf:
            left_child = BTreeNode(node.keys[:mid], max_num_keys=node.max_num_keys)
            right_child = BTreeNode(node.keys[mid + 1:], max_num_keys=node.max_num_keys)
        else:
            left_child = BTreeNode(node.keys[:mid], node.children[:mid + 1], node.is_leaf, max_num_keys=node.max_num_keys)
            right_child = BTreeNode(node.keys[mid + 1:], node.children[mid + 1:], node.is_leaf, max_num_keys=node.max_num_keys)
        return node.keys[mid], left_child, right_child

    def insert_leaf(self, i, node):
        node.keys.append(i)
        node.keys.sort()

    def leaves(self):
        return self._leaves(self.root)

    def _leaves(self, node):
        # Returns the leaves in a b-tree
        if node.is_leaf:
            return [node.keys]
        s = []
        for c in node.children:
            s = s + self._leaves(c)
        return s

    def insert(self, i):
        self._insert(i, self.root)

    def _insert(self, i, node):

        if not node.is_full():
            self.insert_internal(i, node)
        else:
            m, l, r = self.split(node)
            node.keys = [m]
            node.children = [l, r]
            node.is_leaf = False
            k = self.find_child(i, node)
            self.insert_internal(i, node.children[k])

    def height(self):
        return self._height(self.root)

    def _height(self, node):
        if node.is_leaf:
            return 0
        return 1 + self._height(node.children[0])

    def print(self):
        self._print(self.root)

    def _print(self, node):
        # Prints keys in tree in ascending order
        if node.is_leaf:
            for t in node.keys:
                print(t, end=' ')
        else:
            for i in range(len(node.keys)):
                self._print(node.children[i])
                print(node.keys[i], end=' ')
            self._print(node.children[len(node.keys)])

    def print_d(self, space):
        self._print_d(space, self.root)

    def _print_d(self, space, node=None):

        # Prints keys and structure of B-tree
        if node.is_leaf:
            for i in range(len(node.keys) - 1, -1, -1):
                print(space, node.keys[i])
        else:
            self._print_d(space + '   ', node.children[len(node.keys)])
            for i in range(len(node.keys) - 1, -1, -1):
                print(space, node.keys[i])
                self._print_d(space + '   ', node.children[i])

    def search(self, k):
        return self._search(k, self.root)

    def _search(self, k, node):
        # Returns node where k is, or None if k is not in the tree
        if k in node.keys:
            return node
        if node.is_leaf:
            return None
        return self._search(k, node.children[self.find_child(k, node)])

    def _set_x(self, dx, node=None):
        if node is None:
            node = self.root
        # Finds x-coordinate to display each node in the tree
        if node.is_leaf:
            return
        else:
            for c in node.children:
                self._set_x(dx, c)
            d = (dx[node.children[0].keys[0]] + dx[node.children[-1].keys[0]] + 10 * len(node.children[-1].keys)) / 2
            dx[node.keys[0]] = d - 10 * len(node.keys) / 2

    def _draw_btree(self, dx, y, y_inc, fs, ax, node):

        # Function to display b-tree to the screen
        # It works fine for trees with up to about 70 keys
        xs = dx[node.keys[0]]
        if node.is_leaf:
            for itm in node.keys:
                ax.plot([xs, xs + 10, xs + 10, xs, xs], [y, y, y - 10, y - 10, y], linewidth=1, color='k')
                ax.text(xs + 5, y - 5, str(itm), ha="center", va="center", fontsize=fs)
                xs += 10
        else:
            for i in range(len(node.keys)):
                xc = dx[node.children[i].keys[0]] + 5 * len(node.children[i].keys)
                ax.plot([xs, xs + 10, xs + 10, xs, xs], [y, y, y - 10, y - 10, y], linewidth=1, color='k')
                ax.text(xs + 5, y - 5, str(node.keys[i]), ha="center", va="center", fontsize=fs)
                ax.plot([xs, xc], [y - 10, y - y_inc], linewidth=1, color='k')
                self._draw_btree(dx, y - y_inc, y_inc, fs, ax, node.children[i])
                xs += 10
            xc = dx[node.children[-1].keys[0]] + 5 * len(node.children[-1].keys)
            ax.plot([xs, xc], [y - 10, y - y_inc], linewidth=1, color='k')
            self._draw_btree(dx, y - y_inc, y_inc, fs, ax, node.children[-1])

    def draw(self):
        # Find x-coordinates of leaves
        ll = self.leaves()
        dx = {}
        d = 0
        for l in ll:
            dx[l[0]] = d
            d += 10 * (len(l) + 1)
            # Find x-coordinates of internal nodes
        self._set_x(dx)
        # plt.close('all')
        fig, ax = plt.subplots()
        self._draw_btree(dx, 0, 30, 10, ax, self.root)
        ax.set_aspect(1.0)
        ax.axis('off')
        plt.show()