class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        l, r = max(nums), sum(nums)

        def canSum(m):
            curSubs = 1
            curSum = 0

            for n in nums:
                if curSum + n > m:
                    curSubs += 1
                    curSum = 0
                curSum += n
            return curSubs <= k

        while l <= r:
            m = l + (r - l) // 2
            if canSum(m):
                r = m - 1
            else:
                l = m + 1
        return l
