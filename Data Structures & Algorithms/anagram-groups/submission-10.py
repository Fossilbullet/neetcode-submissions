class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        returnedset = {}

        for string in strs:
            chararray = [0] * 26
            for letter in string:
                chararray[ord(letter)-ord('a')] = chararray[ord(letter)-ord('a')] + 1
            
            key = tuple(chararray)
            if(key in returnedset):
                returnedset[key].append(string)
            else:
                returnedset[key] = [string]
            
        return list(returnedset.values())




