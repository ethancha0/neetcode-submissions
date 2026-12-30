class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #use a dict
        #value:index

        hashMap = {}

        for i in range(len(nums)): 
            complement = target - nums[i]

            if complement in hashMap:
                return [hashMap[complement], i]
            else: 
                hashMap[nums[i]] = i
        
        
