class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #create a dictionary with keys as nums and value as index
        numsDict = {}
            
            
        #traverse through nums array and check if target-num is in dictionary
        for i, num in enumerate(nums): 
            if target - num in numsDict: 
                index1 = numsDict[target - num]
                index2 = i
                return [index1, index2]
            numsDict[num] = i
    

        