class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        total = 0
        for i in range(n):
            cur_min = cur_max = nums[i]
            for j in range(i, -1, -1):
                if nums[j] < cur_min:
                    cur_min = nums[j]
                if nums[j] > cur_max:
                    cur_max = nums[j]
                total += cur_max - cur_min
        return total