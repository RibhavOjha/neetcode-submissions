class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        #create a dictionary of counts

        dic = {}
        for num in nums: 
            if num not in dic: 
                dic[num] = 1
            else: 
                dic[num]+=1
        
        #create a dict with keys as frequencies and values as nums

        freq_to_values_map = {}

        for keys, values in dic.items(): 
            if values not in freq_to_values_map: 
                freq_to_values_map[values] = [keys]
            else: 
                freq_to_values_map[values].append(keys)
        
        result = []
        for i in range(len(nums), -1, -1): 
            if i in freq_to_values_map: 
                for n in freq_to_values_map[i]: 
                    result.append(n)
            if len(result)==k: 
                break

        return result 