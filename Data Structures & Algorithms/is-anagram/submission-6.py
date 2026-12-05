class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
       str1 = dict()
       str2 = dict()
       for si in s:
        if si in str1:
            str1[si] = str1[si] + 1
        else:
            str1[si] = 1
       for ti in t:
        if ti in str2:
            str2[ti] = str2[ti] + 1
        else:
            str2[ti] = 1
       
       if(len(s) > len(t)):
        comparer1 = str1
        comparer2 = str2
       else:
        comparer1 = str2
        comparer2 = str1

       for key in comparer1:
        print(key)
        if key in comparer2:
            print(comparer1[key])
            print(comparer2[key])
            if comparer1[key] != comparer2[key]:
                return False
        else:   
            return False;

       return True;