from collections import defaultdict

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        indices_nums=defaultdict(list)
        final_indices=[]

        for i in range(len(nums)):
            indices_nums[nums[i]].append(i)

        
        for k in nums:
            difference=target-k

            if difference == k and len(indices_nums[k])<2:
                continue


            if difference in indices_nums:
                final_indices.append(indices_nums[k][0])
                if difference == k:
                    final_indices.append(indices_nums[difference][1])
                else:
                    final_indices.append(indices_nums[difference][0])
                break
        
        return(final_indices)
            



        