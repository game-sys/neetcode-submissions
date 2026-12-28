class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        is_seen=set()

        for i in nums:
            if i in is_seen:
                return True
            else:
                is_seen.add(i)
                
        return False
        