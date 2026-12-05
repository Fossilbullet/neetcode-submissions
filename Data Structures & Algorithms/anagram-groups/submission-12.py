class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashMap = {}
        
        for string in strs:
            letArr = [0] * 26
            for letter in string:
                letArr[ord(letter)-ord('a')] += 1
            
            key = tuple(letArr)
            if(key in hashMap):
                hashMap[key].append(string)
            else:
                hashMap[key] = [string]
        
        return list(hashMap.values())
            
