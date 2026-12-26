from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        nums_frequency=defaultdict(int)
        
        for i in nums:
            nums_frequency[i]=nums_frequency[i]+1
        
        
        nums_frequency_sorted=sorted(nums_frequency, key=lambda num: nums_frequency[num], reverse=True)

        return(nums_frequency_sorted[:k])
