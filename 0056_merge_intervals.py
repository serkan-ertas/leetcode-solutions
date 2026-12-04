# Aralıkları başlangıca göre sıralar, her aralığı sonuç listesinin son elemanıyla karşılaştırır:
# çakışmıyorsa yeni aralık olarak ekler, çakışıyorsa son aralığın bitişini günceller. O(n log n) zaman.
class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort(key=lambda x: x[0])
        merged = []

        for start, end in intervals:
            if not merged or start > merged[-1][1]:
                merged.append([start, end])
            else:
                merged[-1][1] = max(merged[-1][1], end)

        return merged


# Aralıkları sıralayıp yan yana olanları karşılaştırır, çakışanları ilkinde birleştirip ikincisini listeden siler.
# Doğru ama her pop listeyi kaydırdığı için en kötü durumda O(n²) zaman.
#
# class Solution:
#     def merge(self, intervals: list[list[int]]) -> list[list[int]]:
#         intervals.sort(key = lambda x: (x[0], x[1]))
#
#         counter = 0
#         while counter != len(intervals) - 1:
#             curr = intervals[counter]
#             nxt = intervals[counter + 1]
#             if nxt[0] <= curr[1]:
#                 intervals[counter] = [curr[0], max(curr[1], nxt[1])]
#                 intervals.pop(counter + 1)
#             else:
#                 counter += 1
#         return intervals
