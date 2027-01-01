class Solution:
    def countDigitOccurrences(self, nums: list[int], digit: int) -> int:
        count = 0
        for i in range (len(nums)):
            count += str(nums[i]).count(str(digit))
        

        return count