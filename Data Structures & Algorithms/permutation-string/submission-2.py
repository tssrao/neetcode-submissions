class Solution:

    def permutations_of_string(self, s):
        # perms of s1
        s_counts = {}
        for i in s:
            if i in s_counts:
                s_counts[i] += 1
            else:
                s_counts[i] = 1
        return s_counts

    def checkInclusion(self, s1: str, s2: str) -> bool:
        # 8 mins to decode logic

        s1_counts = self.permutations_of_string(s1)
        print(s1_counts)
        
        for i in range(0, len(s2) - len(s1)+1):
            print("iter", i)
            sub_str = s2[i:i+len(s1)]
            print(sub_str)
            s2_counts = self.permutations_of_string(sub_str)
            if s2_counts == s1_counts:
                return True
        return False