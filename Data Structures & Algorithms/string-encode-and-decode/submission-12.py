class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""
        for string in strs:
            encoded_string += " #" + str(len(string)) + " " + string
        return encoded_string

    def decode(self, s: str) -> List[str]:
        returnedStrings = []
        i = 0
        print(s)
        while(i < len(s)-2):
            if(s[i]+s[i+1] == " #"):
                j = i+2
                while(s[j] != " "):
                    j += 1
                numElements = int(s[i+2: j+1])
                returnedStrings.append(s[j+1:j+1+numElements])
                i = j+1+numElements
            else:
                i = i + 1

        return returnedStrings
