from collections import defaultdict

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        count_s = defaultdict(int)
        count_t = defaultdict(int)

        for s_i in s:
            count_s[s_i] = count_s[s_i]+1
        
        for t_i in t:
            count_t[t_i] = count_t[t_i]+1

        if count_s == count_t:
            return True
        else:
            return False

         