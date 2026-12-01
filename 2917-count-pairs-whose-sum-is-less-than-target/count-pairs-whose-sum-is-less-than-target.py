class Solution:
    def countPairs(self, nums: List[int], target: int) -> int:
        low = 0
        high = 1
        count = 0

        for low in range (len(nums)):
            for high in range (low + 1, (len(nums))):
                 if nums[low] + nums[high] < target:
                    count += 1
           
        return count
