class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # create a set for o(1) look up. 
        # loop through nums. 
        # for each num, try to keep finding +1 instance until  no longer can find
        # to stop repetitive search, maintain a seen = [] list 
        # return max_count
        if len(nums) == 0: 
            return 0

        max_count = 1
        current_count = 1
        numsset = set(nums)
        

        
        for num in numsset: 
            if (num - 1) not in numsset: 
                consecutiveStreak = num + 1
                while True: 
                    if consecutiveStreak in numsset: 
                        current_count+=1
                        consecutiveStreak+=1
                    else: 
                        break
                if current_count > max_count: 
                    max_count = current_count
                current_count = 1
            

            
        
        return max_count




        