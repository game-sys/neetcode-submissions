from collections import defaultdict
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        unique=set(nums)
        all_indices=defaultdict(list)
        indices=[]

        for i in range(len(nums)):
            all_indices[nums[i]].append(i)
        
        for k in nums:
            difference=target-k

            if difference == k and len(all_indices[k]) == 1:
                continue

            if difference in unique:
                indices.append(all_indices[k][0])
                if all_indices[k][0] == all_indices[difference][0]:
                    indices.append(all_indices[difference][1])
                else:
                    indices.append(all_indices[difference][0])
                break

        return indices




        