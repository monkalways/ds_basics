"""
Definition for a binary tree node.
"""
from typing import Optional


class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

class ArrToTree:
    def __init__(self):
        self.global_arr = []
        self.result = []

    def array_to_tree(self, arr):
        self.global_arr = arr
        root = TreeNode(self.global_arr[0])
        self.recur(0, root)
        # self.preorder(root)
        return root

    def recur(self, index, current_node):
        val = self.global_arr[index]
        length = len(self.global_arr) - 1

        if index == 0:
            self.root = current_node
        
        if index * 2 + 1 <= length:
            left_node = TreeNode(self.global_arr[index * 2 + 1])
            current_node.left = left_node
            self.recur(index * 2 + 1, left_node)

        if index * 2 + 2 <= length:
            right_node = TreeNode(self.global_arr[index * 2 + 2])
            current_node.right = right_node
            self.recur(index * 2 + 2, right_node)

class Solution:
    def __init__(self):
        self.count = 0

    def monotonic_subtree_count(self, root: Optional[TreeNode]) -> int:
        self.is_monotonic_subtree(root)
        return self.count

    def is_monotonic_subtree(self, current: TreeNode) -> bool:
        if not current:
            return False

        if not current.left and not current.right:
            self.count += 1
            return True

        sub_left = self.is_monotonic_subtree(current.left)
        sub_right = self.is_monotonic_subtree(current.right)

        left = False
        right = False

        if sub_left and current.val == current.left.val:
            left = True

        if sub_right and current.val == current.right.val:
            right = True

        if (left and right) or (left and not current.right) or (right and not current.left):
            self.count += 1
            return True

        return False
    

arr = [1, 1, 5, 1, None, None, 5]
tree = ArrToTree().array_to_tree(arr)
count = Solution().monotonic_subtree_count(tree)
print(count)