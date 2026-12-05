class Solution:

    def encode(self, strs: List[str]) -> str:
        combinedstr = ""
        for string in strs:
            combinedstr = combinedstr + str(len(string)) + "#" + string
        return combinedstr

    def decode(self, s: str) -> List[str]:
        combinedstr = s
        returnedarr = []
        i = 0
        startofnum = 0

        while(i < len(s)):
            while(s[i] != '#'):
                i = i + 1
            print(startofnum)
            print(i)
            j = i + int(s[startofnum:i])
            startofnum = j+1
            print(i, startofnum)
            if(j < len(s)-1):
                returnedarr.append(s[i+1:j+1])
            else:
                returnedarr.append(s[i+1:len(s)])
            
            i = j + 1
        
        return returnedarr
        

