class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        returnedlist = []
        hashm = {}
        for stri in strs:
            temphash = {}
            for letter in stri:
                if letter in temphash:
                    temphash[letter] += 1
                else:
                    temphash[letter] = 1
            
            temphash = tuple(sorted(stri))
            if temphash in hashm:
                hashm[temphash].append(stri)
            else:
                hashm[temphash] = [stri]
        
        return list(hashm.values())