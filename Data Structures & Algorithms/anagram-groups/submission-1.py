class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        dic = {}
        for string in strs: 
            #sorted(strs) for anagram will map to same key
            current_key = str(sorted(string))
            if current_key  not in dic: 
                dic[current_key] = [string]
            else:
                dic[current_key].append(string)
        
        return list(dic.values())
            
            



        