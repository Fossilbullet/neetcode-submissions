class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i = 0
        j = len(heights) - 1
        maxArea = float("-inf")

        while (i < j):
            print(i, j)
            area = (j-i) * min(heights[i], heights[j])
            maxArea = max(maxArea, area)
            if heights[i] <= heights[j]:
                i = i + 1
            else:
                j = j - 1
        
        return maxArea


        