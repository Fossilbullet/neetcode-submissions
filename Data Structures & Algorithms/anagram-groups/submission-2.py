class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = defaultdict(list)

        for string in strs:
            lettercounts = [0] * 26
            for char in string:
                lettercounts[ord(char)-ord("a")] = lettercounts[ord(char)-ord("a")] + 1
            
            result[tuple(lettercounts)].append(string)
        
        return list(result.values())



