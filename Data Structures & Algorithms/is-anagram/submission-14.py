class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
   
        if len(s) == len(t):
            count_s={}
            count_t={}

            s_seen=set()
            t_seen=set()

            for i in s:
                if i in s_seen:
                    count_s[i]=count_s[i]+1
                else:
                    s_seen.add(i)
                    count_s[i]=1    

            for i in t:
                if i in t_seen:
                    count_t[i]=count_t[i]+1
                else:
                    t_seen.add(i)
                    count_t[i]=1     

            if count_s==count_t:
                return True
            else:
                return False
        else:
            return False