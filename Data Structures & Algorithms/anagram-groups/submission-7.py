class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashtable = {}
        returnedlist = []

        for string in strs:
            chararray = [0] * 26
            for letter in string:
                chararray[(ord(letter)-ord('a'))] = chararray[(ord(letter)-ord('a'))] + 1
            
            key = tuple(chararray)
            if(key in hashtable):
                hashtable[key].append(string)
            else:
                hashtable[key] = [string]
        
        for anagramslist in hashtable:
            returnedlist.append(hashtable[anagramslist])
        
        return returnedlist




