class Solution:
    def isValid(self, s: str) -> bool:
        stack = [];
        for i in range(0, len(s)):
            if(s[i] == "(" or s[i] == "{" or s[i] == "["):
                stack.append(s[i]);
            else:
                if(len(stack) == 0):
                    return False;
                checkval = stack.pop(len(stack)-1)
                if(s[i] == ")" and checkval != "("):
                    return False;
                if(s[i] == "}" and checkval != "{"):
                    return False;
                if(s[i] == "]" and checkval != "["):
                    return False;
        if(len(stack) == 0):
            return True;
        else:
            return False;