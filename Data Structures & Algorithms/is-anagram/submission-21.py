from collections import defaultdict

class Solution:
    def isAnagram(self, s: str, t: str) -> bool: 
        if len(s) != len (t):
            return False

        s_count=defaultdict(int)
        t_count=defaultdict(int)

        for s_i in s:
            s_count[s_i]=s_count[s_i]+1
        
        for t_i in t:
            t_count[t_i]=t_count[t_i]+1

        if s_count == t_count:
            return True
        else:
            return False
