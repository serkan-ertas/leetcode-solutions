from collections import defaultdict


# Harfleri sıralanmış kelimeyi key yapıp, defaultdict sayesinde kontrol yapmadan aynı key'e ekleriz.
class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups = defaultdict(list)
        for s in strs:
            sorted_s = "".join(sorted(s))
            groups[sorted_s].append(s)
        return list(groups.values())


# Harfleri sıralanmış kelimeyi key yapıp, key varsa listeye ekler, yoksa yeni liste başlatırız.
#
# class Solution:
#     def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
#         str_map = {}
#
#         for s in strs:
#             sorted_s = ''.join(sorted(s))
#             if sorted_s in str_map:
#                 str_map[sorted_s].append(s)
#             else:
#                 str_map[sorted_s] = [s]
#         return list(str_map.values())
