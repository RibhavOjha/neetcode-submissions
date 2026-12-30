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
            if s_character_count[char]<0:
                 return False
            s_character_count[char]-=1
        
        #either 0 or positive values would be left
        for val in s_character_count.values(): 
            if val != 0: 
                return False
        
        return True
        


        