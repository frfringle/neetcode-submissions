from collections import deque

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        l, r = 0, k
        queue = deque() 
        ret = [max(nums[0:k])] #8

        # queue before running should already be a monotonic decreasing queue
        for i in range(k):
            while queue and nums[queue[-1]] <= nums[i]:
                queue.pop()
            queue.append(i)
        print(queue)

        while r < len(nums):
            if queue[0] == l:
                queue.popleft() 

            while queue and nums[queue[-1]] <= nums[r]: 
                queue.pop()
            
            queue.append(r) 
            ret.append(nums[queue[0]]) 
            r += 1 
            l += 1 


            

        return ret