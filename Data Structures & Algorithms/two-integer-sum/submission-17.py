from collections import defaultdict

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        num_indices = defaultdict(list)
        final_indices=[]

        for i in range(len(nums)):
            num_indices[nums[i]].append(i)

        
        for k in nums:
            difference=target-k

            if difference in num_indices and difference!=k:
                final_indices.append(num_indices[k][0])
                final_indices.append(num_indices[difference][0])
                break

            if difference == k and len(num_indices[k]) >= 2:
                final_indices.append(num_indices[k][0])
                final_indices.append(num_indices[k][1])
                break            
        
        return(final_indices)
            

                



