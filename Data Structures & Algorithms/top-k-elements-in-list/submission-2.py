from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        count_freq=defaultdict(int)
        
        for i in nums:
            count_freq[i]=count_freq[i]+1

        most_freq= sorted(count_freq, key=lambda name: count_freq[name], reverse=True)

        return (most_freq[:k])
        