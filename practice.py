class Solution:
    def subarr_rec(self, start: int, end: int, nums: list[int], output: list[list[int]]) -> list[list[int]]:
        if start == len(nums):
            return output
        if end == len(nums):
            return self.subarr_rec(start + 1, start + 1, nums, output)

        output.append(nums[start : end + 1])
        return self.subarr_rec(start, end + 1, nums, output)

    def smallestUniqueSubarray(self, nums) -> int:
        outputs = self.subarr_rec(0, 0, nums, [])
        maps = {}
        for lists in outputs:
            if lists in maps:
                maps[lists] += 1
            else:
                maps[lists] = 1

        print(outputs)

# sol = Solution()
# print(sol.smallestUniqueSubarray([2,1,2,3,3]))



