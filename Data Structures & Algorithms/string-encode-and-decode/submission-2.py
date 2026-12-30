class Solution:

    def encode(self, strs: List[str]) -> str:
        encodedString = ""
        for element in strs: 
            length = len(element)
            encodedString+=f"{length}#{element}"
        return encodedString
        
    def decode(self, s: str) -> List[str]:
        print(s)
        result = []
        i = 0 
        j = 0
        while i < len(s): 
            
            if s[i].isdigit(): 
                # we could have two digit or more numbers
                numberofWords = 0
                while s[j]!="#": 
                    j+=1
                numberOfCharsToRead = int(s[i:j])

                # now we know many characters to look for after #
                startIndex = j+1
                endIndex = j+numberOfCharsToRead+1

                currentWord = s[startIndex:endIndex]
                
                result.append(currentWord)

                i = j + numberOfCharsToRead + 1
                j = i
        return result

        
