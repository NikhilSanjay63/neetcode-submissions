class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        result = nums[0]
        current_max = 1
        current_min = 1

        for i in nums:
            temp_max = current_max * i
            temp_min = current_min * i

            current_max = max(temp_max, temp_min, i)
            current_min = min(temp_max, temp_min, i)

            result = max(result, current_max)
        
        return result