# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def invertTree(self, root: TreeNode | None) -> TreeNode | None:
        if not root:
            return None

        root.left, root.right = root.right, root.left
        if root.left:
            self.invertTree(root.left)
        if root.right:
            self.invertTree(root.right)

        return root


# İteratif çözüm: node'ları deque ile sırayla gezer, her node'un sol ve sağ çocuğunu yer değiştirip
# çocuklarını kuyruğa ekler. O(n) zaman, O(w) alan (w: en geniş kattaki node sayısı).
#
# from collections import deque
# class Solution:
#     def invertTree(self, root: TreeNode | None) -> TreeNode | None:
#         if not root:
#             return None
#
#         queue = deque([root])
#
#         while queue:
#             node = queue.popleft()
#             node.left, node.right = node.right, node.left
#             if node.left:
#                 queue.append(node.left)
#             if node.right:
#                 queue.append(node.right)
#
#         return root
