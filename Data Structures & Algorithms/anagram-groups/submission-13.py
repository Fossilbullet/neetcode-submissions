class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap = defaultdict(list)
        for string in strs:
            letterArr = [0] * 26
            for letter in string:
                letterArr[ord(letter.lower())-ord('a')] += 1
            hashmap[tuple(letterArr)].append(string)
        
        return list(hashmap.values())

