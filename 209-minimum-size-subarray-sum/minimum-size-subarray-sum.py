class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        left = 0
        right = 0
        subsum = 0
        minimum = float('inf')

        while right < len(nums):
            subsum += nums[right]

            while subsum >= target:
                minimum = min(minimum,right - left + 1)
                subsum -= nums[left]
                left += 1

            right += 1

        if minimum == float('inf'):
            return 0
        else:
            return minimum