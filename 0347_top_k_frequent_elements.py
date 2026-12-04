from collections import Counter
import heapq
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        counts = Counter(nums)

        h = []
        for num, count in counts.items():
            heapq.heappush(h, (count, num))
            if len(h) > k:
                heapq.heappop(h)
        ans = [num for _, num in h]
        return ans
