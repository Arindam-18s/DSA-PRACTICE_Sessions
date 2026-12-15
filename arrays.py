from typing import List
# ``````````````````````````````````````````````````
# 896. Monotonic Array - O(n) soln

class Solution(object):
    def isMonotonic(self, nums):
        for i in range(len(nums)):
            lastele = i

        if nums[0] < nums[lastele]:
            for i in range(len(nums) - 1):
                if nums[i] <= nums[i + 1]:
                    continue
                else:
                    return False
            return True
        else:
            for i in range(len(nums) - 1):
                if nums[i] >= nums[i + 1]:
                    continue
                else:
                    return False
            return True

# -------------------------------------------------
# 189. Rotate Array  -> Input: nums = [1,2,3,4,5,6,7], k = 3, Output: [5,6,7,1,2,3,4]

class Solution(object):
    def rotate(self, nums, k):
        n = len(nums)
        temp = [0] * n
        for i in range(n):
            new_index = (i + k) % n
            temp[new_index] = nums[i]
            return temp

# -------------------------------------------------
# Leetcode - 242. Valid Anagram

class Solution(object):  # Time col- O(n^2)
    def isAnagram(self, s, t):
        if len(s) != len(t):
            return False
        temp = list(s)
        for char in t:
            if char in temp:
                temp.remove(char)
            else:
                return False
        return True

class Solution(object):  # Time col- O(n)
    def isAnagram(self, s, t):
        if len(s) != len(t):
            return False

        counts = [0] * 26
        for i in range(len(s)):  # Single loop to populate the frequency array
            counts[ord(s[i]) - ord("a")] += 1
            counts[ord(t[i]) - ord("a")] -= 1

        return not any(
            counts
        )  # Check if any count is not zero using Python's built-in any()

# -------------------------------------------------
# 561. Array Partition

class Solution(object):
    def arrayPairSum(self, nums):
        sum = 0
        nums.sort()
        for i in range(0, len(nums), 2):
            sum = sum + nums[i]
        return sum

# -------------------------------------------------
# 1291. Sequential Digits

def Sequencial_Digit():
    result = []
    sample = "123456789"
    low = high = "Something"
    for length in range(
        2, 10
    ):  # Loop through all possible lengths of sequential numbers (from 2 digits to 9 digits)
        # Slide a window across the sample string
        for start in range(10 - length):
            substring = sample[start : start + length]
            num = int(substring)

            if low <= num <= high:  # Check if the generated number fits in your range
                result.append(num)
            elif num > high:
                break  # Stop early if numbers get too large
    print(result)

# -------------------------------------------------
# two sum - II

class Solution(object):
    def twoSum(self, numbers, target):
        n = len(numbers)
        left = 0
        right = n - 1
        while left < right:
            sum = numbers[left] + numbers[right]
            if sum == target:
                return [left + 1, right + 1]
            elif sum > target:
                right = right - 1
            else:
                left = left + 1
        return [-1, -1]

# -------------------------------------------------
# 15 - 3-SUM

class Solution(object):
    def threeSum(self, nums):
        nums.sort()
        n = len(nums)
        result = set()
        for i in range(n - 2):
            j = i + 1
            k = n - 1

            while j < k:
                target = nums[i] + nums[j] + nums[k]
                if target == 0:
                    result.add((nums[i], nums[j], nums[k]))
                    j += 1
                    k -= 1
                elif target > 0:
                    k -= 1
                else:
                    j += 1

        return [list(triplet) for triplet in result]

# -------------------------------------------------
# 26. Remove Duplicates from Sorted Array

class Solution(object):
    def removeDuplicates(self, nums):
        l = 1  # _________________________________________
        for r in range(1, len(nums)):  # |_0_|_0_|_1_|_1_|_1_|_2_|_3_|_3_|_4_|_4_|
            if (
                nums[r] != nums[r - 1]
            ):  #      L -> only moves when we had found a unique element
                nums[l] = nums[r]  #      R -> moves with the for loop
                l = l + 1
        return l

# -------------------------------------------------
# 2D - Arrays

def TwoD_Arrays():
    rows, cols = 4, 4
    s = "PAYPALISHIRING"
    numRows = 4

    grid = []
    for i in range(cols):
        col = []
        for j in range(rows):
            col.append("")
        grid.append(col)

    char_index = 0
    for i in range(cols):  # Fill the grid column-wise
        for j in range(rows):
            if char_index < len(s):
                grid[j][i] = s[char_index]
                char_index += 1

    for row in grid:  # Print the grid row-by-row to see the result
        print(row)

# -------------------------------------------------------------------------------
# Fibonacci - calculate the closest Fibonacci index and generates the surrounding sequence.

import math
def get_fibonacci_neighbors(X, count=3):
    # Finds the closest Fibonacci number to X and scales up/down by 'count' steps using the Golden Ratio.
    if X <= 0:
        return "Please enter a positive number greater than 0."

    PHI = (1 + math.sqrt(5)) / 2  # The Golden Ratio (~1.6180339887)

    # Step 1: Estimate the index 'n' using the logarithmic formula
    n = round(math.log(X * math.sqrt(5), PHI))

    # Step 2: Calculate the exact baseline Fibonacci number using Binet's formula
    closest_fib = round((PHI**n) / math.sqrt(5))

    # Step 3: Scale up using multiplication
    bigger = []
    current = closest_fib
    for _ in range(count):
        current = round(current * PHI)
        bigger.append(current)

    # Step 4: Scale down using division
    smaller = []
    current = closest_fib
    for _ in range(count):
        current = round(current / PHI)
        smaller.append(current)

    smaller.reverse()  # Reverse smaller list to keep chronological order

    return {
        "Target Input": X,
        "Closest Fibonacci": closest_fib,
        f"Next {count} Smaller": smaller,
        f"Next {count} Bigger": bigger,
    }

# --- Example Usage ---
if __name__ == "__main__":
    random_number = 1000
    result = get_fibonacci_neighbors(random_number, count=3)

    # print(f"Results for input: {result['Target Input']}")
    # print(f"Closest Fibonacci: {result['Closest Fibonacci']}")
    # print(f"Smaller Neighbors: {result[f'Next 3 Smaller']}")
    # print(f"Bigger Neighbors:  {result[f'Next 3 Bigger']}")

# -----------------------------------------------------------------------------------------------------------
# Basic Array Operations

class Basic_Array_Prblems:
    def largest_el_in_array(self, arr):  # Tcol -> 0(N Log N)
        arr.sort()  # Brute force method is to sort the Array and reyturn the last el
        return arr[len(arr) - 1]

    def largest_el_in_array_optimal(self, arr):
        largest = arr[0]  # Tcol -> 0(Log N)
        for i in range(len(arr)):  # Optimal Soln is to set the first el as largest and update it as we go(iterate),
            if (arr[i] >= largest):  # if any element larger than the current largest occurs
                largest = arr[i]
        return largest

    def second_largest_el_in_array(self, arr):
        largest = arr[0]  # Tcol -> 0(Log N)
        second_largest = float("-inf")
        for i in range(len(arr)):
            if arr[i] > largest:
                second_largest = largest
                largest = arr[i]
        return largest, second_largest  # returns Tupple

    def second_smallest_el_in_array(self, arr):
        smallest = arr[0]  # Tcol -> 0(Log N)
        second_smallest = float("inf")
        for i in range(len(arr)):
            if arr[i] < smallest:
                second_smallest = smallest
                smallest = arr[i]
            elif arr[i] < second_smallest:
                second_smallest = arr[issubclass]
        return smallest, second_smallest  # returns Tupple

    def check_if_array_is_Sorted(self, arr):
        for i in range(len(arr)):  # Tcol -> 0(Log N)
            if arr[i] > arr[i - 1]:
                continue
            else:
                return False
        return True  # Return True/False

    def remove_duplicates_from_sorted_array(self, arr):  # Have To Do it In-Place Without any extra space
                                                        # [1, 1, 2, 2, 2, 3, 4, 5, 5, 5] -> [1, 2, 3, 4, 5, _, _, _, _, _]
        # We will be using the Two-Pointer Optimal Approach --- Tcol - O(N), Scol - O(1)

        i = 0
        for j in range(len(arr)):
            if (arr[j] != arr[i]):   # j will move forwars and check if any unique elemnt is in the array rathar tham
                arr[i + 1] = arr[j]  # the current i, when it finds that, we put that el in front of i'th position
                i += 1               # And we move i along, util j is in bound, at last we shall have
        return arr[: (i + 1)]        # all the unique elements plotted until the i+1'th position in the array In-Place

if __name__ == "__main__":
    array = [5, 7, 1, 2, 9, 3, 8]
    array2 = [1, 1, 2, 2, 2, 3, 3, 4]
    sol = Basic_Array_Prblems()
    # print(sol.largest_el_in_array(array))
    # print(sol.largest_el_in_array_optimal(array))
    # print(sol.second_largest_el_in_array(array))
    # print(sol.second_smallest_el_in_array(array))
    # print(sol.remove_duplicates_from_sorted_array(array2))

# -----------------------------------------------------------------------------------------------------------
# Given an array arr[], Left rotate an array by 1 place

def left_rotate_Array_by_1_Place(array,):  # Tcol - O(N), Scol - Space used - (O(N)) cause we are using the existing array
    temp = array[0]  # Extra Space - O(1)
    i, j = 0, 1
    while j < len(array):
        array[i] = array[j]  # array = [1, 2, 3, 4, 5, 6], O/p = [2, 3, 4, 5, 6, 1]
        i += 1
        j += 1
    array[len(array) - 1] = temp
    return array

# -----------------------------------------------------------------------------------------------------------
# Given an array arr[], Left rotate an array by `D`  places

                        # Tcol - O(len(array) + D), Scol - Extra Space -> O(D)
def left_rotate_Array_by_D_Places(D, array):
    if D > len(array):  # If D is larger than length of the array, then we only rotate to places until
        D = D % len(array)  # the mod of D % n = Extra plcs., cause Rotating N places is just getting the same Arr back

    temp = []
    for j in range(D):  # Storing the places that we are actually gonna append at the last of the array
        temp.append(array[j])
        # array = [1, 2, 3, 4, 5, 6] , D = 8    |    O/P = [3, 4, 5, 6, 1, 2]
    i, j = 0, D
    while j < len(array):  # Rotating the array until Len(array) - D places
        array[i] = array[j]
        i += 1
        j += 1

    inserting_index = len(array) - D
    k = 0
    while inserting_index < len(array):  # Putting the the remaining D elements to the back of the main array
        array[inserting_index] = temp[k]  # To complete the rotation
        inserting_index += 1
        k += 1
    return array

    # Tcol - O(2n), Scol - Extra Space -> O(1)   |   Optimal Solution
def left_rotate_Array_by_D_Places_Optimal_Soln(D, array):
    if D > len(array):  # If D is larger than length of the array, then we only rotate to places until
        D = D % len(array)  # the mod of D % n = Extra plcs., cause Rotating N places is just getting the same Arr back

    def reverse(start, end):
        while start <= end:
            array[start], array[end] = array[end], array[start]
            start += 1
            end -= 1

    N = len(array)
    reverse(0, D - 1)  # Reverse first D elements
    reverse(D, N - 1)  # Reverse remaining elements
    reverse(0, N - 1)  # Reverse the entire array
    return array

# -----------------------------------------------------------------------------------------------------------
# 189. Rotate Array - Given an integer array nums, rotate the array to the right by k steps, where k is non-negative.
                    # nums = [1,2,3,4,5,6,7], k = 3     |     Output: [5,6,7,1,2,3,4]

class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        N = len(nums)
        if k > N:
            k = k % N

        def reverse(start, end):
            while start <= end:
                nums[start], nums[end] = nums[end], nums[start]
                start += 1
                end -= 1

        reverse(N - k, N - 1)  # Reverse The Last K elements
        reverse(0, N - k - 1)  # Reverse remaining elements from the first
        reverse(0, N - 1)  # Reverse the entire array
        return nums


# -----------------------------------------------------------------------------------------------------------
# 283. Move Zeroes - Given an integer array nums, move all 0's to the end of it while maintaining
                   # the relative order of the non-zero elements. - IN PLACE

class Solution:
    def moveZeroes_brute_Force(self, nums: list[int]):  # Brute Force - Tcol - O(2N) , Scol - extraSpace - O(N)
        temp = []
        no_of_zeroes = 0
        for i in range(len(nums)):
            if (nums[i] != 0):  #   [0,1,0,3,12,-23,-4,0,1,0] ->  [1, 3, 12, -23, -4, 1, 0, 0, 0, 0]
                temp.append(nums[i])
            else:
                no_of_zeroes += 1

        while no_of_zeroes > 0:
            temp.append(0)
            no_of_zeroes -= 1

        for i in range(len(nums)):
            nums[i] = temp[i]
        return nums

    def moveZeroes_Optimal_using_TwoPointers(self, nums: list[int]):  # Tcol - O(N), Scol - O(1)/extraSpace - None
        zero_starts_at = -1

        for i in range(len(nums)):  #   [0,1,0,3,12,-23,-4,0,1,0] ->  [1, 3, 12, -23, -4, 1, 0, 0, 0, 0]
            if nums[i] == 0:
                zero_starts_at = i
                break

        if (zero_starts_at == -1):  # If there is no zeroes in the array, we do no calculations
            return nums

        j = zero_starts_at  #  J will be always at a Zero
        i = j + 1  #  And i Will be simply Iterating
        while i < len(nums):
            if nums[i] != 0:
                nums[j], nums[i] = nums[i], nums[j]
                j += 1
                i += 1
            else:
                i += 1
        return nums

# -----------------------------------------------------------------------------------------------------------
# Problem - Union of Two Sorted Arrays - Return Union of two sorted arrays combines all unique elements
# from both arrays into a single sorted array, But Don't Repeat any elements.
# Input: a[] = [1, 2, 3, 4, 5],     b[] = [1, 2, 3, 6, 7]  |    Output: [1 2 3 4 5 6 7]

class Solution:
    def findUnion_brute_Force(self, arr1, arr2):  # Time Complexity: O ((N + M)log(N + M))
        union_set = set()  # Space Complexity: O(N + M) extra space used by union_set
        for i in range(len(arr1)):
            union_set.add(arr1[i])

        for j in range(len(arr2)):
            union_set.add(arr2[j])

        op = list(union_set)
        return sorted(op)

                                # Optimal Soln. This runs in O(N1 + N2) time
    def findUnion_Optimal_Soln(self, arr1: list, arr2: list):  # and O(N1 + N2) auxiliary space (for the output list)
        N1, N2 = len(arr1), len(arr2)  # Where N1 = Length of arr1, and N2 = Length of arr2
        i = j = 0                      # Two pointers to traverse arr1 and arr2
        union_array = []               # Stores the final sorted union without duplicates
                                       # Traverse both arrays simultaneously until one reaches the end
        while i < N1 and j < N2:
            if arr1[i] <= arr2[j]:      # Append only if union_array is empty or the last element is different
                if (len(union_array) < 1) or union_array[len(union_array) - 1] != arr1[i]:
                    union_array.append(arr1[i])
                i += 1
            else:                       # Append arr2[j] if it's not a duplicate of the last added element
                if (len(union_array) < 1) or union_array[len(union_array) - 1] != arr2[j]:
                    union_array.append(arr2[j])
                j += 1                  # Append any remaining unique elements from arr2
        
        while j < N2:
            if (len(union_array) < 1) or union_array[len(union_array) - 1] != arr2[j]:
                union_array.append(arr2[j])
                j += 1                  # Append any remaining unique elements from arr1

        while i < N1:
            if (len(union_array) < 1) or union_array[len(union_array) - 1] != arr1[i]:
                union_array.append(arr1[i])
                i += 1

        return union_array

# -----------------------------------------------------------------------------------------------------------
# 349. Intersection of Two Arrays - Given two integer arrays nums1 and nums2, return an array of their intersection.
            # Each element in the result must be unique and you may return the result in any order.
            # `Repeatation` of SAME array elements allowed if multiple corresponding same elements exists in both arrays

class Solution:  # Brute Force Appr.
    def intersection_Brute_Force(self, nums1: list[int], nums2: list[int]) -> list[int]:
        N1, N2 = len(nums1), len(nums2)  # TimeCol: O(N1 x N2), SpaceCol: O(N2)
        Used = [-1] * N2  # N1 = len(nums1), N2 = len(nums2)
        intersection_array = []
        for i in range(N1):  # Iterate through each element in nums1
            for j in range(N2):  # Search for a matching element across nums2
                if (nums1[i] == nums2[j]) and (Used[j] == -1):  # Check if values match and nums2[j] hasn't been paired yet
                    # if nums1[i] not in intersection_array:    # If we Only wanna allow an Item only Once in the O/P Arr
                    intersection_array.append(nums1[i])
                    Used[j] = 1
                    break
            # if nums2[j] > nums1[i]:     # If the Array is Guranteed to be Sorted
            #     break
        return intersection_array

                                        # Optimal Soln. for intersection /w TWO POINTER APPROACH
    def intersection_Optimal_Soln(self, nums1: list[int], nums2: list[int]) -> list[int]:
        nums1.sort()
        nums2.sort()                    # Tcol - O(N1 + N2), Scol - No extra Space - O(1)
        N1, N2 = len(nums1), len(nums2)
        i = j = 0
        intersection_array = []
        while i < N1 and j < N2:
            if (nums1[i] < nums2[j]):  # Whenever The elements Dont Match move the index which has the lowest arr[val]
                i += 1
            elif nums2[j] < nums1[i]:
                j += 1
            else:  # Both are Equal, Extract this info and put the intersection relationship in the O/P array
                # if nums1[i] not in intersection_array:       # If we Only wanna allow an Item only one time in the O/P
                #     intersection_array.append(nums1[i])
                intersection_array.append(nums1[i])
                i += 1  # Whenever The elements Match move both the indexes
                j += 1

        return intersection_array

# -----------------------------------------------------------------------------------------------------------
# 215. Kth Largest Element in an Array - Given an integer array nums and an integer k, return the kth largest element in the array.
# Note that it is the kth largest element in the sorted order, not the kth distinct element.

class Solution:             # Brute Force Approach - Tcol - O(N Log N), Scol - O(N)
    def findKthLargest(self, nums: list[int], k: int) -> int:
        nums.sort()
        arr = nums[::-1]
        if k == 1:
            return arr[0]
        return arr[k - 1] if k - 1 else -1

#   Follow Up - Can you solve it without sorting?
# ```````````````````````````````````````````````` -- Min Heap Approach - Tcol - O(N log k), Scol - O(k)
import heapq
class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        data = []
        heapq.heapify(data)
        for i in range(len(nums)):
            heapq.heappush(data, nums[i])
            if len(data) > k:
                heapq.heappop(data)
        return data[0]

# -----------------------------------------------------------------------------------------------------------
# 268. Missing Number - Input: nums = [9,6,4,2,3,5,7,0,1] Output: 8

class Solution:  # Brute Force Approach - Pythonic / Tcol - O(N*N), Space - O(1)
    def missingNumber_brute_Force(self, nums: list[int]) -> int:
        N = len(nums)
        for i in range(0, N + 1):
            if i not in nums:
                return i

                # Brute Force Approach - Language Independent / Tcol - O(N*N), Space - O(1)
    def missingNumber_brute_Force_2(self, nums: list[int]) -> int:
        N = len(nums)
        for i in range(N + 1):
            flag = 0
            for j in range(N):
                if nums[j] == i:
                    flag = 1
                    break
            if flag == 0:
                return i

                # Better Approach - Using A Single Hash Array, which keeps track of whats in the Original Arr.
    def missingNumber_Hash_Array_Optimal(self, nums: list[int]) -> int:  # And Marks Which element is not in the Orignl
        N = len(nums)
        hash_array = [0] * (N + 1)  # Tcol - O(2N)  /  Scol - O(N)
        for i in range(N):
            hash_array[nums[i]] = 1

        for i in range(len(hash_array)):
            if hash_array[i] == 0:
                return i

                # Optimal Solution 1 : Mathematical Soln. - Missing Num = (Sum of the first N Natural Numbers -
    def missingNumber(
        self, nums: list[int]
    ) -> int:  #                        Sum of the elements in the current Array)
        N = len(nums)
        Sum_of_the_first_N_Natural_Numbers = (
            N * (N + 1)
        ) // 2  # Tcol - O(N)  /  Scol - O(1)
        Sum_of_current_Array = sum(nums)
        return Sum_of_the_first_N_Natural_Numbers - Sum_of_current_Array

                # Optimal Solution 2 : XoR-ing Approach - (XOR of all the Numbers from 0 to N) ^
    def missingNumber(self, nums: list[int]) -> int:    # (XOR of all the numbers of nums array)
        N = len(nums)  # = Mising Number
        XOR1 = 0  # Tcol - O(2*N)
        for i in range(N + 1):       # Xoring Same Numbers Gives 0 -> 2 ^ 2 = 0
            XOR1 = (XOR1 ^ i)        # Xoring 0 and Any other number Gives that Number -> 0 ^ 2 = 2
                                     # In that Logic ~  1 , 2 , 3 , 4 , 5
        XOR2 = 0                     #                  ^   ^   ^   ^   ^
        for j in range(N):           #               ~  1 , 2 ,   , 4 , 5
            XOR2 = (XOR2 ^ nums[j])  #                  0 ^ 0 ^ 3 ^ 0 ^ 0  -->  3 (The Missing Number)
        return XOR1 ^ XOR2


# ----------------------------------------------------------------------------------------------------------------
# 485. Max Consecutive Ones - Given a binary array nums, return the maximum number of consecutive 1's in the array.
# nums = [1,1,0,1,1,1,0,0,1,1,0]   |    Output: 3

class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        i = 0
        N = len(nums)
        max_count = float("-inf")
        temp = 0
        while i < N:
            if nums[i] != 1:
                max_count = max(max_count, temp)
                temp = 0
            else:
                temp += 1
            i += 1
        max_count = max(max_count, temp)
        return max_count

# ---------------------------------------------------------------------------------------------------------------
# 136. Single Number - Given a non-empty array of integers nums, every element appears twice except for one.
            # Find that single one. - Constant Space, and linear Time

nums = [4, 1, 2, 1, 2]
# Better Approach - Time Complexity: O(N), Space Col - O(N)
freq = {}
for n in nums:
    if n not in freq:
        freq[n] = 1
    elif n in freq:
        del freq[n]
# print(next(iter(freq)))

# Optimal Approach - Using XOR Logic -  Time Complexity: O(N), Space Col - O(1)
class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        N = len(nums)  # Xoring Same Numbers Gives 0 -> 2 ^ 2 = 0
        single_num = nums[
            0
        ]  # Xoring 0 and Any other number Gives that Number -> 0 ^ 2 = 2
        for i in range(1, N):  # By that logic, For this - [1, 1, 2, 3, 3, 4, 4]
            single_num = (
                single_num ^ nums[i]
            )  # 1 ^ 1 = 0 | 4 ^ 4 = 0 | 3 ^ 3 = 0 | At last 0 ^ 2 = 2, We Return 2
        return single_num

# ---------------------------------------------------------------------------------------------------
# Problem Statement - Longest Subarray Whose Sum Is Equal To K (Array numbers are all positive) | 1 < nums[i] < 10^5
                # Given an array arr[] containing integers and an integer k, find the length of the longest subarray
                # where the sum of its elements is equal to the given value k. If there is no subarray sum = k, return 0.

# SubArray - Contiguous Part Of the Array | for Arr -[3, 6, 1, 3, 2, 1, 1, 1, 7], Subarrays include - [1,1,1], [6,1,3,2] etc.
# SubSequence - Non-Contiguous - for Arr -[3, 6, 1, 3, 2, 1, 1, 1, 7], SubSeqs include - [6,3,2], [1,1,1,1,7] etc.


def subArr_sum_eq_K_only_positive_numbers():  # Brute Force - With O(N^3) Time Complexity
    nums = [1, 2, 3, 1, 1, 1, 1, 4, 2, 3]
    k = 3
    max_length = 0
    N = len(nums)
    for i in range(N):
        for j in range(i, N):
            curr_sum = 0
            for l in range(i, j + 1):
                curr_sum += nums[l]
            if curr_sum == k:
                print("here", i, j)
                max_length = max(max_length, j - i + 1)
    print(max_length)

def subArr_sum_eq_K_only_positive_numbers2():  # Brute Force 2 - With O(N^2) Time Complexity
    nums = [1, 2, 3, 1, 1, 1, 1, 4, 2, 3]
    k = 3
    max_length = 0
    N = len(nums)
    for i in range(N):
        curr_sum = 0
        for j in range(i, N):
            curr_sum += nums[j]
            if curr_sum == k:
                print("here", i, j)
                max_length = max(max_length, j - i + 1)
    print(max_length)


def subArr_sum_eq_K_only_positive_numbers_Better_Solution():  # Better Solution - Using Hashing
    nums = [1, 2, 3, 1, 1, 1, 1, 4, 2, 3]        #  - With Time Complexity: O(N)   |   Space Complexity: O(N)
    k = 3
    N = len(nums)
    max_length = 0
    current_sum = 0
    pref_sum_hash_map = {}
    for i in range(N):
        current_sum += nums[i]
        if current_sum == k:
            max_length = max(max_length, i + 1)
        remainder = current_sum - k
        if remainder in pref_sum_hash_map:
            max_length = max(max_length, i - (pref_sum_hash_map[remainder]))
            
        if current_sum not in pref_sum_hash_map:
            pref_sum_hash_map[current_sum] = i

    print(max_length)


def subArr_sum_eq_K_only_positive_numbers_Optimal_Solution():  # Optimal Solution - Using Two Pointers
    nums = [1, 2, 3, 1, 1, 1, 1, 4, 2, 3]       #  - With Time Complexity: O(2N)   |   Space Complexity: O(1)
    k = 3
    N = len(nums)
    max_length = 0
    current_sum = nums[0]
    left = right = 0
    while right < N:
        while left <= right and current_sum > k:
            current_sum -= nums[left]
            left += 1
        if current_sum == k:
            max_length = max(max_length, right - left + 1)
        right += 1
        if right < N:
            current_sum += nums[right]
    return max_length

# ---------------------------------------------------------------------------------------------------
# Problem - Longest Subarray with Sum K - Given an array arr[] containing integers and an integer k. find 
        #   the length of the longest subarray where the sum of its elements is equal to the given value k.
        # Main Constraint is, This Time Array Will Have +ve's As well as -ve's in the Array

def subArr_sum_eq_K():                             #   [ -104 ≤ arr[i] ≤ 104 ]
    nums = [1, 2, 3, 1, 1, 1, 1, 4, 2, 3]          # Better Soln. - With Time Complexity: O(N)   |   Space Complexity: O(N)
    k = 3
    N = len(nums)
    max_length = 0
    sum = 0
    pref_sum_hash_map = {}
    for i in range(N):
        sum += nums[i]
        if sum == k:
            max_length = max(max_length, i + 1)
        remainder = sum - k
        if remainder in pref_sum_hash_map:
            max_length = max(max_length, i - (pref_sum_hash_map[remainder]))
            
        if sum not in pref_sum_hash_map:
            pref_sum_hash_map[sum] = i

    print(max_length)

# ---------------------------------------------------------------------------------------------------
# 1 - Two SUM - You are given an array of integers nums and an integer target, 
              # return indices of the two numbers such that they add up to target.

class Solution:                            # Time Complexity: O(N), Space Complexity: O(N)
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        N = len(nums)
        hash_map = {}                      # will store {value: index}
        for i in range(N):
            complement = target - nums[i]  # For each number, check if its "complement" (the number needed to  
            if complement in hash_map:     # reach the target) has already been seen. If yes, you found your pair. If no, 
                return [hash_map[nums[complement]],i]
            hash_map[complement] = i       # remember this number's value and index for future checks.
        return -1

# ---------------------------------------------------------------------------------------------------
# 75. Sort Colors - You are given an array nums with n objects colored red, white, or blue, sort them in-place 
                  # so that objects of the same color are adjacent, with the colors in the order red, white, and blue. 
                  # We will use the integers 0, 1, and 2 to represent the color red, white, and blue, respectively.
                                        # You must solve this problem without using the library's sort function.
class Solution:
    def sortColors(self, nums: list[int]) -> None:      # Better Soln. Two Passes - With Individual Counts and Overwrite
        N = len(nums)                                   #   Time Complexity: O(N), Space Complexity: O(N)
        Zero_count = One_count = Two_count = 0
        for i in range(N):
            if nums[i] == 0:
                Zero_count += 1
            elif nums[i] == 1:
                One_count += 1
            else:
                Two_count += 1
        for j in range(N):
            if Zero_count > 0:
                nums[j] = 0
                Zero_count -= 1
            elif One_count > 0:
                nums[j] = 1
                One_count -= 1
            else:
                nums[j] = 2
                Two_count -= 1
        return nums

                                        # Optimal Soln - Using the Dutch National Flag Algorithm
    def sortColors_Dutch_National_Flag_Soln(self, nums: list[int]) -> None: # Time Complexity: O(N), Space Complexity: O(1)
        N = len(nums)
        # Initialize three pointers to partition the array into four regions:
            # [0 ... low-1]   -> all 0s
            # [low ... mid-1] -> all 1s
            # [mid ... high]  -> unknown/unprocessed elements
            # [high+1 ... N-1]-> all 2s
        low = mid = 0
        high = N - 1
        while mid <= high:          # Process elements until the unknown region is completely exhausted
            if nums[mid] == 0:
                nums[mid], nums[low] = nums[low], nums[mid]   # Move 0 to the front partition and expand both 0s and 1s boundaries
                low += 1
                mid += 1
            elif nums[mid] == 1:    # 1 is already in the correct middle region; just advance mid
                mid += 1
            else:                   # nums[mid] == 2: Move 2 to the back partition and shrink the unknown region.
                nums[mid], nums[high] = nums[high], nums[mid]
                high -= 1           # Do NOT increment mid here because the swapped element from high is still unprocessed

# -----------------------------------------------------------------------------------------------------------
# 169. Majority Element - Given an array nums of size n, return the majority element. The majority element
                        # is the element that appears more than ⌊n / 2⌋ times. 
                # Better Soln - Using Hashing
class Solution:
    def majorityElement(self, nums: list[int]) -> int:     # Time Complexity: O(N)  |   Space Complexity: O(N)
        N = len(nums)
        hash_set = {}
        for i in range(N):
            if nums[i] in hash_set:
                hash_set[nums[i]] += 1
            else:
                hash_set[nums[i]] = 1
        # print(hash_set)
        # print(N // 2)
        for num, count in hash_set.items():
            if count > (N // 2):
                return num
        return -1

                # Optimal Soln. - Moore's Voting Algorithm
class Solution:
    def majorityElement(self, nums: list[int]) -> int:     # Time Complexity: O(N)  |   Space Complexity: O(1)
        N = len(nums)
        count = 0
        elmt = nums[0]
        for i in range(N):
            if count == 0:
                count += 1
                elmt = nums[i]
            elif (nums[i] == elmt):
                count += 1
            else:
                count -= 1
        element_count = 0
        for i in range(N):
            if nums[i] == elmt:
                element_count += 1
        if element_count > (N // 2):
            return elmt
        else:
            return -1

# -----------------------------------------------------------------------------------------------------------
# 53. Maximum Subarray - Given an integer array nums, find the subarray with the largest sum, and return its sum.
                       # nums = [-2,1,-3,4,-1,2,1,-5,4] - o/p -> ([4, -1, 2, 1], 6)

class Solution:                         # Better Soln - Time Col - O(N^2),  Space Col - O(1)
    def maxSubArray(self, nums: list[int]) -> int:
        # Subarray - Contigious part of the array
        nums = [-2,-3,4,-1,-2,1,5,-3]
        N = len(nums)
        max_sum_subarray = float('-inf')
        ans = nums
        for i in range(N):
            curr_sum = 0
            curr_arr = []
            for j in range(i, N):
                curr_arr.append(nums[j])
                curr_sum += nums[j]
                if curr_sum > max_sum_subarray:
                    max_sum_subarray = curr_sum
                    ans = curr_arr
        print(max_sum_subarray, ans)

                                    # Kadane's Algorithm - Time Col - O(N),  Space Col - O(1) 
    def MaxSumSubarr_KadaneAlgo(nums: List[int]):
        N = len(nums)
        sum = 0
        max_sum = float('-inf')
        ans_start = -1
        ans_end = -1
        for i in range(N):
            if sum == 0:        # for keeping a track of the max_sum subarray
                start = i
            sum += nums[i]
            if sum > max_sum:
                max_sum = sum
                ans_start = start
                ans_end = i
            if sum < 0:     # if at any point in time sum becomes lesser than 0 don't carry the sum over cause the sum
                sum = 0     # will not be larger later it will only go more lesser, rathar initialize the sum back to 0.

        print(nums[ans_start : ans_end])
        return max_sum      # although the max_sum can be -ve here

# ----------------------------------------------------------------------------------------------------------------- 
# 2149: Rearrange Array Elements by Sign - A 0-indexed integer array nums of even length n, 
      # containing an equal count of positive ($n/2$) and negative ($n/2$) integers (no zeros).
      # Output: A new array of length n where: Positive numbers occupy all even indices (0, 2, 4,...).
      #         Negative numbers occupy all odd indices (1, 3, 5,...).
      #         Relative order among positives is preserved, and relative order among negatives is preserved.

                            # Brute Force Soln. - Time - O(2N), Space - O(N)
class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        N = len(nums)
        pos = []
        neg = []
        for i in range(N):
            if nums[i] < 0:
                neg.append(nums[i])
            else:
                pos.append(nums[i])
        for i in range(N // 2):
            nums[2 * i] = pos[i]
            nums[2 * i + 1] = neg[i]
        return nums

                            # Optimal Soln. - Time - O(N), Space - O(N)
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        N = len(nums)
        ans = [0] * N
        pos_idx = 0
        neg_idx = 1
        for i in range(N):
            if nums[i] < 0:
                ans[neg_idx] = nums[i]
                neg_idx += 2
            else:
                ans[pos_idx] = nums[i]
                pos_idx += 2
        return ans

# ----------------------------------------------------------------------------------------------------------------- 
# Problem - Alternate Numbers - Given an unsorted array arr containing both positive and negative numbers. 
          # Your task is to rearrange the array and convert it into an array of alternate positive and 
          # negative numbers without changing the relative order. - Array Can Contain UnEven Number of +ve and -ve elements
                                                                #``````````````````````````````````````````````````````````
def Alternate_numbers():
    nums = [-1, 2, 3, 4 , -3, 1, 4, -3]             # Time - O(2N), Space - O(N)
    N = len(nums)
    pos = []
    neg = []

    for i in range(N):
        if nums[i] > 0:
            pos.append(nums[i])
        else:
            neg.append(nums[i])

    if len(pos) > len(neg):
        for i in range(len(neg)):
            nums[2 * i] = pos[i]
            nums[2 * i + 1] = neg[i]

        remaining_pos_idx = len(neg) * 2        # Remainning Elements in the positive elements array
        for j in range(len(neg), len(pos)):
            nums[remaining_pos_idx] = pos[j]
            remaining_pos_idx += 1
    else:
        for i in range(len(pos)):
            nums[2 * i] = pos[i]
            nums[2 * i + 1] = neg[i]

        remaining_pos_idx = len(pos) * 2        # Remainning Elements in the negative elements array
        for j in range(len(pos), len(neg)):
            nums[remaining_pos_idx] = neg[j]
            remaining_pos_idx += 1
    print(nums)

# ----------------------------------------------------------------------------------------------------------------- 
# 121. Best Time to Buy and Sell Stock - You are given an array prices where prices[i] is the price of a given stock 
     # on the ith day. You want to maximize your profit by choosing a single day to buy one stock and 
     # choosing a different day in the future to sell that stock.Return the maximum profit you can achieve from
                        # this transaction. If you cannot achieve any profit, return 0.
                        
class Solution:         # Brute Force - Time - O(N ^ 2)     <- Guarenteed TLE for bigger I/p's
    def maxProfit(self, prices: list[int]) -> int:
        N = len(prices)
        max_profit = float('-inf')
        for i in range(N):
            for j in range(i, N):
                max_profit = max(max_profit, prices[j] - prices[i])
        return max_profit

                        # Optimal Approach - Using DP   |   Time - O(N), Space - O(1)
    def maxProfit(self, prices: list[int]) -> int:
        if len(prices) < 2:
            return 0
        N =  len(prices)
        max_profit = 0
        minimal = prices[0]
        for i in range(1, N):
            cost = prices[i] - minimal
            max_profit = max(max_profit, cost)
            minimal = min(minimal, prices[i])   # While moving updaing the minimal cost
        return max_profit

# ----------------------------------------------------------------------------------------------------------------- 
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
        
# sol = Solution()
# print(sol.nextPermutation_Most_Optimal([2, 1, 5, 4, 3, 0, 0]))

# -----------------------------------------------------------------------------------------------------------------
# Leader In An Array - given an array arr of positive integers. Your task is to find all the leaders in the array. 
                     # An element is considered a leader if it is greater than or equal to all elements to its right. 
                     # The rightmost element is always a leader.

def leaders_in_an_Array(self, arr):
    arr = [30, 10, 10, 5]             #  Example - Input: arr = [16, 17, 4, 3, 5, 2]  |  Output: [17, 5, 2]
    N = len(arr)                      # Time - O(N), Space - O(N)
    # code here
    if N == 1:
        return arr
    leader_so_far = arr[N - 1]
    leader = [arr[N - 1]]
    for i in range(N - 2, -1, -1):
        if arr[i] >= leader_so_far:
            leader_so_far = arr[i]
            leader.insert(0, arr[i])
    return leader

# -----------------------------------------------------------------------------------------------------------------
# 128. Longest Consecutive Sequence - Given an unsorted array of integers nums, return the length of 
                    # the longest consecutive elements sequence. You must write an algorithm that runs in O(n) time.
                    # Input: nums = [100,4,200,1,3,2]  Output: 4

class Solution:             
                            # Brute Force - Time - O(N ^ 2), Space - O(1)
    def longestConsecutiveSubseq_BruteForce(self, nums: List[int]) -> int:
        nums = [102, 4, 100, 1, 101, 3, 2, 1, 1]
        N = len(nums)
        longest_seq_len = 1
        for i in range(N):
            x = nums[i] + 1
            curr_longest = 1
            j = 0
            while j < N:
                if nums[j] == x:
                    curr_longest += 1
                    x += 1
                    j = 0
                else:
                    j += 1  
            longest_seq_len = max(longest_seq_len, curr_longest)
        return longest_seq_len

                            # Better Soln. - Time - O(N Log N), Space - O(1)
    def longestConsecutiveSubseq_Better_Soln(self, nums: List[int]) -> int:
        nums = [102, 4, 100, 1, 101, 3, 2, 1, 1]
        N = len(nums)
        longest_seq_len = 1
        last_smaller = float('-inf')    # Tracks every consecutive unique elements
        curr_seq = 0
        nums.sort()

        for i in range(N):
            if nums[i] == last_smaller + 1:
                last_smaller = nums[i]
                curr_seq += 1
            elif nums[i] > last_smaller + 1:
                last_smaller = nums[i]
                curr_seq = 1
            longest_seq_len = max(longest_seq_len, curr_seq)

        return longest_seq_len

                            # Optimal Soln. - Time - O(3N), Space - O(N)
    def longestConsecutiveSubseq_Optimal_Soln(self, nums: List[int]) -> int:
        if not nums:
            return 0
        nums_set = set(nums)
        longest_seq_len = 1

        for num in nums_set:
            curr_seq = 0
            if num - 1 not in nums_set:     # if there is a sequence which starts with the current num,
                x = num + 1                 # that means current num - 1 doesn't exist in the array
                curr_seq += 1
                while x in nums_set:
                    curr_seq += 1
                    x += 1
                longest_seq_len = max(longest_seq_len, curr_seq)
        return longest_seq_len

# ------------------------------------------------------------------------------------------------------- 
# 73. Set Matrix Zeroes - Given an m x n integer matrix matrix, if an element is 0, set its entire row and column to 0's.
#                         You must do it in place.

from typing import List             # Brute Force Solution - Time Col. - O(n x m) * O(n x m) + O(n x m)
class Solution1:
    def markRow(self, row, matrix, m):
        for i in range(m):
            if matrix[row][i] != 0:
                matrix[row][i] = -1

    def markColumn(self, column, matrix, n):
        for j in range(n):
            if matrix[j][column] != 0:
                matrix[j][column] = -1

    def setMatrixZeroes(self, matrix:List[List[int]])->None:
        n = len(matrix)
        m = len(matrix[0])

        for i in range(n):
            for j in range(m):
                if matrix[i][j] == 0:
                    self.markRow(i, matrix, m)
                    self.markColumn(j, matrix, n)

        for i in range(n):
            for j in range(m):
                if matrix[i][j] == -1:
                    matrix[i][j] = 0

        return matrix

        #---------- Better Solution - Time Col. - O(2 x n x m), Space Col. - O(n) + O(m)
class Solution2:
    def setZeroes_Better_Solution(self, matrix:List[List[int]])->None:
        n = len(matrix)
        m = len(matrix[0])
        rows = [0] * n       # keeps track of every row which has a 0
        cols = [0] * m       # keeps track of every column which has a 0
        for i in range(n):
            for j in range(m):
                if matrix[i][j] == 0:
                    rows[i] = 1
                    cols[j] = 1

        for i in range(n):
            for j in range(m):
                if rows[i] == 1 or cols[j] == 1:
                    matrix[i][j] = 0
        return matrix

        #---------- Optimal Solution - Time Col. - O(n x m), Space Col. - O(1)
    def setMatrixZeroes_Optimal_Soln(self, matrix:List[List[int]]) -> None:
        n = len(matrix)
        m = len(matrix[0])

        col0 = 1
        for i in range(n):
            for j in range(m):
                if matrix[i][j] == 0:   # we consider the 0'th column as our 0 marking pointer for rows,
                    matrix[i][0] = 0    # and we mark it 0 as we encounter a 0 in any of the rows
                    if j != 0:
                        matrix[0][j] = 0
                    else:
                        col0 = 0

        for i in range(1, n):
            for j in range(1, m):
                if matrix[i][j] != 0:
                    # check for col and row
                    if matrix[0][j] == 0 or matrix[i][0] == 0:
                        matrix[i][j] = 0

        if matrix[0][0] == 0:
            for j in range(m):
                matrix[0][j] = 0
        if col0 == 0:
            for i in range(n):
                matrix[i][0] = 0
        return matrix
        
sol = Solution2()
# print(sol.setMatrixZeroes_Optimal_Soln([[1,1,1,1],[1,0,1,1],[1,1,0,1],[1,0,0,1]]))

# ------------------------------------------------------------------------------------------------------- 
# 48. Rotate Image - given an n x n 2D matrix representing an image, rotate the image by 90 degrees (clockwise).
                    # You have to rotate the image in-place | Time -> O(n^2), Space -> O(1)

class Solution:     # Brute Force - Taking Extra Space | | Time -> O(n^2), Space -> O(n^2)
    def rotate(self, matrix: list[list[int]]) -> None:
        output_matrix = [[-1 for _ in range(len(matrix))]for _ in range(len(matrix[0]))]
        N = len(matrix[0])

        for i in range(len(matrix)):                # for every [i][j] in original matrix, the output matrix
            for j in range(len(matrix[0])):         # will hold the same value in the [j of the orinal matrix]
                output_matrix[j][(N - 1) - i] = matrix[i][j]                #        [(N - 1) - i of the original matrix]
        return output_matrix

                # Optimal Soln. in-place | Time -> O(n^2), Space -> O(1)
class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        n = len(matrix)
        for i in range(n):                      # Step I - Transpose The matrix - In Place Transform: (i, j) -> (j, i)
            for j in range(i + 1, n):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]  # [[1,2,3],            [[7,4,1],
                                                                         #  [4,5,6],    =>       [8,5,2],
        for k in range(n):                                               #  [7,8,9]]             [9,6,3]]
            left, right = 0, n - 1              # Step I - Reverse Each Row - In Place  
            while left < right:                                             # Transform: $(j, i) > (j, n - 1 - i)
                matrix[k][left], matrix[k][right] = matrix[k][right], matrix[k][left]
                left += 1
                right -= 1

#---------------------------------------------------------------------------------------------------
# 54. Spiral Matrix - Given an m x n matrix, return all elements of the matrix in spiral order.
                
                # Only One way, Time Col - O(N x M), Space - O(N x M)
class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        N = len(matrix)     # no. of rows
        M = len(matrix[0])  # no. of cols
        left = 0                     #left         #right
        right = M - 1           #       -- -- -- -- --
        top = 0                 #    top|            |
        bottom = N - 1          #       |            |
                                #       |            |
        spiral_order = []       # bottom|            |
                                #       `` `` `` `` ``
        while top <= bottom and left <= right:
            # 1. Left to right across the current top row
            for col in range(left, right + 1):
                spiral_order.append(matrix[top][col])
            top += 1

            # 2. Top to bottom down the current right column
            if top <= bottom:
                for row in range(top, bottom + 1):
                    spiral_order.append(matrix[row][right])
                right -= 1

            # 3. Right to left across the current bottom row
            if top <= bottom and left <= right:
                for col in range(right, left - 1, -1):
                    spiral_order.append(matrix[bottom][col])
                bottom -= 1

            # 4. Bottom to top up the current left column
            if top <= bottom and left <= right:
                for row in range(bottom, top - 1, -1):
                    spiral_order.append(matrix[row][left])
                left += 1
        return spiral_order

# -----------------------------------------------------------------------------------------------------------------