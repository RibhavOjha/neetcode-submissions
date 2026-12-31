class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # divide the array into 2 parts: product on the left side
        # and product on the right side 
        # then combine the 2 arrays by multplying corresponding indexes. 

        result = []
        
        prod1 = 1
        for num in nums: 
            result.append(prod1)
            prod1*=num
        # rightProductArray = []
        # prod2 = 1
        
        # for j in range(len(nums)-1,-1,-1): 
        #     rightProductArray.append(prod2)
        #     prod2*=nums[j]
        
        # rightProductArray.reverse()
        # result = []
        # for i in range(len(rightProductArray)): 
        #     finalProduct = leftProductArray[i] * rightProductArray[i]
        #     result.append(finalProduct)

        # we do not need a new rightArray and leftArray to save space
        prod1 = 1
        for j in range(len(nums)-1,-1,-1): 
            leftProduct = result[j]
            finalval = leftProduct*prod1
            prod1*=nums[j]
            result[j] = finalval

        return result
            
                
        