class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if(len(s1) == 0 or len(s2) == 0 or len(s2) < len(s1)):
            return False
        
        s1hashmap = defaultdict(int)
        movinghashmap = defaultdict(int)

        for letter in s1:
            s1hashmap[letter] = s1hashmap[letter] + 1

        l = 0
        r = len(s1)-1

        for letter in s2[l:(r+1)]:
            movinghashmap[letter] = movinghashmap[letter] + 1
        
        while(r < len(s2)):
            if(s1hashmap == movinghashmap):
                return True
            else:
                movinghashmap[s2[l]] = movinghashmap[s2[l]] - 1
                if(movinghashmap[s2[l]] == 0):
                    movinghashmap.pop(s2[l])
                l = l + 1
                r = r + 1
                if(r < len(s2)):
                    movinghashmap[s2[r]] = movinghashmap[s2[r]] + 1

        return False