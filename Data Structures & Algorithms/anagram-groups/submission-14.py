class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        mapping = {}
        for i in strs:
            temp = ''.join(sorted(i))
            if temp in mapping:
                mapping[temp].append(i)
            else:
                mapping[temp] = [i]
        res = []
        for i in mapping.values():
            res.append(i)
        return res