from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        similar_words=defaultdict(list)
        final_ana=[]

        for i in strs:
            key = "".join(sorted(i))
            similar_words[key].append(i) 
        
        for k in similar_words.values():
            final_ana.append(k)

        return final_ana
