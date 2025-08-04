#
# @lc app=leetcode id=1679 lang=python3
#
# [1679] Max Number of K-Sum Pairs
#

# @lc code=start
from typing import List
from collections import Counter
class Solution:
    def maxOperations(self, nums: List[int], k: int) -> int:
        count = 0
        num_count = Counter(nums)
        
        for num in list(num_count.keys()):
            complement = k - num
            
            if complement in num_count:
                if num == complement:
                    # If both numbers are the same, we can only form pairs from half of their count
                    count += num_count[num] // 2
                else:
                    # Count pairs formed by the current number and its complement
                    pairs = min(num_count[num], num_count[complement])
                    count += pairs
            
            # Remove the counted numbers to avoid double counting
            del num_count[num]
            del num_count[complement]
        
        return count
        
# @lc code=end

