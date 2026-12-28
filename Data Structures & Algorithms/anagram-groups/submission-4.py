from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        similar_words=defaultdict(list)
        final_list=[]

        for word in strs:    
            key= "".join(sorted(word))
            similar_words[key].append(word)

        for k, v in similar_words.items():
            final_list.append(v)

        return final_list

        
        