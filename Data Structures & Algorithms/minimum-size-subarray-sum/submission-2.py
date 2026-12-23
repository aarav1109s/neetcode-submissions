class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        if target > sum(nums):
            return 0
        
        l, r = 0, 0
        res = float("inf")
        cur = 0
        while r < len(nums):
            cur += nums[r]
            while cur >= target:
                res = min(res, r - l + 1)
                cur -= nums[l]
                l += 1
            r += 1

        return res
