class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        count = defaultdict(int)

        i, j = 0, 0

        while j < len(nums):
            if (j - i) > k:
                count[nums[i]] -= 1
                i += 1
                
            count[nums[j]] += 1

            if count[nums[j]] == 2:
                return True
            
            j += 1
        return False
