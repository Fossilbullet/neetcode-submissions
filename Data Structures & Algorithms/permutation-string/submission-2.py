class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1hashset = defaultdict(int)
        movinghashset = defaultdict(int)

        if(len(s1) == 0 or len(s2) == 0 or len(s2) < len(s1)):
            return False

        for letter in s1:
            s1hashset[letter] = s1hashset[letter] + 1
        
        l = 0
        r = l + len(s1) - 1


        for letter in (s2[l:(r+1)]):
            movinghashset[letter] = movinghashset[letter] + 1
    
        while(r < len(s2)):
            if(s1hashset == movinghashset):
                return True
            else:
                if(r+1 >= len(s2)):
                    break
    
                movinghashset[s2[l]] = movinghashset[s2[l]] - 1
                if(movinghashset[s2[l]] == 0):
                    movinghashset.pop(s2[l])
                l = l + 1
                r = r + 1
                movinghashset[s2[r]] = movinghashset[s2[r]] + 1


        return False


