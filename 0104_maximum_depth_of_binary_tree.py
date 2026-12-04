# İteratif çözüm: ağacı deque ile kat kat gezer; her turda o kattaki tüm node'ları çıkarıp çocuklarını kuyruğa ekler
# ve derinliği 1 artırır. O(n) zaman, O(w) alan (w: en geniş kattaki node sayısı).
from collections import deque
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        if not root:
            return 0

        queue = deque([root])
        depth = 0

        while queue:
            q_length = len(queue)

            for i in range(q_length):
                node = queue.popleft()
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            depth += 1
        return depth


# Özyinelemeli (recursive) çözüm: bir node'un derinliği, sol ve sağ alt ağaçların derinliklerinin büyüğü + 1'dir.
# O(n) zaman, O(h) alan (h: ağacın yüksekliği); çok derin ağaçlarda Python'un özyineleme sınırına takılabilir.
#
# class Solution:
#     def maxDepth(self, root: TreeNode | None) -> int:
#         if not root:
#             return 0
#         return max(self.maxDepth(root.left), self.maxDepth(root.right)) + 1
