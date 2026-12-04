class Solution:
    def _validate(self, node, low, high) -> bool:
        if not node:
            return True
        if not (low < node.val < high):
            return False
        return self._validate(node.left, low, node.val) and self._validate(node.right, node.val, high)

    def isValidBST(self, root: TreeNode | None) -> bool:
        return self._validate(root, float('-inf'), float('inf'))
