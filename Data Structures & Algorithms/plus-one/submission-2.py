class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        if(len(digits) == 0):
            return [1]
        
        digits[len(digits)-1] = digits[len(digits)-1] + 1
        if(digits[len(digits)-1] > 9):
            digits = self.plusOne(digits[0:len(digits)-1]);
            digits.append(0)
        
        return digits
