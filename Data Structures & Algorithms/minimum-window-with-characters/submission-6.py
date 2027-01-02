# my logic passes 42/44 test cases only

# class Solution:
#     def count_str(self, s):
#         sub_str_counts = {}
#         for i in s:
#             if i in sub_str_counts:
#                 sub_str_counts[i] += 1
#             else:
#                 sub_str_counts[i] = 1
#         return sub_str_counts

#     def valid_sub_str(self, t_sub_str_counts, sub_str):
#         curr_sub_str_counts = self.count_str(sub_str)

#         # print(t_sub_str_counts)
#         t_sub_str_keys = set(t_sub_str_counts)
#         curr_sub_str_keys = set(curr_sub_str_counts)

#         # print("t_keys", t_sub_str_keys)
#         # print("c_keys", curr_sub_str_keys)

#         # find all keys of both, sub_str should have all from target
#         # if yes, then loop & check if every value is greater than or equal to target, then return True
#         # print(t_sub_str_counts)
#         for i in t_sub_str_keys:
#             if i not in curr_sub_str_keys:
#                 # print('no keys')
#                 return False

#         for t_key in t_sub_str_keys:
#             # print('t_key: ', t_key)
#             # print('t_sub_str_counts[t_key] :', t_sub_str_counts[t_key])
#             # print('curr_sub_str_counts[t_key] :', curr_sub_str_counts[t_key])
#             if curr_sub_str_counts[t_key] < t_sub_str_counts[t_key]:
#                 print('invalid')
#                 return False

#         return True

#     def minWindow(self, s: str, t: str) -> str:
#         # my idea: use 2-pointer method 
#         # start at i=0, j=0 (or handle len(t) == 1 cases), move j till you find a valid sub_str
#         # once you find a valid sub_str, record it if it's the shortest, then increment i ONE step at a time
#         # stop incrementing i as soon as the sub_str is no longer valid
#         # once it becomes invalid, move j forward again and repeat till j reaches the end

#         if not s or not t or len(t) > len(s):
#             return ""

#         shortest_sub_str = None

#         t_sub_str_counts = self.count_str(t)
#         # print("t_sub_str_counts: ", t_sub_str_counts)

#         curr_sub_str_counts = {}

#         l_idx = 0
#         r_idx = 1

#         while l_idx < r_idx and r_idx <= len(s):
#             curr_sub_str = s[l_idx:r_idx]
#             # print("curr_sub_str: ", curr_sub_str)
#             if self.valid_sub_str(t_sub_str_counts, curr_sub_str):
#                 if shortest_sub_str is None or len(curr_sub_str) < len(shortest_sub_str):
#                     shortest_sub_str = curr_sub_str
#                 # print("shortest_sub_str**********************:", shortest_sub_str)
#                 l_idx += 1
#             else:
#                 r_idx += 1

#         return shortest_sub_str or ""



from collections import Counter


class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t or len(t) > len(s):
            return ""

        need = Counter(t)
        required = len(need)  # Number of unique characters in t that must be satisfied

        window: dict[str, int] = {}
        formed = 0  # Number of unique characters in window meeting need[ch]

        left = 0
        best_len = float("inf")
        best_start = 0

        for right, ch in enumerate(s):
            window[ch] = window.get(ch, 0) + 1
            if ch in need and window[ch] == need[ch]:
                formed += 1

            # Shrink from the left while the window satisfies all of t
            while left <= right and formed == required:
                window_len = right - left + 1
                if window_len < best_len:
                    best_len = window_len
                    best_start = left

                left_ch = s[left]
                window[left_ch] -= 1
                if left_ch in need and window[left_ch] < need[left_ch]:
                    formed -= 1
                left += 1

        return "" if best_len == float("inf") else s[best_start:best_start + best_len]