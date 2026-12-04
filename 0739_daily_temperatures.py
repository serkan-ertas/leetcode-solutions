class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        ans = [0] * len(temperatures)
        waiting = []
        for idx_t, temp in enumerate(temperatures):
            while waiting and temp > temperatures[waiting[-1]]:
                idx_w = waiting.pop()
                ans[idx_w] = idx_t - idx_w
            waiting.append(idx_t)

        return ans


# İlk çözümüm:
#
# class Solution:
#     def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
#         ans = [0] * len(temperatures)
#         waiting = []
#         for idx_t, temp in enumerate(temperatures):
#             for idx_w, w in reversed(waiting):
#                 if temp > w:
#                     ans[idx_w] = idx_t - idx_w
#                     waiting.pop()
#                 else:
#                     break
#             waiting.append([idx_t, temp])
#
#         return ans
