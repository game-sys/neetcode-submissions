from collections import defaultdict

class Solution:

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        final_ana=[]
        all_anagrams=defaultdict(list)

        for i in strs:
            key = "".join(sorted(i))
            if key in all_anagrams:
                all_anagrams[key].append(i)
            else:
                all_anagrams[key] = [i]
                
        for k,v in all_anagrams.items():
            final_ana.append(v)

        return final_ana