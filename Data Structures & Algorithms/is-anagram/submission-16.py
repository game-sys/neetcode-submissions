from collections import defaultdict

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
   
        if len(s) == len(t):
            count_s=defaultdict(int)
            count_t=defaultdict(int)

            for i in s:
                count_s[i]=count_s[i]+1

            for i in t:
               count_t[i]=count_t[i]+1

            if count_s==count_t:
                return True
            else:
                return False
        else:
            return False