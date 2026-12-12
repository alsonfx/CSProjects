import random
class TreeNode:
  def __init__(self, item, left=None, right=None):
    self.item = item
    self.left = left
    self.right = right

def create_tree(node_list):
    # base case: nodes list is empty
    if node_list == []:
        return None

    # Make middle node root
    mid_index = len(node_list) // 2
    root_node = node_list[mid_index]

    # make root.left sorted values from left half of list
    root_node.left = create_tree(node_list[:mid_index])
    root_node.right = create_tree(node_list[mid_index+1:])

    return root_node

def search_bt(root, key):
    # base case 1: tree is empty
    if root is None:
        return False
    # base case 2: node matches key
    if root.item == key:
        return True

    # recursive step: return if key is in left or right child trees
    in_left = search_bt(root.left, key)
    in_right = search_bt(root.right, key)

    return in_left or in_right

def search_bst(root, key):
    # Base case 1: tree is empty
    if root is None:
        return False
    # base case 2: node matches key
    if root.item == key:
        return True

    # recursive step:
    # if item is less than key, search for key in left tree
    if root.item > key:
        return search_bst(root.left, key)

    # If item is greater than key, search for key in right tree
    if root.item < key:
        return search_bst(root.right, key)


def sum_all_nodes(root):
    # base case: empty tree
    if root is None:
        return 0

    # recursive step: return the sum of child nodes
    # including the current node
    sum_left = sum_all_nodes(root.left)
    sum_right = sum_all_nodes(root.right)
    return root.item + sum_left + sum_right

def range_sum(root, min_val, max_val):
    # base case: empty tree
    if root is None:
        return 0
    
    # recursive step: calculate sum of each child and return sum
    left_sum = range_sum(root.left, min_val, max_val)
    right_sum = range_sum(root.right, min_val, max_val)
    
    # If key of node is within range, include with sum
    # otherwise, do not.
    if root.item >= min_val and root.item <= max_val:
        return root.item + left_sum + right_sum
    return left_sum + right_sum

def are_identical(root1, root2):
    # base case 1: both trees are empty
    if root1 is None and root2 is None:
        return True
    # base case 2: only one tree is empty
    if root1 is None and root2 or root2 is None and root1:
        return False

    # recursive step: if keys match, check if left and right nodes are identical
    if root1.item == root2.item:
        left_match = are_identical(root1.left, root2.left)
        right_match = are_identical(root1.right, root2.right)
        return left_match and right_match
    
    # If keys do not match, not identical
    return False
    


def main():
    # Create 10 nodes for a BT and BST
    values = [random.randint(1, 100) for _ in range(10)]
    bt_nodes = [TreeNode(x) for x in values]
    values.sort()
    bst_nodes = [TreeNode(x) for x in values]

    # Create 15 nodes for a balanced BT and BST
    bal_values = [random.randint(1, 100) for _ in range(15)]
    bal_bt_nodes = [TreeNode(x) for x in bal_values]
    bal_values.sort()
    bal_bst_nodes = [TreeNode(x) for x in bal_values]

    # Create the trees
    root_bt = create_tree(bt_nodes)
    root_bst = create_tree(bst_nodes)
    root_bal_bt = create_tree(bal_bt_nodes)
    root_bal_bst = create_tree(bal_bst_nodes)

    # Create a BST that mimics quiz
    quiz_values = [-1, 3, 5, 7, 9, 10, 12]
    quiz_nodes = [TreeNode(x) for x in quiz_values]
    quiz_tree = create_tree(quiz_nodes)
    quiz_tree_2 = create_tree(quiz_nodes)

    print(f"Test search_bt for True value: {search_bt(root_bt, values[random.randint(0, 9)]) == True}")
    print(f"Test search_bt for False Value: {search_bt(root_bt, 210) == False}")
    print(f"Test sum_all_nodes: {sum_all_nodes(root_bt) == sum(values)}")
    
    print(f"Test search_bst for True value: {search_bst(root_bst, values[random.randint(0,9)]) == True}")
    print(f"Test search_bst for False value: {search_bst(root_bst, 210) == False}")
    print(f"Test sum_all_nodes: {sum_all_nodes(root_bst) == sum(values)}")

    print(f"Test range_sum for min ({0}) max ({100}): {range_sum(root_bal_bst, 0, 100) == sum(bal_values)}")
    test_sum = 0
    for num in bal_values:
        if num >= 20 and num <= 60:
            test_sum += num
    print(f"Test range_sum for min (20) max (60): {range_sum(root_bal_bst, 20, 60) == test_sum}")

    print(f"Test range_sum for min (2) max (10): {range_sum(quiz_tree, 2, 10) == 34}")
    print(f"Test range_sum for min (3) max (8): {range_sum(quiz_tree, 3, 8) == 15}")
    print(f"Test range_sum for min (10) max (20): {range_sum(quiz_tree, 10, 20) == 22}")
    print(f"Test range_sum for min (20) max (30): {range_sum(quiz_tree, 20, 30) == 0}")

    print(f"Test art_identical for matching trees: {are_identical(quiz_tree, quiz_tree_2) == True}")
    print(f"Test art_identical for non-matching trees: {are_identical(root_bal_bt, quiz_tree_2) == False}")
    print(f"Test art_identical for matching trees: {are_identical(root_bal_bt, root_bal_bt) == True}")


    

if __name__ == "__main__":
    main()