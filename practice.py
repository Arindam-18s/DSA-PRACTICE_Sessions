# 31. Next Permutation - A permutation of an array of integers is an arrangement of its members into a sequence 
                     # or linear order. For example, for arr = [1, 2, 3], the following are all the permutations 
                     # of arr: [1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]. The next permutation 
                     # of an array of integers is the next lexicographically greater permutation of its integer.
                     # Think of it like - 1 2 3 < 1 3 2 < 2 1 3 < 2 3 1 < 3 1 2 < 3 2 1
        # Now with examples - Input: nums = [1,2,3], Output: [1,3,2] | Input: nums = [3,2,1], Output: [1,2,3]
                                                                    #| Input: nums = [1,1,5], Output: [1,5,1]

# Brute Force - Generate all the permutations of the sorted original input and return the permutation after that

class Solution:
    def generate_all_perms(self, original, curr_arr, used, output):
        if len(curr_arr) == len(original):
            output.append(curr_arr.copy())  # Most Brute force way, TLE or MLE is Confirmed, even with constraints 
            return                                                              # Like, 1 < len(nums) < 100
        seen_at_this_level = set()
        for idx in range(len(original)):
            if idx in used or original[idx] in seen_at_this_level:         # Time - O(n! . n) and Space - O(n! . n)
                continue
            seen_at_this_level.add(original[idx])
            curr_arr.append(original[idx])
            used.add(idx)
            self.generate_all_perms(original, curr_arr, used, output)
            curr_arr.pop()
            used.remove(idx)
        return output

    def nextPermutation(self, nums: list[int]) -> None:
        original = sorted(nums)
        ans = self.generate_all_perms(original, [], set(), [])
        for i in range(len(ans)):
            if ans[i] == nums:
                if i + 1 < len(ans):
                    nums[:] = ans[i + 1]
                else:
                    nums[:] = ans[0]
                return nums

                            # Most Optimal Solution - Usimg Larger Prefix Match
    def nextPermutation_Most_Optimal(self, nums: list[int]) -> None:
        N = len(nums)                    # Time - O(n) and Space - O(n)
        Dip_index = -1

        # Step 1: Find the rightmost dip where nums[i] < nums[i + 1]
        for i in range(N - 2, -1, -1):      # - figure out the break point
            if nums[i] < nums[i + 1]:
                Dip_index = i
                break

        # If no dip exists, reverse the entire array for the smallest permutation, In that case the reversed array 
        if Dip_index == -1:      # will be the lexiographycally smallest permuation of thr given arr, as desc. in the question
            nums[:] = nums[::-1]    
            return

        # Step 2: Swap with the rightmost element strictly greater than nums[Dip_index]
        for i in range(N-1, -1, -1):
            if nums[i] > nums[Dip_index]:                  # Find someone who is greater than the Dip index (break Point)
                nums[i], nums[Dip_index] = nums[Dip_index], nums[i]       # and is the most closest with the break point
                break                                   

        # Step 3: Reverse only the suffix after Dip_index
        nums[:] = nums[:Dip_index + 1] + nums[Dip_index + 1:][::-1] # Keep the remaining elements in sorted ascending order
        return nums                                     
        
sol = Solution()
print(sol.nextPermutation_Most_Optimal([2, 1, 5, 4, 3, 0, 0]))