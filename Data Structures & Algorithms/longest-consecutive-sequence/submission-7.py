
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums: return 0
       
        found = set(nums)
        longest_seq = 1
        for num in found:
            # if not found, its the start
            if num - 1 not in found:
                current = 1
                while True:
                    if num + current in found:
                        current += 1
                        longest_seq = max(longest_seq, current)
                    else:
                         break

            
        return longest_seq