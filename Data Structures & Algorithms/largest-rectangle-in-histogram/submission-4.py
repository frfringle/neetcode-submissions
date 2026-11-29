class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        maxArea = 0
        stk = []
        heights.append(0) # needs to flush stack at end
        for i in range(len(heights)):
            h = heights[i]
            while stk and h <= heights[stk[-1]]:
                popped = stk.pop()
                left = stk[-1] if stk else -1
                maxArea = max(heights[popped] * (i - left - 1), maxArea)
            stk.append(i)

        return maxArea