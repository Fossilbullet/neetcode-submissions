class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxarea = 0
        l = 0
        r = len(heights)-1

        while(l < r):
        
            area = ((r-l)*min(heights[l], heights[r]))
            if(area > maxarea):
                maxarea = area

            if(heights[l] >= heights[r]):
                r = r - 1
            else:
                l = l + 1

        return maxarea