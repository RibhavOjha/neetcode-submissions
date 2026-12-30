class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): return False

        s_character_count = {}

        for char in s: 
            if char not in s_character_count: 
                s_character_count[char] = 1
            else:
                s_character_count[char]+=1
        for char in t:
            if char not in s_character_count: 
                return False
            
            s_character_count[char]-=1
            if s_character_count[char]<0:
                 return False
        
        #either 0 or positive values would be left
        # for val in s_character_count.values(): 
        #     if val != 0: 
        #         return False

        # because we have checked the len of both arrays
        # in the beginning, it is guranteed that both length same
        # so if code reached it here it must contain all 0s
        
        return True
        


        