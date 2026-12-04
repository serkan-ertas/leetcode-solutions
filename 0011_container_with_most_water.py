class Solution:
    def maxArea(self, height: list[int]) -> int:
        max_area = 0
        idx_left = 0
        idx_right = len(height) - 1

        while idx_left < idx_right:
            area = min(height[idx_left], height[idx_right]) * (idx_right - idx_left)
            max_area = max(max_area, area)

            if height[idx_left] < height[idx_right]:
                idx_left += 1
            else:
                idx_right -= 1

        return max_area
