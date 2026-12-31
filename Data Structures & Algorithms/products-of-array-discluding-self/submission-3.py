class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # divide the array into 2 parts: product on the left side
        # and product on the right side 
        # then combine the 2 arrays by multplying corresponding indexes. 

        leftProductArray = []
        rightProductArray = []
        
        prod1 = 1
        for num in nums: 
            leftProductArray.append(prod1)
            prod1*=num
            
        prod2 = 1
        
        for j in range(len(nums)-1,-1,-1): 
            rightProductArray.append(prod2)
            prod2*=nums[j]
        
        rightProductArray.reverse()
        result = []
        for i in range(len(rightProductArray)): 
            finalProduct = leftProductArray[i] * rightProductArray[i]
            result.append(finalProduct)
        return result
            
                
        