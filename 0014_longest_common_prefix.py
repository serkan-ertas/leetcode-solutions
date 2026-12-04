class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        first = strs[0]
        for counter in range(len(first)):
            check_str = first[counter]
            for s in strs:
                if len(s) <= counter or s[counter] != check_str:
                    return first[:counter]
        return first


# İlk çözümüm:
#
# class Solution:
#     def longestCommonPrefix(self, strs: list[str]) -> str:
#         if len(strs) == 1:
#             return strs[0]
#
#         lc_prefix = ""
#         counter = 0
#         break_flag = False
#         while not break_flag:
#             for idx, s in enumerate(strs):
#                 if len(s) <= counter:
#                     break_flag = True
#                     break
#                 else:
#                     if idx == 0:
#                         check_str = s[counter]
#                     elif idx == len(strs) - 1:
#                         if s[counter] == check_str:
#                             lc_prefix += check_str
#                             counter += 1
#                         else:
#                             break_flag = True
#                             break
#                     else:
#                         if s[counter] != check_str:
#                             break_flag = True
#                             break
#         return lc_prefix
