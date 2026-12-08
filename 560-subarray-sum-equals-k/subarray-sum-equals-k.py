
class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        count = {0: 1}
        prefix_sum = 0
        result = 0

        for num in nums:
            prefix_sum += num
            need = prefix_sum - k

            if need in count:
                result += count[need]

            count[prefix_sum] = count.get(prefix_sum, 0) + 1

        return result
