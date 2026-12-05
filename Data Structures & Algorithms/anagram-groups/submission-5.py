class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashtable = defaultdict(list)
        returnedlist = []

        for string in strs:
            chararray = [0] * 26
            for letter in string:
                chararray[(ord(letter)-ord('a'))] = chararray[(ord(letter)-ord('a'))] + 1
            
            key = tuple(chararray)
            hashtable[key].append(string)
        
        for anagramslist in hashtable:
            returnedlist.append(hashtable[anagramslist])
        
        return returnedlist




