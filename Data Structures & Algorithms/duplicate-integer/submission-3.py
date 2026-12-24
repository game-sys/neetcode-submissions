class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        tmp_lst=set()
        for i in nums:
            if i in tmp_lst:
                return True
            else:
                tmp_lst.add(i)
        return False
        