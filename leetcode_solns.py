# 1 - Two SUM - You are given an array of integers nums and an integer target, 
              # return indices of the two numbers such that they add up to target.

class Solution:                            # Time Complexity: O(N), Space Complexity: O(N)
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        N = len(nums)
        hash_map = {}                      # will store {value: index}
        for i in range(N):
            complement = target - nums[i]  # For each number, check if its "complement" (the number needed to  
            if complement in hash_map:     # reach the target) has already been seen. If yes, you found your pair. If no, 
                return [hash_map[nums[i]],i]
            hash_map[complement] = i       # remember this number's value and index for future checks.
        return -1

# -------------------------------------------------
# Palindrome

class Solution(object):
    def isPalindrome(self, x):
        num = x
        num_str = str(num)
        rev = num_str[::-1]

        return num_str == rev

# -------------------------------------------------
# Roman to Integer

s = "LXXIX"
roman_map = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}   # HashMap(dictionary)
total = 0
# print(len(s))

for i in range(len(s)):
        # Check if the current value is less than the next value
        if i + 1 < len(s) and roman_map[s[i]] < roman_map[s[i+1]]:      # i + 1 < len(s) <- short-circuit evaluation.
            total -= roman_map[s[i]]  # Subtractive rule
        else:
            total += roman_map[s[i]]  # Additive rule

SUM  = 50 + 10 + 10 - 1 + 10
# print(SUM)

# -------------------------------------------------
# Longest Common Prefix - both code wil work

import os
strings = ["global", "glossary", "glove"]

common = os.path.commonprefix(strings)
# print(f"Strings match up to position {len(common)}. Common part: '{common}'")

#~~~~~~~~

class Solution(object):
    def longestCommonPrefix(self, strs):
        if not strs:
            return ""
            
        # 1. Use a safer name like 'base_str' instead of 'str'
        base_str = strs[0]
        
        # 2. Loop through each character index of the first string
        for i in range(len(base_str)):
            char_to_check = base_str[i]
            
            # 3. Check this position against all other strings
            for other_str in strs[1:]:
                # If the other string is out of bounds, OR the character mismatches
                if i >= len(other_str) or other_str[i] != char_to_check:
                    # Return the valid prefix we built up until index 'i'
                    return base_str[:i]
                
# ---------------------------------------------------------------------------------------------------------------                    
# 3. Longest Substring Without Repeating Characters - Given a string s, find the length of the longest substring 
                                                    # without duplicate characters.                
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        N = len(s)                                 # s = "abcabcbb" | Output: 3 / The answer is "abc"
        i = 0
        longest = 0                                # a clean Time Complexity: O(n), where n is the length of s.
        original_index_storage = {}                # Space Complexity: O(k), where k is the number of distinct characters in s
        for j in range(N):
            if s[j] not in original_index_storage:
                original_index_storage[s[j]] = j
                longest = max(longest, j - i + 1)
            else:
                i = max(i, original_index_storage[s[j]] + 1)    # i should only move forward
                original_index_storage[s[j]] = j
                longest = max(longest, j - i + 1)
        return longest

# ----------------------------------------------------------------------------------------------------------   
# Reverse Integer

class Solution(object):
    def reverse(self, x):
        while(x % 10 == 0):
            x = x // 10  # Chop off the last zero
        
        if x >= 0:              # Convert to string, reverse it, convert back to int
            return int(str(x)[::-1])
        else:
            return -int(str(abs(x))[::-1])      # For negative numbers, slice the absolute value and add the minus back

# -------------------------------------------------    
# 206. Reverse Linked List      

class Solution(object):
    def reverseList(self, head):
        cur = head
        prev = None

        while cur:
            temp = cur.next
            cur.next = prev
            prev = cur
            cur = temp

        return prev

# ------------------------------------------------- 
# Leetcode - 242. Valid Anagram   

class Solution(object):         # Time col- O(n^2)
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
    
class Solution(object):             # Time col- O(n)
    def isAnagram(self, s, t):
        if len(s) != len(t):
            return False
            
        counts = [0] * 26
        
        # Single loop to populate the frequency array
        for i in range(len(s)):
            counts[ord(s[i]) - ord('a')] += 1
            counts[ord(t[i]) - ord('a')] -= 1
            
        return not any(counts)          # Check if any count is not zero using Python's built-in any()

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
# 3658. GCD of Odd and Even Sums

class Solution(object):
    def gcdOfOddEvenSums(self, n):
        SumOdd = 0
        SumEven = 0
    
        current_odd = 1             # Track the actual numbers to add
        current_even = 2
        
        for i in range(n):          # Loop exactly n times to grab the first n numbers
            SumOdd += current_odd
            current_odd += 2  # Move to next odd: 1 -> 3 -> 5 -> 7
            
            SumEven += current_even
            current_even += 2 # Move to next even: 2 -> 4 -> 6 -> 8
            
        b = SumEven
        a = SumOdd
        while b:
            a, b = b, a % b
        return a

# ------------------------------------------------- 
#  896. Monotonic Array - O(n) soln

class Solution(object):
    def isMonotonic(self, nums):
        for i in range(len(nums)):
            lastele = i

            if nums[0] < nums[lastele]:
                for i in range(len(nums) - 1):
                    if nums[i] <= nums[i+1]:
                        continue
                    else:
                        return False
                return True
            else:
                for i in range(len(nums) - 1):
                    if nums[i] >= nums[i+1]:
                        continue
                    else:
                        return False
            return True

# ------------------------------------------------- 
# 3754. Concatenate Non-Zero Digits and Multiply by Sum I 

n = 1000
i = 0
sum = 0
x = 0
while ( n > 0) :
    rem = n % 10
    if(rem != 0):
        sum = sum + rem
        x = x + pow(10, i) * rem        #concatenating
        i = i + 1 
    n = n // 10

mul = sum * x
print(mul)

# ------------------------------------------------- 
# 66. Plus One <- Input: digits = [9] Output: [1,0] | Input: digits = [4,3,2,1] Output: [4,3,2,2]

class Solution(object):
    def plusOne(self, digits):
        n = len(digits)
        
        for i in range(n - 1, -1, -1):          # Move backwards from the last digit to the first
            if digits[i] < 9:
                digits[i] += 1
                return digits
            digits[i] = 0               # If it is a 9, change it to 0 and continue the loop
            
        return [1] + digits       # If the loop finishes, all digits were 9s (e.g., [9, 9] ->) We must add a 1 at the front

# ------------------------------------------------- 
# 238. Product of Array Except Self

class Solution(object):
    def productExceptSelf(self, nums):
        n = len(nums)
        l_mult = 1
        r_mult = 1
        L_array = [0] * n
        R_array = [0] * n

        for i in range(n):
            j = -i -1
            L_array[i] = l_mult
            R_array[j] = r_mult
            l_mult = l_mult * nums[i]
            r_mult = r_mult * nums[j]

        result = []
        for i in range(len(L_array)):
            result.append(L_array[i]*R_array[i])
        return result

# ------------------------------------------------- 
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

                        # Another Soln.
    def maxProfit_Optimal(self, prices):
        max_profit = 0
        min_price = float('inf')
        
        for price in prices:
            if price < min_price:
                min_price = price
            
            profit = price - min_price

            if profit > max_profit:
                max_profit = profit
        return max_profit

#------------------------------------------------- 
# 2. Add Two Numbers
class ListNode(object):
    def __init__(self, val=0, next=None):
            self.val = val
            self.next = next
class Solution(object):
    def addTwoNumbers(self, l1, l2):
        dummy = ListNode()
        cur = dummy

        carry = 0
        while(l1 or l2 or carry):
            v1 = l1.val if l1 else 0
            v2 = l2.val if l2 else 0

            val = v1 + v2 + carry
            carry = val // 10
            val = val % 10
            cur.next = ListNode(val)

            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None
            cur = cur.next

        return dummy.next

# ---------------------------------------------------------------------------------------------------
# leetcode - 78. Subsets

class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = []

        subset = []
        def dfs(i):
            if i >= len(nums):
                result.append(subset.copy())
                return
            
            subset.append(nums[i])
            dfs(i+1)

            subset.pop()
            dfs(i+1)

        dfs(0)
        return result

              # Time - n * 2^n      Space - 2^n * n     |    POWER SET using Bit Manipulation
class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:        
        arr = [1, 2, 3, 4]          # [[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3], [4], [1, 4], [2, 4], [1, 2, 4], [3, 4], [1, 3, 4], [2, 3, 4], [1, 2, 3, 4]]
        subsets = 1 << len(arr)     # like - for 3 elements, no. of subsets will be 2^3 = 8
        print(subsets)              # 16
        new = []

        for num in range(subsets):
            curr_subset = []            # temp subset
            for i in range(len(arr)):
                if num & ( 1 << i ):    #  checking if the ith bit is set or not
                    curr_subset.append(arr[i])
            new.append(curr_subset)
        print(new)

# -------------------------------------------------------------------------------------------------- 
# 3536. Maximum Product of Two Digits 

class Solution:
    def maxProduct(self, n: int) -> int:
        nums = [int(d) for d in str(n)]
        second_max = sorted(nums)[-2]
        max = sorted(nums)[-1]
        multi = max * second_max
        return multi

# second_max = sorted(set(n))[-2]       <- for sorted o/p
# max = sorted(set(n))[-1]

# ------------------------------------------------- 
# 628. Maximum Product of Three Numbers

nums = [-1,-2, 3, -3 ,-4, 5, 7, 9, 10]
    
max1 = max2 = max3 = float('-inf')
min1 = min2 = float('inf')

for num in nums:
    if num > max1:
        max3 = max2
        max2 = max1
        max1 = num
    elif num > max2:
        max3 = max2
        max2 = num
    elif num > max3:
        max3 = num

    if num < min1:
        min2 = min1
        min1 = num
    elif num < min2:
        min2 = num
print(max(max1 * max2 * max3,max1 * min1 * min2))

# ------------------------------------------------- 
# 100. Same Tree

from collections import deque
class TreeNode:             # Definition for a binary tree node.
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def isSameTree(self, p: TreeNode, q: TreeNode) -> bool:
        # Both nodes are None -> structurally identical at this branch
        if not p and not q:
            return True
            
        # One is None and the other isn't, or their values don't match
        if not p or not q or p.val != q.val:
            return False
            
        # Recursively check left and right subtrees
        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)

# ------------------------------------------------- 
# 42. Trapping Rain Water  
 
class Solution:
    def trap(self, height: List[int]) -> int:
        water = 0
        left = 0
        right = len(height) - 1
        max_left = height[left]
        max_right = height[right]

        while(left < right):
            max_left = max(max_left, height[left])
            max_right = max(max_right, height[right])

            if(max_left < max_right):
                water += max_left - height[left]
                left +=1
            else:
                water += max_right - height[right]
                right -=1
         
        return water

# ------------------------------------------------- 
# 102. Binary Tree Level Order Traversal

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def levelOrder(self, root: TreeNode) -> List[List[int]]:
        if root is None:
            return []
        
        q = deque()
        q.append(root)
        ans = []

        while q:
            level = []
            n = len(q)   # cause q stores all the upcoing level elemnents

            for i in range(n):
                node = q.popleft()
                level.append(node.val)
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            ans.append(level)

        return ans

# ------------------------------------------------- 
# 202. Happy Number

class Solution:
    def isHappy(self, n: int) -> bool:
        visited = set()

        while n not in visited:
            visited.add(n)
            n = self.sumOfSquares(n)

            if n == 1:
                return True
            
        return False

    def sumOfSquares(self, n : int) -> int:
            output = 0

            while n:
                digit = n % 10
                digit = digit ** 2
                output += digit
                n = n // 10
            return output

# ------------------------------------------------- 
# 507. Perfect Number

class Solution:
    def checkPerfectNumber(self, num: int) -> bool:
        if (num == 1):
            return False

        sum = 1
        square_root = int(num ** 0.5)

        for i in range(2, square_root + 1):
            if num % i == 0:
                sum += i + (num // i)

        return (sum == num)

# ------------------------------------------------- 
# Prime Number - Checking if a number is Prime or Not
                    # Math Trick -> Tcol - O(sqrt(N)), Scol - O(1)
import math
def is_prime(N):
    count = 0
    for i in range(abs(math.sqrt(N + 1))):
        if N % i == 0:
            count += 1
            if N // i != i:
                count += 1
        if count > 2:
            return False
    if count == 2:
        return True
    else:
        return False
    
# ------------------------------------------------- 
# prime using recursion

def is_prime(n,i):      # is_prime(n, m-1)
    if i == 1:
        return True
    if n % i == 0:      # means compleatly divisible
        return False
    return is_prime(n, i-1) 

if __name__ == "__main__":
    n = int(input("enter a number to check prime : "))
    prime = is_prime(n,n-1)     # e.g. n = 11, i = 10 and i will check until it becomes 1
    if prime is True:
        print("prime")
    else:
        print("not prime")

# ------------------------------------------------- 
# fibonacci

def fibonacci(num):
    if num == 0:
        return False

    output = [0, 1]
    i = 0
    j = 1

    for i in range(num):
        first = output[i]
        second = output[j]
        output.append(first + second)
        j += 1

    return output
    
arr = fibonacci(20)
print(arr)

# ------------------------------------------------- 
#leaders in an array

nums = [7, 10, 4, 10, 6, 5, 2]
ans = []
max = 0

for n in range(len(nums) - 1, -1, -1):
    if nums[n] > max:
        if nums[n] not in ans:
            ans.append(nums[n])
            max = nums[n]

ans.reverse()
print(ans)

# ------------------------------------------------- 
# 34. Find First and Last Position of Element in Sorted Array - must be O(log n) runtime complexity.- Use Binary Search

class Solution:
    def findStartingIndex (self, nums: List[int], target: int) -> int:
        index = -1
        start = 0
        end = len(nums) - 1

        while(start <= end):
            midpoint = start + (end - start) // 2

            if nums[midpoint] >= target:
                end = midpoint - 1
            else:
                start = midpoint + 1

            if nums[midpoint] == target:
                index = midpoint
        return index

    def findEndingIndex (self, nums: List[int], target: int) -> int:
        index = -1
        start = 0
        end = len(nums) - 1
        
        while(start <= end):
            midpoint = start + (end - start) // 2
            if nums[midpoint] <= target:
                start = midpoint + 1
            else:
                end = midpoint - 1

            if nums[midpoint] == target:
                index = midpoint
        return index
    
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        result = [-1, -1] 
        result[0] = self.findStartingIndex(nums, target)
        result[1] = self.findEndingIndex(nums, target)

        return result

# ------------------------------------------------- 
# 21. Merge Two Sorted Lists

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
        
class Solution:
    def mergeTwoLists(self, list1: ListNode, list2: ListNode) -> ListNode:
        dummy = ListNode()
        tail = dummy

        while list1 and list2:
            if list1.val < list2.val:
                tail.next = list1
                list1 = list1.next
            else:
                tail.next = list2
                list2 = list2.next
            tail = tail.next

        if list1:
            tail.next = list1
        elif list2:
            tail.next = list2
        return dummy.next

# ---------------------------------------------------------------------------------------------------------------------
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
# 20. Valid Parentheses

class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        mapForMatching = {")" : "(", "]" : "[", "}" : "{"}

        for char in s:
            if char in mapForMatching:
                if stack and stack[-1] == mapForMatching[char]:
                    stack.pop()
                else: 
                    return False
            else:
                stack.append(char)
        return True if not stack else False

# ------------------------------------------------- 
# 3675. Minimum Operations to Transform String

class Solution:
    def minOperations(self, s: str) -> int:
        res = 0
        string = list(s)
        for n in string:
            ch = n
            if ch == "a":
                continue
            dis = (ord('z') - ord(ch)) + 1
            res = max(res, dis)
        return res

# ------------------------------------------------- 
# 287. Find the Duplicate Number - no extra space, contant time soln. - using floyds cyclic algo

class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        slow  = 0
        fast = 0
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break

        slow2 = 0
        while True:
            slow = nums[slow]
            slow2 = nums[slow2]
            if slow == slow2:
                return slow

# ------------------------------------------------- 
# 41. First Missing Positive - using cycic sort

from typing import List
nums = [4, 2, 9, 0, 1, 3, 8]

def smallest_missing_positive(nums: List[int]):
    n = len(nums)
    i = 0
    while i < n:
        correct = nums[i] - 1

        if ( 1 <= nums[i] <= n and nums[i] != nums[correct]):
            nums[i], nums[correct] = nums[correct], nums[i]
        else:
            i += 1

    for i in range(n):
        if nums[i] != i + 1:
            return i+1
    return n + 1

missing = smallest_missing_positive(nums)
print(missing)

# ------------------------------------------------- 
# Two-wheeler/four-wheeler production planning - given total vehicle count and total wheel count / how many of each type were made

def two_four_wheelers(V: int, W: int):
    if W % 2 != 0 or W < 2 * V or W > 4 * V:
        print("INVALID INPUT")
        return

    four_wheelers = (W - 2 * V) // 2
    two_wheelers = V - four_wheelers

    print("two wheelers = ", two_wheelers)
    print("four wheelers = ", four_wheelers)
two_four_wheelers(10, 28)

# ------------------------------------------------- 
# Grid path counting - count distinct paths from one corner of a grid to another under movement constraints. 
def grid_paths(n, m):
    if n == 1 or m ==1:
        return 1
    else:
        return grid_paths(n - 1, m) + grid_paths(n, m - 1)
print(grid_paths(3, 3))

# ------------------------------------------------- 
# Write a function that counts the number of ways you  can partition n objects using parts upto n(assuming m > 0)

def count_partitions(n, m):
    if n == 0:
        return 1
    elif m == 0 or n < 1:
        return 0
    else:
        return count_partitions(n - m, m) + count_partitions(n, m - 1)
print(count_partitions(6, 4))

# ------------------------------------------------- 
# 2390. Removing Stars From a String

class Solution:
    def removeStars(self, s: str) -> str:
        stack = []
        for c in s:
            if c == "*":
                stack and stack.pop()
            else:
                stack.append(c)
        return "".join(stack)

# ------------------------------------------------- 
# printing prime till N - using the sieve of Eratosthenes - O(N log log N) which is < normal methods O(N x sqrt(N))

def sieve_of_eratosthenes(n):
    prime = [True for _ in range(n + 1)]
    prime[0] = prime[1] = False  
    
    p = 2
    while (p * p <= n):
        if prime[p] == True:
            for i in range(p * p, n + 1, p):
                prime[i] = False
        p += 1
    return [i for i in range(2, n + 1) if prime[i]]

print(sieve_of_eratosthenes(30))   # Output: [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]

# ------------------------------------------------- 
# 3731. Find Missing Elements

nums = [7,8,6,10,3,9]
smallest = min(nums)
largest = max(nums)
ans = []
hashh = set()

for i in range(smallest, largest + 1):
    hashh.add(i)

for n in hashh:
    if n not in nums:
        ans.append(n)
print(ans)

# ------------------------------------------------- 
# leetcode - 1636 - Sort array by increasing frquency

from collections import Counter
nums = [-1,1,-6,4, 4, 5,-6,1,4,1]
    
count = Counter(nums)

def custom_sort(n):
    return (count[n], -n)

nums.sort(key = custom_sort)
print(nums)

# ------------------------------------------------- 
# 198. House Robber

class Solution:
    def rob(self, nums: List[int]) -> int:
        rob1, rob2 = 0, 0
        
        for n in nums:
            # temp is the max money up to the current house
            temp = max(n + rob1, rob2)
            rob1 = rob2
            rob2 = temp
            
        return rob2

# ------------------------------------------------- 
# leetcode - 3345. Smallest Divisible Digit Product I

n = 15
t = 3

def check(n, t):
    while True:
        product = 1
        num = n
        while(num):
            temp = num % 10
            product *= temp
            num = num // 10

        if product % t == 0:
            return n
        else:
            n +=1

print(check(n, t))

# ------------------------------------------------- 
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
# 191. Number of 1 Bits - Input: n = 128 / Output: 1 - The input binary string 10000000 has a total of one set bit.

class Solution:
    def hammingWeight(self, n: int) -> int:
        ans = 0
        while n != 0:
            ans += 1
            n = n & (n-1)
        return ans

# ------------------------------------------------- 
# 338. Counting Bits - Input: n = 5Output: [0,1,1,2,1,2],Explanation: 0 --> 0 1 --> 1 2 --> 10 3 --> 11 4 --> 100 5 --> 101

from typing import List

def find(n:str)-> List[int]:
    num = int(n)
    ans = []
    for n in range(num + 1):
        temp = 0
        while(n != 0):
            temp += 1
            n = n & (n-1)
        ans.append(temp)
    return ans

print(find("20"))

# ------------------------------------------------- 
# 268. Missing Number - Input: nums = [9,6,4,2,3,5,7,0,1] Output: 8

class Solution:             # Brute Force Approach - Pythonic / Tcol - O(N*N), Space - O(1)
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
    def missingNumber_Hash_Array_Optimal(self, nums: list[int]) -> int:     # And Marks Which element is not in the Orignl
        N = len(nums)
        hash_array = [0] * (N + 1)                 # Tcol - O(2N)  /  Scol - O(N)
        for i in range(N):
            hash_array[nums[i]] = 1

        for i in range(len(hash_array)):
            if hash_array[i] == 0:
                return i
            
                        # Optimal Solution 1 : Mathematical Soln. - Missing Num = (Sum of the first N Natural Numbers -
    def missingNumber(self, nums: list[int]) -> int:   #                        Sum of the elements in the current Array)
        N = len(nums)                                   
        Sum_of_the_first_N_Natural_Numbers = (N * (N + 1)) // 2     # Tcol - O(N)  /  Scol - O(1)
        Sum_of_current_Array = sum(nums)
        return Sum_of_the_first_N_Natural_Numbers - Sum_of_current_Array

                        # Optimal Solution 2 : XoR-ing Approach - (XOR of all the Numbers from 0 to N) ^ 
    def missingNumber(self, nums: list[int]) -> int:                    # (XOR of all the numbers of nums array)
        N = len(nums)                                                   # = Mising Number 
        XOR1 = 0                                    # Tcol - O(2*N)
        for i in range(N + 1):          # Xoring Same Numbers Gives 0 -> 2 ^ 2 =0
            XOR1 = XOR1 ^ i             # Xoring 0 and Any other number Gives that Number
                                        # In that Logic ~  1 , 2 , 3 , 4 , 5
        XOR2 = 0                        #                  ^   ^   ^   ^   ^
        for j in range(N):              #               ~  1 , 2 ,   , 4 , 5
            XOR2 = XOR2 ^ nums[j]       #                  0 ^ 0 ^ 3 ^ 0 ^ 0  -->  3 (The Missing Number)
        return XOR1 ^ XOR2

# -------------------------------------------------------------------------------------------------------------------------------------
# 190. Reverse Bits - I/p: n = 43261596 O/p: 964176192 (00000010100101000001111010011100 -> 00111001011110000010100101000000)

class Solution:
    def reverseBits(self, n: int) -> int:
        res = 0
        for i in range(32):
            bit = (n >> i) & 1
            res = res | (bit << (31 - i))
        return res

# ------------------------------------------------- 
# 70. Climbing Stairs - i/p - 5 / o/p - 8

class Solution:
    def climbStairs(self, n: int) -> int:
        if n == 0:
            return 0
        elif n ==1:
            return 1
        dp = [0] * n
        dp[0] = 1
        dp[1] = 2

        for i in range(2, n):
            dp[i] = dp[i-1] + dp[i-2]

        return (dp[n - 1])

# ------------------------------------------------- 
# 322. Coin Change - Input: coins = [1,2,5], amount = 11 Output: 3 Explanation: 11 = 5 + 5 + 1

class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = [amount + 1] * (amount + 1)
        dp[0] = 0

        for a in range(1, amount + 1):
            for c in coins:
                if a - c >= 0:
                    dp[a] = min(dp[a], 1 + dp[a - c])
        return dp[amount] if dp[amount] != amount + 1 else -1

# ------------------------------------------------- 
# 300. Longest Increasing Subsequence - Input: nums = [0,1,0,3,2,3] Output: 4

class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        if not nums:
            return []

        last = len(nums) - 1
        ans = [nums[last]]
        
        while last > 0:
            current_val = nums[last - 1]
            if current_val < ans[-1]:
                ans.append(current_val)
            else:
                for i in range(len(ans)):
                    if current_val >= ans[i]:
                        ans[i] = current_val
                        break
            last -= 1
        return len(ans)

# ------------------------------------------------- 
# leetcode 647. Palindromic Substrings - Input: s = "aaa" Output: 6 | "a", "a", "a", "aa", "aa", "aaa".

class Solution:
    def countSubstrings(self, s: str) -> int:
        res = 0
        for i in range(len(s)):
            l = r = i
            while l >= 0 and r < len(s) and s[l] == s[r]:
                res += 1
                l -= 1
                r += 1
            l = i
            r = i + 1
            while l >= 0 and r < len(s) and s[l] == s[r]:
                res += 1
                l -= 1
                r += 1
        return res

# ------------------------------------------------- 
# 349. Intersection of Two Arrays

class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        if not nums1 or not nums2:
            return []
        nums1.sort()
        nums2.sort()
        point1 = point2 = 0
        ans = set()

        while point1 < len(nums1) and point2 < len(nums2):
            if nums1[point1] == nums2[point2]:
                ans.add(nums1[point1])
                point1 += 1
                point2 += 1
            elif nums1[point1] < nums2[point2]:
                point1 += 1
            else:
                point2 += 1
        return list(ans)

# ------------------------------------------------- 
# 2095. Delete the Middle Node of a Linked List

# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteMiddle(self, head: ListNode) -> ListNode:
        count = 0
        curr = head
        prev = None
            
        while curr is not None:
            count += 1
            curr = curr.next
        
        if count <= 1:
            return None

        curr = head
        middle = count // 2
        curr_index = 0

        while curr is not None:
            if curr_index == middle:
                prev.next = curr.next
                return head
            else:
                curr_index +=1
                prev = curr
                curr = curr.next  

# ------------------------------------------------- 
# 3090. Maximum Length Substring With Two Occurrences - Input: s = "bcbbbcba" Output: 4 / Sliding Window

from collections import defaultdict
s = "bcbbbcba"
class Solution:
    def maximumLengthSubstring(self, s: str) -> int:
        freq = defaultdict(int)
        p1 = 0
        max_len = 0
        for p2 in range(len(s)):            # p2 expands the window forward linearly
            freq[s[p2]] += 1
            while freq[s[p2]] > 2:          # 🟩 If a character occurs more than twice, shrink from the left
                freq[s[p1]] -= 1
                p1 += 1  # Move left pointer forward
                
            current_window_len = p2 - p1 + 1        # Calculate the current valid window length
            if current_window_len > max_len:
                max_len = current_window_len
        return max_len,freq

sol = Solution()
ans = sol.maximumLengthSubstring(s)
print("Maximum unique character count in valid window:", ans)

# ------------------------------------------------- 
# 409. Longest Palindrome  -- Input: s = "abccccdd" Output: 7

from collections import Counter
class Solution:
    def longestPalindrome(self, s: str) -> int:
        char_counts = Counter(s)
        ans = 0
        has_odd = False
        
        # Step 2: Sum up lengths
        for count in char_counts.values():
            if count % 2 == 0:
                ans += count
            else:
                ans += count - 1  
                has_odd = True    
        
        return ans + 1 if has_odd else ans
solver = Solution()
print(solver.longestPalindrome(s = "abccccdd"))

# ------------------------------------------------- 
# 904. Fruit Into Baskets - Input: fruits = [1,2,3,2,2] Output: 4

from collections import defaultdict
trees = [1,2,3,2,2]
basket = defaultdict(int)
max_fruits = 0
left = 0

for right in range(len(trees)):
    curr = trees[right]
    basket[curr] += 1
    
    while len(basket) > 2:
        left_fruit = trees[left]
        basket[left_fruit] -= 1  
        
        if basket[left_fruit] == 0:
            del basket[left_fruit]
        left += 1  
    current_window_size = right - left + 1
    max_fruits = max(max_fruits, current_window_size)
print(max_fruits)  

# ------------------------------------------------- 
# 209. Minimum Size Subarray Sum - Input: target = 7, nums = [2,3,1,2,4,3] Output: 2

target = 7
nums = [2,3,1,2,4,3]
low = 0
min_len_window = float('inf')
temp_sum = 0

for high in range(len(nums)):
    temp_sum += nums[high]
    while(temp_sum >= target):
        current_window = high - low + 1
        min_len_window = min(min_len_window, current_window)

        temp_sum -= nums[low]
        low += 1

print(min_len_window)

# ------------------------------------------------- 
# 3702. Longest Subsequence With Non-Zero Bitwise XOR - Input: nums = [1,2,3] Output: 2

nums = [1,2,3]
total_xor = 0
has_nonZero = False
k = len(nums)

for n in range(k):
    total_xor ^= nums[n]
    if nums[n] != 0:
        has_nonZero = True

if total_xor != 0:
    print(k)
elif has_nonZero:
    print(k - 1)
else:
    print(0)

# ------------------------------------------------- 
# 560. Subarray Sum Equals K / prefix sum implementation

class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        res = 0 
        curSum = 0
        prefixSum = { 0 : 1 }
        for n in nums:
            curSum += n
            diff = curSum - k

            res += prefixSum.get(diff, 0)
            prefixSum[curSum] = 1 + prefixSum.get(curSum, 0)
        return res

# ------------------------------------------------- 
# 303. Range Sum Query - Immutable / prefix sum implementation

class NumArray:
    def __init__(self, nums: List[int]):
        self.pref_sum = list(nums)
        for i in range(1, len(nums)):
            self.pref_sum[i] += self.pref_sum[i - 1]

    def sumRange(self, left: int, right: int) -> int:
        rightPointer = self.pref_sum[right]
        leftPointer = self.pref_sum[left - 1] if left > 0 else 0
        return rightPointer - leftPointer

# ------------------------------------------------- 
# 2409. Count Days Spent Together - given 4 strings arriveAlice, leaveAlice, arriveBob, and leaveBob. - in the format "MM-DD"
# Return the total number of days that Alice and Bob are in Rome together.
# all dates occur in the same calendar year, number of days per month: [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
                                        # Prefix_Sum - Tcol -> O(1), Scol -> O(1)
def calc_dayOfTheYear(date, prefixSum):
    month = int(date[:2])
    day = int(date[3:])
    return prefixSum[month - 1] + day

if __name__ == "__main__":
    arriveAlice = "07-15"
    leaveAlice = "09-18"
    arriveBob = "08-16"
    leaveBob = "08-19"

    datesOfMonths = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    prefixSum = [0]
    for date in datesOfMonths:
        prefixSum.append(prefixSum[-1] + date)
    # print(prefixSum)

    alice_arrival_date = calc_dayOfTheYear(arriveAlice, prefixSum)
    alice_leave_date = calc_dayOfTheYear(leaveAlice, prefixSum)
    bob_arrival_date = calc_dayOfTheYear(arriveBob, prefixSum)
    bob_leave_date = calc_dayOfTheYear(leaveBob, prefixSum)

    print(max(0, min(alice_leave_date, bob_leave_date) - max(alice_arrival_date, bob_arrival_date) + 1))

# ---------------------------------------------------------------------------------------------------
# 35. Search Insert Position - Binary Search

nums = [1,3,5,6]
target = 5
l = 0
r = len(nums) - 1
while(l <= r):
    middle = (l + r) // 2
    if nums[middle] == target:
        print(middle)
        break
    elif target < nums[middle]:
        r = middle - 1
    else:
        l = middle + 1

# ------------------------------------------------- 
# 33. Search in Rotated Sorted Array - Binary Search

nums = [4,5,6,7,0,1,2]
target = 0
l = 0
r = len(nums) - 1
while(l <= r):
    middle = (l + r) // 2
    if nums[middle] == target:
        print(middle)
    if nums[l] <= nums[middle]:
        if nums[l] <= target < nums[middle]:
            r = middle - 1
        else:
            l = middle + 1
    else:
        if nums[middle] < target <= nums[r]:
            l = middle + 1
        else:
            r = middle - 1
print(-1)

# ------------------------------------------------- 
# 34. Find First and Last Position of Element in Sorted Array  -- Input: nums = [5,7,7,8,8,10], target = 8 Output: [3,4]

nums = [5,7,7,7,8,8,8,8,8,8,8,8,8,10]
target = 8

l = 0
r = len(nums) - 1
first_occ = 0
last_occ = 0
num = -1

while(l <= r):
    middle = (l + r) // 2
    if nums[middle] == target:
        first_occ = middle
        num = nums[middle]
        r = middle - 1
    elif target < nums[middle]:
        r = middle - 1
    else:
        l = middle + 1

while(l <= r):
    middle = (l + r) // 2
    if nums[middle] == target:
        last_occ = middle
        num = nums[middle]
        l = middle + 1
    elif target < nums[middle]:
        r = middle - 1
    else:
        l = middle + 1

print(first_occ, num)
print(last_occ, num)

# ------------------------------------------------- 
# 852. Peak Index in a Mountain Array  -  Input: arr = [0,2,1,0] Output: 1

class Solution:
    def peakIndexInMountainArray(self, arr: List[int]) -> int:
        l = 0
        r = len(arr) - 1

        while(l <= r):
            middle = (l + r) // 2
            if middle > 0 and arr[middle] < arr[middle - 1]:
                r = middle - 1
            elif middle < len(arr) - 1 and arr[middle] < arr[middle + 1]:
                l = middle + 1
            else:
                return middle

# ------------------------------------------------- 
# 1011. Capacity To Ship Packages Within D Days - weights = [1,2,3,4,5,6,7,8,9,10]  days = 5 / o/p = 18

class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        def feasible(capacity)-> bool :
            curr_day = 1
            total = 0
            for w in weights:
                total += w
                if total > capacity:
                    total = w
                    curr_day += 1
                    if curr_day > days:
                        return False
            return True

        l, r = max(weights), sum(weights) #atleast the ship should be able to carry the highest weight possible
        while(l <= r):            #atmost in the worst case -  the ship should be able to carry all the pacakages in 1 day
            mid = (l + r) // 2
            if feasible(mid):
                r = mid - 1
            else:
                l = mid + 1
        return l

#---------------------------------------------------------------------------------------------------
# 61. Rotate List 

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def rotateRight(self, head: ListNode, k: int) -> ListNode:
        if not head or not head.next or k == 0:
            return head

        tail = head
        length = 1
        while tail.next:
            tail = tail.next
            length += 1

        k = k % length  # Handle k values larger than length - here its 2 again
        if k == 0:
            return head

        new_tail = head
        for i in range(length - k - 1):
            new_tail = new_tail.next

        new_head = new_tail.next
        new_tail.next = None
        tail.next = head
        return new_head

# 2. Convert the list [1, 2, 3, 4, 5] into real ListNode objects
node5 = ListNode(5)
node4 = ListNode(4, node5)
node3 = ListNode(3, node4)
node2 = ListNode(2, node3)
head = ListNode(1, node2)  # This is the front of your list

# 3. Instantiate the Solution class
sol = Solution()

# 4. Call the method
rotated_head = sol.rotateRight(head, k=2)

#---------------------------------------------------------------------------------------------------
# 141. Linked List Cycle

class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None

class Solution:
    def findListCycle(self, head: ListNode):
        slowPointer = head
        fastPointer = head

        if slowPointer != None and fastPointer != None and fastPointer.next != None:
            slowPointer = slowPointer.next
            fastPointer = fastPointer.next.next

            if slowPointer == fastPointer:
                return True
        return False

#---------------------------------------------------------------------------------------------------
# 143. Reorder List - Input: head = [1,2,3,4,5] Output: [1,5,2,4,3]

class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None

class Solution:
    def findListCycle(self, head: ListNode):
        if head is None or head.next is None:
            return
        
        slow_p = head
        fast_p = head.next
        while fast_p and fast_p.next:
            slow_p = slow_p.next            # midpoint
            fast_p = fast_p.next.next

        curr = slow_p.next
        slow_p.next = None                  # cut the link off b/w the first half and the second half
        prev = None                 
        while(curr):                        # reversed second half of the list
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt

        temp_head, temp_head_2 = head, prev
        while(temp_head_2):
            tmp1, tmp2 = temp_head.next, temp_head_2.next
            temp_head.next = temp_head_2
            temp_head_2.next = tmp1        # we are building 3 nodes in each iteration
            temp_head = tmp1
            temp_head_2 = tmp2

#---------------------------------------------------------------------------------------------------
# 19. Remove Nth Node From End of List

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def removeNthFromEnd(self, head: ListNode, n: int) -> ListNode:
        dummy = ListNode() 
        dummy.next = head       # starts just before the head node for the purpose of handling edge cases

        fast = dummy
        slow = dummy
        for i in range(n):
            fast = fast.next    # moving the fast pointer to its starting point - very cleaver MODIFIED FLOYYD-WARSHALL

        while(fast.next):
            slow = slow.next
            fast = fast.next
        
        slow.next = slow.next.next  # its removing the undesireable node
        return dummy.next

#---------------------------------------------------------------------------------------------------
# 23. Merge k Sorted Lists

class Solution:
    def mergeKLists(self, lists: List[ListNode]) -> List:
        if not lists or len(lists) == 0:
            return None
        while(len(lists) > 1):
            mergedList = [] #temp var
            for i in range(0, len(lists), 2):
                l1 = lists[i]
                l2 = lists[i+1] if i+1 < len(lists) else None
                mergedList.append(self.mergeTwoLists(l1, l2))
            lists = mergedList
        return lists[0]


    def mergeTwoLists(self, l1, l2):
        dummy = ListNode()
        tail = dummy
        while(l1 and l2):
            if l1.val <= l2.val:
                tail.next = l1
                l1 = l1.next
            else:
                tail.next = l2
                l2 = l2.next
            tail = tail.next
        tail.next = l1 if l1 else l2
        return dummy.next

#---------------------------------------------------------------------------------------------------
# 3622. Check Divisibility by Digit Sum and Product

class Solution:
    def checkDivisibility(self, n: int) -> bool:
        original_n = n
        sum = 0
        multi = 1
        while n:
            temp = n % 10
            n = n // 10
            sum += temp
            multi *= temp
        return original_n % (sum + multi) == 0 

#---------------------------------------------------------------------------------------------------
# leetcode - 20 - Valid Parentheses

inp = "[({()})]"
class Solution:
    def isValid(self, s: str) -> bool:
        hsh_map = {")" : "(", "]" : "[", "}" : "{"}
        stack = []

        for char in s:
            if char == "(" or char == "[" or char == "{":
                stack.append(char)
            else: 
                if stack and hsh_map[char] == stack[-1]:
                    stack.pop()
                else:
                    return False
        if stack:
            return False
        else:
            return True

#---------------------------------------------------------------------------------------------------
# 155. Min Stack

class MinStack:

    def __init__(self):
        self.stack = []
        self.minStack = []

    def push(self, value: int) -> None:
        self.stack.append(value)
        if self.minStack:
            if value <= self.minStack[-1]:
                self.minStack.append(value)
        else:
            self.minStack.append(value)

    def pop(self) -> None:
        if self.stack:
            if self.minStack[-1] == self.stack[-1]:
                self.minStack.pop()
            self.stack.pop()

    def top(self) -> int:
        if self.stack:
            return self.stack[-1]

    def getMin(self) -> int:
        if self.minStack:
            return self.minStack[-1]

# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()

#---------------------------------------------------------------------------------------------------
# 496. Next Greater Element I

class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        nums1Idx = {n : i for i, n in enumerate(nums1)}
        ans = [-1] * len(nums1)

        stack = []
        for i in range(len(nums2)):
            curr = nums2[i]
            while stack and curr > stack[-1]:
                val = stack.pop()
                Idx = nums1Idx[val]
                ans[Idx] = curr
            if curr in nums1Idx:
                stack.append(curr)
        return ans

#---------------------------------------------------------------------------------------------------
# 739. Daily Temperatures

class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        monotonicStack = []
        ans = [0] * len(temperatures)
        for i, temp in enumerate(temperatures):
            while monotonicStack and temp > monotonicStack[-1][0]:
                stackTemp, originalIdx = monotonicStack.pop()
                ans[originalIdx] = (i - originalIdx)
            monotonicStack.append([temp, i])
        return ans

#---------------------------------------------------------------------------------------------------
# 3718. Smallest Missing Multiple of K

from typing import List
class Solution:
    def missingMultiple(self, nums: List[int], k: int) -> int:
        hsh_set = set(nums)
        x = k
        if not nums:
            return None
        while x in hsh_set:
            x += k
        return x

sol = Solution()
print(sol.missingMultiple([42,13,99,13,71,32,64,32,63,44,6,22,8,2,55,88,43,40,71,80,95,32,46,19], 44))

#---------------------------------------------------------------------------------------------------
# 239. Sliding Window Maximum

from typing import List
from collections import deque
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        if not nums:
            return []
        if k > len(nums):
            return max(nums)
            
        monoQ = deque()
        ans = []
        l = r = 0

        while r < len(nums):
            while monoQ and nums[monoQ[-1]] < nums[r]:
                monoQ.pop()
            monoQ.append(r)

            if l > monoQ[0]:
                monoQ.popleft()

            if (r + 1) >= k:
                ans.append(nums[monoQ[0]])
                l += 1
            r += 1
        return ans

sol = Solution()
print(sol.maxSlidingWindow([1,3,-1,-3,5,3,6,7], 3))

#---------------------------------------------------------------------------------------------------
# 796. Rotate String

s = "abcde"
goal = "deabc"
for i in range(len(s)):
    s = s[-1:] + s[:-1]
    if s == goal:
        print("True")

#---------------------------------------------------------------------------------------------------
                                # BITWISE FACTORIAL
def bitwise_multiply(a, b):
    result = 0
    while b > 0:
        if b & 1:        # If the lowest bit of b is 1, add 'a' to the result
            result += a
        a <<= 1        # Shift 'a' left (multiply by 2)
        b >>= 1        # Shift 'b' right (divide by 2)
    return result

def bitwise_factorial(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    factorial = 1
    for i in range(1, n + 1):
        factorial = bitwise_multiply(factorial, i)
    return factorial

num = 5
print(f"The factorial of {num} is {bitwise_factorial(num)}")  # Output: 120

#---------------------------------------------------------------------------------------------------
# 1004. Max Consecutive Ones III - SLIDING WINDOW O(N) O(1)
 
class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        l = 0
        max_window_len = 0
        num_of_zeroes_so_far = 0

        for r in range(len(nums)):
            curr = nums[r] 
            if curr == 0:
                num_of_zeroes_so_far += 1

            while num_of_zeroes_so_far > k:
                if nums[l] == 0:
                    num_of_zeroes_so_far -= 1
                l += 1  # will run until the "num_of_zeroes_so_far" becomes valid which is <= k

            current_max_window = r - l + 1
            max_window_len = max(max_window_len, current_max_window)
        return max_window_len

#---------------------------------------------------------------------------------------------------
# 643. Maximum Average Subarray I

class Solution:
    def findMaxAverage(self, nums: List[int], k: int) -> float:
        l = 0
        max_sum = float('-inf')
        temp_sum = 0
        for r in range(len(nums)):
            temp_sum += nums[r]
            temp_sum_count = r - l + 1

            while(temp_sum_count > k):
                temp_sum -= nums[l]
                l += 1
                temp_sum_count = r - l + 1

            if temp_sum_count == k:
                max_sum = max(max_sum, temp_sum)
        return max_sum / k # maximum sum will always return the maximum average

#---------------------------------------------------------------------------------------------------
# 1456. Maximum Number of Vowels in a Substring of Given Length

class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        vowels = {"a", "e", "i", "o", "u"}
        current_vowel_count = 0
        for i in range(k):
            if s[i] in vowels:
                current_vowel_count += 1
            
        max_vowels_in_substr = current_vowel_count

        for r in range(k, len(s)):
            if s[r] in vowels:
                current_vowel_count += 1
            if s[r - k] in vowels:
                current_vowel_count -= 1
            max_vowels_in_substr = max(max_vowels_in_substr, current_vowel_count)
        return max_vowels_in_substr

#---------------------------------------------------------------------------------------------------

# LeetCode 340 - is titled "Longest Substring with At Most K Distinct Characters".
# Problem Description : Given a string s and an integer k, 
#                       return the length of the longest substring of s that contains at most k distinct (unique) characters.
# Examples
#     Example 1:
#         Input: s = "eceba", 
#         k = 2
#         Output: 3
#         Explanation: The longest substring with at most 2 distinct characters is "ece", 
#         which has a length of 3.

#     Example 2:
#         Input: s = "aa", 
#         k = 1
#         Output: 2
#         Explanation: The longest substring is "aa" with a length of 2.
# Constraints - 
#     1 ≤ s.length ≤ 5 × 10⁴
#     0 ≤ k ≤ 50
#     s consists of English letters.

from collections import defaultdict
s = "ecebaegdeede"  # 5
k = 2
l = 0
store = defaultdict(int)
max_substring = 0

for r in range(len(s)):
    curr = s[r]
    store[curr] += 1
    while(len(store) > k):
        left_char = s[l]
        store[left_char] -= 1
        if store[left_char] == 0:
            del store[left_char]
        l += 1

    current_substr_len = r - l + 1
    max_substring = max(max_substring, current_substr_len)

print(max_substring)

#---------------------------------------------------------------------------------------------------
# 2091. Removing Minimum and Maximum From Array - with the fewest steps possible

class Solution:
    def minimumDeletions(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        # Find indices of min and max elements
        min_idx = nums.index(min(nums))
        max_idx = nums.index(max(nums))

        # Ensure i is the smaller index and j is the larger index
        i, j = min(min_idx, max_idx), max(min_idx, max_idx)

        # Three deletion strategies:
        # 1. Delete both from the front (up to index j)
        option1 = j + 1
        # 2. Delete both from the back (back to index i)
        option2 = n - i
        # 3. Delete smaller index from front, larger index from back
        option3 = (i + 1) + (n - j)

        return min(option1, option2, option3)

#---------------------------------------------------------------------------------------------------
# 2058. Find the Minimum and Maximum Number of Nodes Between Critical Points - I/p: head = [5,3,1,2,5,1,2] O/p: [1,3]
#           0(n)  0(1)        A critical point in a linked list is defined as either a local maxima or a local minima.

# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def nodesBetweenCriticalPoints(self, head: ListNode) -> List[int]:
        result = [-1, -1]
        minDistance = float('inf')
        prev = head
        curr = head.next
        currIndex = 1
        prevCriticalIndex = firstCriticalIndex = 0
        while curr.next :
            if (curr.val > prev.val and curr.val > curr.next.val) or (curr.val < prev.val and curr.val < curr.next.val) : 
                if prevCriticalIndex == 0:  # If this is the first critical point found
                    prevCriticalIndex = currIndex
                    firstCriticalIndex = currIndex
                else:
                    # Calculate the minimum distance between critical points
                    minDistance = min(minDistance, currIndex - prevCriticalIndex)
                    prevCriticalIndex = currIndex
            currIndex += 1
            prev = prev.next
            curr = curr.next

        if minDistance != float('inf'):
            maxDistance = prevCriticalIndex - firstCriticalIndex
            result = [minDistance, maxDistance]
        return result

#---------------------------------------------------------------------------------------------------
# 410. Split Array Largest Sum / nums = [7,2,5,10,8], k = 2 , Output: 18
# There are four ways to split nums into two subarrays.The best way is to split it into [7,2,5] and [10,8], 
# where the largest sum among the two subarrays is only 18.
                    # same to same as leetcode - 1011
class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        def feasible(threshold)-> bool:
            count = 1
            total = 0
            for n in nums:
                total += n
                if total > threshold:
                    total = n
                    count += 1
                    if count > k:
                        return False
            return True

        l, r = max(nums), sum(nums)
        while(l <= r):
            mid = (l + r) // 2
            if feasible(mid):
                r = mid - 1
            else:
                l = mid + 1
        return l

#---------------------------------------------------------------------------------------------------
# 875. Koko Eating Bananas  - Input: piles = [30,11,23,4,20], h = 5 Output: 30

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def feasible(speed)-> bool :
            return sum(((pile - 1) // speed) + 1 for pile in piles) <= h #(e.g pile = 7, speed + 2, ((7 - 1) // 2) + 1 = 3 hours

        l, r = 1, max(piles)    # at minimum speed koko has to eat is 1 bananna/h at max its restricted to only one pile, 
        while(l <= r):          # -highest that can be is the pile with max bananas
            mid = (l + r) // 2
            if feasible(mid):
                r = mid - 1
            else:
                l = mid + 1
        return l

#---------------------------------------------------------------------------------------------------
# 148. Sort List - Input: head = [4,2,1,3] Output: [1,2,3,4] time-col => O(NLOGN) space col => O(LOG N)

class Solution:
    def sortList(self, head: ListNode) -> ListNode:
        if not head or not head.next:
            return head

        slowP = head
        fastP = head.next
        while(fastP and fastP.next):
            slowP = slowP.next
            fastP = fastP.next.next
        mid = slowP.next
        slowP.next = None

        left = self.sortList(head)
        right = self.sortList(mid)
        return self.merge(left, right)

    def merge(self, l1: ListNode, l2: ListNode) -> ListNode:
        dummy = ListNode()
        tail = dummy
        while(l1 and l2):
            if l1.val <= l2.val:
                tail.next = l1
                l1 = l1.next
            else:
                tail.next = l2
                l2 = l2.next
            tail = tail.next

        tail.next = l1 if l1 else l2
        return dummy.next

#---------------------------------------------------------------------------------------------------
# 88. Merge Sorted Array - nums1 = [1,2,3,0,0,0], m = 3, nums2 = [2,5,6], n = 3 / Tcol - O(m + n) Scol - O(1)

class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        i = m - 1
        j = n - 1
        k = m + n - 1
        while j >= 0:
            if i >= 0 and nums1[i] > nums2[j]:
                nums1[k] = nums1[i]
                i -= 1
            else:
                nums1[k] = nums2[j]
                j -= 1
            k -= 1

#---------------------------------------------------------------------------------------------------
# leetcode - 27 / remove element / nums = [3, 2, 2, 4, 9, 7, 2, 2], val = 2, o/p = [3, 4, 9, 7, _, _, _, _] ? k = 4
                                                                                            #k
nums = [0,1,2,2,3,0,4,2]
val = 2

original_length = k = len(nums)
for i in range(len(nums) - 1, -1, -1):
    if nums[i] == val:
        print(f"popped at pos : {i} el ", nums.pop(i))
        k -= 1

del_el_count = original_length - k
# print(nums.extend([0] * del_el_count))

# print(nums, k)

#---------------------------------------------------------------------------------------------------
# 678. Valid Parenthesis String | s containing -> '(', ')' and '*', '*' could be ')' or '(' or an empty string "".
#                                              ex - Input: s = "(*))" Output: true
class Solution:
    def checkValidString(self, s: str) -> bool:
        if not s:
            return False
        openParenthesisStack = []
        starStack = []
        for i in range(len(s)):
            if s[i] == "(":
                openParenthesisStack.append(i)
            elif s[i] == "*":
                starStack.append(i)
            else:
                if openParenthesisStack:
                    openParenthesisStack.pop()
                elif starStack:
                    starStack.pop()
                else:
                    return False

        while openParenthesisStack and starStack:
            if openParenthesisStack[-1] > starStack[-1]:
                return False
            openParenthesisStack.pop()
            starStack.pop()

        return len(openParenthesisStack) == 0

#---------------------------------------------------------------------------------------------------
# PostFix Expression Evaluation
def evaluate_postfix_space(expression: str) -> float:
    stack = []

    # Splitting by whitespace handles multi-digit numbers perfectly
    for token in expression.split():        # we dont have to pass anything in split method, that indicates to spaces  
        if token in ["+", "-", "*", "/"]:
            b = stack.pop()
            a = stack.pop()
            
            if token == "+": stack.append(a + b)
            elif token == "-": stack.append(a - b)
            elif token == "*": stack.append(a * b)
            elif token == "/": stack.append(a / b)
        else:
            # Converts multi-digit string tokens (like "12") to actual floats
            stack.append(float(token))

    return stack[-1]

# --- Test Cases ---
# print(evaluate_postfix_space("12 3 /"))       # Output: 4.0
# print(evaluate_postfix_space("100   25 / 5 +")) # Output: 9.0 (Handles extra spaces perfectly!)

#---------------------------------------------------------------------------------------------------
# 3870. Count Commas in Range - Return the total number of commas used when writing all integers from [1, n]
                    #For 1 Millon -> 999001
# 3871. Count Commas in Range II -> Same Code

class Solution:
    def countCommas(self, n: int) -> int:
        if not n:
            return 0
        if len(str(abs(n))) < 4:
            return 0
        count_of_commas = 0
        factor = 1000
        while(n >= factor):
            count_of_commas += (n - factor + 1)
            factor *= 1000
        return count_of_commas

#---------------------------------------------------------------------------------------------------
# 1006. Clumsy Factorial - For example, clumsy(10) = 10 * 9 / 8 + 7 - 6 * 5 / 4 + 3 - 2 * 1.

import itertools
class Solution:
    def clumsy(self, n: int) -> int:
        if not n:
            return None
        list_of_opr = ['*', '/', '+', '-']
        list_of_opr_cycle = itertools.cycle(list_of_opr)
        stack = [n]
        for i in range(n-1, 0, -1):
            op = next(list_of_opr_cycle)
            if op == "*":
                stack.append(stack.pop() * i)
            elif op == "/":
                stack.append(int(stack.pop() / i))
            elif op == "+":
                stack.append(i)
            elif op == "-":
                stack.append(-i)
        return sum(stack)

#---------------------------------------------------------------------------------------------------
# 151. Reverse Words in a String

s = "hello world from the above    of the world  "
arr1 = s.split()

rev_str = " ".join(arr1[::-1])

print(arr1)
print(rev_str)

#---------------------------------------------------------------------------------------------------
# 46. Permutations

def permutations(current_array):
    # We have selected enough elements
    if len(current_array) == len(array):
        print(current_array)
        return 
    
    # Try every element as the NEXT element
    for curr in array:
        # Don't use an element twice
        if curr not in current_array:
            current_array.append(curr)  # CHOOSE
            permutations(current_array) # GO DEEPER
            current_array.pop()         # UNDO

if __name__ == "__main__":
    array = [1, 2, 3, 4, 5] # For Lists
    permutations([])

def permutation_string(current_string_permutation, output):
    if len(current_string_permutation) == len(string):
        output.append("".join(current_string_permutation))
        return 
    for s in string:
        if s not in current_string_permutation:
            current_string_permutation.append(s)
            permutation_string(current_string_permutation, output)
            current_string_permutation.pop()
    return output

if __name__ == "__main__":
    string = "abcde"        # For Strings
    print(permutation_string([], []))

#---------------------------------------------------------------------------------------------------
# 39. Combination Sum - Input: candidates = [2,3,6,7], target = 7 - Output: [[2,2,3],[7]] Tcol - 2^t x k  Scol - Unpredictable

class Solution:
    def subarray_sum_equals_k(self, index, candidates, target, current_subarray, output, current_sum):
        if current_sum == target:
            output.append(current_subarray.copy())
            return 
        if current_sum > target or index == len(candidates):
            return

        current_subarray.append(candidates[index])
        current_sum += candidates[index]
        self.subarray_sum_equals_k(index, candidates, target, current_subarray, output, current_sum)    # All Possible cominations including same elements
        
        current_sum -= current_subarray.pop()
        self.subarray_sum_equals_k(index + 1, candidates, target, current_subarray, output, current_sum)    # Possile combination excluding the already done elemnts
        return output

    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        if not candidates or not target:
            return []
        return self.subarray_sum_equals_k(0, candidates, target, [], [], 0)

#---------------------------------------------------------------------------------------------------
# 58. Length of Last Word - Input: s = "   fly me   to   the moon  "  Output: 4

class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        trimmed_up = s.strip()
        if not trimmed_up:
            return 0
        length = 0
        for char in range(len(trimmed_up) - 1, -1, -1):
            if trimmed_up[char] == ' ':
                break
            length += 1
        return length

#---------------------------------------------------------------------------------------------------
# 40. Combination Sum II

class Solution:
    def subarray_sum_equals_k(self, index, candidates, target, current_subarray, output):
        if target == 0:
            output.append(current_subarray.copy())
            return

        for i in range(index, len(candidates)):
            if i > index and candidates[i] == candidates[i - 1]:
                continue        # Skip duplicate choices at the same level
            if candidates[i] > target:
                break           # Since array is sorted

            current_subarray.append(candidates[i])
            self.subarray_sum_equals_k(i + 1, candidates, target - candidates[i], current_subarray, output)
            current_subarray.pop()
        return output

    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        if not candidates or not target:
            return []
        candidates.sort()
        return self.subarray_sum_equals_k(0, candidates, target, [], [])

#---------------------------------------------------------------------------------------------------
# LeetCode - 78 Subsets I- Pinting all the subsets of a given Array /List  - Timecol -> O((2^n) x n)

def print_subsequences(index, array:List, current_subseq_arr):
    if index >= len(array):
        # print(current_subseq_arr)
        return
    current_subseq_arr.append(array[index])
    print_subsequences(index + 1, array, current_subseq_arr)    # Take or pick the particular index into the subsequence

    current_subseq_arr.pop() #remove the current element(backtrack)
    # Not Pick or not take condition, this element is not added to your subsequence
    print_subsequences(index + 1, array, current_subseq_arr)

if __name__ == "__main__":
    arr1 = [3, 1, 2]
    print_subsequences(0, arr1, [])

#---------------------------------------------------------------------------------------------------
# 90. Subsets II - Input: nums = [1,2,2] Output: [[],[1],[1,2],[1,2,2],[2],[2,2]]
                            # May Contain Duplicate values in a subset, but not duplicates subsets
def subsets_II(index, arr, current_subarray, output):
    output.append(current_subarray.copy())

    for i in range(index, len(arr)):
        if i != index and arr[i] == arr[i-1]:
            continue

        current_subarray.append(arr[i])
        subsets_II(i + 1, arr, current_subarray, output)

        current_subarray.pop()
    return output

if __name__ == "__main__":
    arr = [3, 1, 2, 2]
    arr.sort()
    # print(subsets_II(0, arr, [], []))

#---------------------------------------------------------------------------------------------------
# 47. Permutations II - Input: nums = [1,1,2] Output: [[1,1,2], [1,2,1], [2,1,1]]
# Given a collection of numbers, nums, that might contain duplicates, return all possible unique permutations in any order.

class Solution:
    def all_possible_with_duplicates(self, nums, current_permutation, output, used):
        if len(current_permutation) == len(nums):
            output.append(current_permutation.copy())
            return
        
        for i in range(len(nums)):
            if used[i]:     # Have we already used this index?
                continue
            if i > 0 and nums[i] == nums[i - 1] and not used[i - 1]:    # Skip duplicate choices at the same level
                continue
                    
            used[i] = True
            current_permutation.append(nums[i])
            self.all_possible_with_duplicates(nums, current_permutation, output, used)
            current_permutation.pop()
            used[i] = False
        return output

    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        if not nums:
            return []
        nums.sort()
        used = [False] * len(nums)
        return self.all_possible_with_duplicates(nums, [], [], used)

#---------------------------------------------------------------------------------------------------
# 3483. Unique 3-Digit Even Numbers - Input: digits = [1,2,3,4] Output: 12 - ** SAME TO SAME PERMUTATION Problem **
# The 12 distinct 3-digit even numbers that can be formed are 124, 132, 134, 142, 214, 234, 312, 314, 324, 342, 412, and 432. 
                                                # Note that 222 cannot be formed because there is only 1 copy of the digit 2.
class Solution:
    def subseq_with_no_leading_zeroes(self, digits, current_subseq, ans, used):
        if len(current_subseq) == 3:
            if current_subseq[0] != 0 and current_subseq[2] % 2 == 0:
                ans[0] += 1
            return
        for i in range(len(digits)):
            if used[i]:
                continue
            if i > 0 and digits[i] == digits[i - 1] and not used[i - 1]:
                continue
            used[i] = True
            current_subseq.append(digits[i])
            self.subseq_with_no_leading_zeroes(digits, current_subseq, ans, used)
            current_subseq.pop()
            used[i] = False
        return ans
    
    def totalNumbers(self, digits: List[int]) -> int:
        if not digits or len(digits) <= 2:
            return 0
        digits.sort()
        used = [False] * len(digits)
        res = self.subseq_with_no_leading_zeroes(digits, [], [0], used)
        return res[0]

#---------------------------------------------------------------------------------------------------
# LeetCode - 60. K-th Permutation(Permutation Sequence) Tcol- O(n! . n), Scol- 0(K.n)

class Solution:
    def k_th_permutation(self, nums, used, current_permutation, counter, k):
        if len(current_permutation) == len(nums):
            counter[0] += 1
            if counter[0] == k:
                return "".join(current_permutation)
            return None

        for i in range(len(nums)):
            if used[i]:
                continue
            if i > 0 and nums[i] == nums[i-1] and not used[i-1]:
                continue
            used[i] = True
            current_permutation.append(nums[i])
            res = self.k_th_permutation(nums, used, current_permutation, counter, k)    # Capture the result from the deeper call
            if res: 
                return res
            current_permutation.pop()
            used[i] = False
    
    def getPermutation(self, n: int, k: int) -> str:
        if n <= 1:
            return f"{n}"
        used = [False] * n
        nums = [str(i + 1) for i in range(n)] 
        counter = [0]
        return self.k_th_permutation(nums, used, [], counter, k)

#---------------------------------------------------------------------------------------------------
# 77. Combinations -  Input: n = 4, k = 2 Output: [[1,2],[1,3],[1,4],[2,3],[2,4],[3,4]]

class Solution:
    def combinations(self, index, nums, k, current_combination, ans):
        if len(current_combination) == k:
            ans.append(current_combination.copy())
            return
        while index < len(nums):
            current_combination.append(nums[index])
            self.combinations(index + 1, nums, k, current_combination, ans)
            current_combination.pop()
            index += 1
        return ans

    def combine(self, n: int, k: int) -> list[list[int]]:
        if n <=1 :
            return [[1]]
        if k == 1:
            return [[i + 1] for i in range(n)]
        nums = [i+1 for i in range(n)]
        return self.combinations(0, nums, k, [], [])

#---------------------------------------------------------------------------------------------------
# 216. Combination Sum III - Input: k = 3, n = 9 Output: [[1,2,6],[1,3,5],[2,3,4]]

class Solution:
    def valid_combinations(self, index, nums, k, n, current_combination, current_sum, ans):
        if len(current_combination) == k and current_sum == n:
            ans.append(current_combination.copy())
            return

        while(index < len(nums)):
            current_combination.append(nums[index])
            current_sum += nums[index]
            self.valid_combinations(index + 1, nums, k, n, current_combination, current_sum, ans)
            current_sum -= current_combination.pop()
            index += 1
        return ans

    def combinationSum3(self, k: int, n: int) -> list[list[int]]:
        temp_sum = 0
        for i in range(k):
            temp_sum += i+1
        if n < temp_sum:
            return []
        nums = [i+1 for i in range(9)]

        return self.valid_combinations(0, nums, k, n, [], 0, [])

#---------------------------------------------------------------------------------------------------
# 131. Palindrome Partitioning

class Solution:
    def is_pallindrome(self, s, start, end):
        substr = s[start:end + 1]
        if substr == substr[::-1]:
            return True
        return False

    def no_of_partitions(self, index, s, path, ans):
        if index == len(s):
            ans.append(path.copy())
            return
        for i in range(index, len(s)):
            if self.is_pallindrome(s, index, i):
                path.append(s[index:i+1])
                self.no_of_partitions(i + 1, s, path, ans)
                path.pop()
        return ans
    
    def partition(self, s: str) -> list[list[str]]:
        if not s:
            return [[""]]
        return self.no_of_partitions(0, s, [], [])

#---------------------------------------------------------------------------------------------------
# 51. N-Queens

def Nqueens_solve(self, column_num, n, board, leftRow, leftUpperDiagonal, leftLowerDiagonal, ans):
    if column_num == n:
        ans.append(["".join(row) for row in board])
        return

    for row in range(n):
        if (
            leftRow[row] == 0
            and leftUpperDiagonal[row + column_num] == 0
            and leftLowerDiagonal[n - 1 + column_num - row] == 0
        ):
            board[row][column_num] = "Q"
            leftRow[row] = 1
            leftUpperDiagonal[row + column_num] = 1
            leftLowerDiagonal[n - 1 + column_num - row] = 1

            self.Nqueens_solve(
                column_num + 1, n, board, leftRow, leftLowerDiagonal, leftUpperDiagonal, ans
            )
            board[row][column_num] = "."
            leftRow[row] = 0
            leftUpperDiagonal[row + column_num] = 0
            leftLowerDiagonal[n - 1 + column_num - row] = 0
    return ans

if __name__ == "__main__":
    n = 4
    board = [["." for i in range(n)] for j in range(n)]
    leftRow = [0] * n
    leftUpperDiagonal = [0] * (2 * n - 1)
    leftLowerDiagonal = [0] * (2 * n - 1)
    # print(Nqueens_solve(0, n, board, leftRow, leftUpperDiagonal, leftLowerDiagonal, []))

#---------------------------------------------------------------------------------------------------
# 3498. Reverse Degree of a String

import string
class Solution:
    def reverseDegree(self, s: str) -> int:
        if not s:
            return 0
        char_map = {char: i+1 for i,char in enumerate(reversed(string.ascii_lowercase))}
        sum = 0
        product = 1
        for i in range(len(s)):
            product = (i + 1) * char_map[s[i]]
            sum += product
        return sum

#---------------------------------------------------------------------------------------------------
# 69. Sqrt(x)

class Solution:
    def mySqrt(self, x: int) -> int:
        if x <= 1:
            return x
        low = 0
        mid = high = x
        while low <= high:
            mid = (low + high) // 2
            mid_sqr = mid * mid
            if mid_sqr == x:
                return mid
            elif mid_sqr < x:
                ans = mid        # mid could be the truncated answer, save it
                low = mid + 1    # look in the upper half
            else:
                high = mid -1    # too high, look in the lower half

        return int(ans)

#---------------------------------------------------------------------------------------------------
# 4. Median of Two Sorted Arrays

class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        temp = []
        left = right = 0
        nums1high = len(nums1) - 1
        nums2high = len(nums2) - 1
        while left <= nums1high and right <= nums2high:
            if nums1[left] <= nums2[right]:
                temp.append(nums1[left])
                left += 1
            else:
                temp.append(nums2[right])
                right += 1
        while left <= nums1high:
            temp.append(nums1[left])
            left += 1
        while right <= nums2high:
            temp.append(nums2[right])
            right += 1
        mid = (0 + (len(temp) - 1)) // 2
        if len(temp) % 2 == 0:
            return ((temp[mid] + temp[mid + 1]) / 2)
        else:
            return (float(temp[mid]))

#---------------------------------------------------------------------------------------------------
# 1658. Minimum Operations to Reduce X to Zero - Using Sliding Window O(N), 0(1)

class Solution:
    def minOperations(self, nums: list[int], x: int) -> int:
        if not nums or not x:
            return -1
        target = sum(nums) - x

        if target < 0:
            return -1
        if target == 0:
            return len(nums)
        
        left = 0
        max_len = -1
        current_sum = 0

        for right in range(len(nums)):
            current_sum += nums[right]

            while current_sum > target:
                current_sum -= nums[left]
                left += 1
            if current_sum == target:
                max_len = max(max_len, right - left + 1)
        if max_len == -1:
            return -1
        else:
            return len(nums) - max_len 
            
#---------------------------------------------------------------------------------------------------
# 3550. Smallest Index With Digit Sum Equal to Index
 
class Solution:
    def smallestIndex(self, nums: List[int]) -> int:
        if not nums:
            return -1
        for i, num in enumerate(nums):
            numsum = 0
            while(num > 0):
                temp = num % 10
                numsum += temp
                num = num // 10
            if i == numsum:
                return i
        return -1

#---------------------------------------------------------------------------------------------------
# 6. Zigzag Conversion | Input: s = "PAYPALISHIRING", numRows = 4 | Output: "PINALSIGYAHRPI"
# Explanation:
# P     I    N              |    /|    /|    /|
# A   L S  I G              |  ^  |  ^  |  ^  |
# Y A   H R                 |/    |/    |/    |
# P     I                   |     |     |     

class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows <= 1 :
            return s
        rows = [""] * numRows
        current_row = 0
        going_down = False  # Direction flag

        for char in s:
            rows[current_row] += char   # Add character to the current row

            if current_row == 0 or current_row == numRows - 1:  # Change direction when hitting the top or bottom row
                going_down = not going_down     # Reverse direction
            
            current_row += 1 if going_down else -1  # Move to the next row based on direction
        return "".join(rows)    # Join all rows together to get the final transformed string

#---------------------------------------------------------------------------------------------------
# 1807. Evaluate the Bracket Pairs of a String - Input: s = "(name)is(age)yearsold", 
# knowledge = [["name","bob"],["age","two"]] Output: "bobistwoyearsold"

s = "(name)is(age)yearsold"
knowledge = [["a","b"]]
key_val = dict(knowledge)
print(key_val)
replaceables = []
output = ""
char = 0

while char != len(s):   # General Loop
    replacement_char = ""
    if s[char] == "(":  #Replacabloe chars
        char += 1
        while(s[char] != ")"):
            replacement_char += s[char] 
            char += 1
        char += 1
    if replacement_char:
        found_it = False
        if replacement_char in key_val:
                found_it = True
                output += key_val[replacement_char]
        if not found_it:
            output += "?"
    else:
        output += s[char]
        char +=1

print(output)

#---------------------------------------------------------------------------------------------------
# 1190. Reverse Substrings Between Each Pair of Parentheses - Input: s = "(ed(et(oc))el)" | Output: "leetcode"

s = "(ed(et(oc))el)"
stack = []
ans = ""

for char in s:
    if char == "(":
        stack.append(ans)
        ans = ""
    elif char == ")":
        ans = ans[::-1]
        ans = stack.pop() + ans
    else:
        ans += char

print(ans)

#---------------------------------------------------------------------------------------------------
# LeetCode - 994 - Rotten Oranges. 0(N x M)

from collections import deque
class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        if not grid: 
            return 0
        rows, columns = len(grid), len(grid[0])
        queue = deque()
        fresh_count = 0

        # Initialize queue with all rotten oranges
        for row in range(rows):
            for cols in range(columns):
                if grid[row][cols] == 2:
                    queue.append((row, cols, 0)) # (row, col, time)
                elif grid[row][cols] == 1:
                    fresh_count += 1

        time = 0
        # Directions for BFS: up, down, left, right
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        while queue:
            row, cols, time = queue.popleft()
            for dr, dc in directions:
                nr, nc = row + dr, cols + dc
                if 0 <= nr < rows and 0 <= nc < columns and grid[nr][nc] == 1:
                    grid[nr][nc] = 2
                    fresh_count -= 1
                    queue.append((nr, nc, time + 1))

        return time if fresh_count == 0 else -1

#---------------------------------------------------------------------------------------------------
# 1614. Maximum Nesting Depth of the Parentheses | Input: s = "(1+(2*3)+((8)/4))+1" Output: 3 | Input: s = "(1)+((2))+(((3)))" / Output: 3

class Solution:
    def maxDepth(self, s: str) -> int:
        if not s:
            return 0
        current_depacth = 0
        max_depth = float('-inf')
        for char in s:
            if char == "(":
                current_depth += 1
                max_depth = max(max_depth, current_depth)
            elif char == ")":
                current_depth -= 1
                max_depth = max(max_depth, current_depth)
            else:
                max_depth = max(max_depth, current_depth)
                continue
        return max_depth

#---------------------------------------------------------------------------------------------------
# LeetCode - 2608. Shortest Cycle in a Graph - Input: n = 7, edges = [[0,1],[1,2],[2,0],[3,4],[4,5],[5,6],[6,3]] | Output: 3
# Explanation: The cycle with the smallest length is : 0 -> 1 -> 2 -> 0 | Time: O(V · (V + E)) , Space: O(V + E) 
                                                                         # N = no. of nodes, E = no. of edgess
from collections import deque
def detect_cycle_BFS(source_node, adj_list, n):
    dist = [-1] * (n)
    Q = deque()
    Q.append([source_node, -1])     # [Current_node, Parent_node]
    dist[source_node] = 0
    current_cycle_length = float("inf")

    while Q:
        current_node = Q.popleft()
        current_child_node, current_parent_node = current_node[0], current_node[1]

        for neighbour in adj_list[current_child_node]:
            if dist[neighbour] == -1:
                dist[neighbour] = dist[current_child_node] + 1
                Q.append([neighbour, current_child_node])
            elif current_parent_node != neighbour:
                # closed a cycle: path to child + path to neighbour + this edge
                local_cycle_length = dist[neighbour] + dist[current_child_node] + 1
                current_cycle_length = min(current_cycle_length, local_cycle_length)
    return current_cycle_length

if __name__ == "__main__":
    n = 9
    adj_list = [[], [2, 3], [1, 4], [1], [2], [6], [5], [8, 9], [7, 9], [7, 8]]

    min_shortest_path = float("inf")
    for i in range(n + 1):      # BFS from EVERY node, fresh dist each time
        shortest_path = detect_cycle_BFS(i, adj_list, n + 1)
        min_shortest_path = min(shortest_path, min_shortest_path)
    print(-1 if min_shortest_path == float("inf") else "Shortest Cycles Length is  : ", min_shortest_path)

#---------------------------------------------------------------------------------------------------
# 28. Find the Index of the First Occurrence in a String - RollBack Appr. [ Time = 0(N x M) Space = O(1) ]
                                                            # Where N = Len. of Str. needle and M = Len. of Str. haystack
haystack = "mississippi"
needle = "issip"
class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        if not haystack or not needle or len(needle) > len(haystack):
            return -1
        i = j = 0
        while i < len(haystack):
            if  haystack[i] == needle[j]:
                print("Main Stack : ", haystack[i], "+  Substr : ", needle[j])
                i += 1
                j += 1
                if j == len(needle):
                    return i - j    # Mathematical Formula to find the first occurance of the string
            else:
                i = i - j + 1       # Rollback 'i' to the next starting character after where this match began
                j = 0
        return -1

#---------------------------------------------------------------------------------------------------
# 22. Generate Parentheses - Same Permutations BackTracking Intuition -> Time - O(4^n / sqrt(n)); Space - O(n)
                           # Main Intuition -                         -> We can add ( as long as open < n. 
                                                                     #-> We can add ) only when close < open
def permutations(open, close, n, current_perm, output):
    if len(current_perm) == 2 * n:
        output.append(current_perm)
        return
    if open < n:
        permutations(open + 1, close, n, current_perm + "(", output)
    if close < open:
        permutations(open, close + 1, n, current_perm + ")", output)
    return output

if __name__ == "__main__":
    n = 3
    # Output: ["((()))","(()())","(())()","()(())","()()()"]
    print(permutations(0, 0, n, "", []))

#---------------------------------------------------------------------------------------------------
# 32. Longest Valid Parentheses - Time - O(N), Space - O(N)

s = "())((()))()))(((())))"
# s = "()(())"
# s = "()(()"
max_valid = 0
stack = [-1]  # Initialize with -1 as base

for i, char in enumerate(s):
    if char == "(":
        stack.append(i)
        print("incoming ( brace ", stack)
    elif char == ")":
        stack.pop()
        if not stack:
            # No matching '(' for this ')'
            print("No matching '(' for this ')'", i)
            stack.append(i)
        else:
            # Valid substring found
            current_valid = i - stack[-1]
            print(f"current valid : {i} - {stack[-1]} : ", current_valid)
            max_valid = max(max_valid, current_valid)

# print(f"max valid parenthesis string size is : {max_valid}")

#---------------------------------------------------------------------------------------------------
# 136. Single Number - Given a non-empty array of integers nums, every element appears twice except for one. 
                     # Find that single one. - Constant Space, and linear Time

nums = [4,1,2,1,2]
                # Better Approach - Time Complexity: O(N), Space Col - O(N)
class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        store_map = {}
        for i in range(len(nums)):
            if nums[i] not in store_map:
                store_map[nums[i]] = 1
            else:
                store_map[nums[i]] += 1

        for num, i in store_map.items():
            if i == 1:
                return num

                # Optimal Approach - Using XOR Logic -  Time Complexity: O(N), Space Col - O(1)
class Solution:             
    def singleNumber(self, nums: list[int]) -> int:
        N = len(nums)                               # Xoring Same Numbers Gives 0 -> 2 ^ 2 = 0
        single_num = nums[0]                        # Xoring 0 and Any other number Gives that Number -> 0 ^ 2 = 2
        for i in range(1, N):                       # By that logic, For this - [1, 1, 2, 3, 3, 4, 4]
            single_num = single_num ^ nums[i]       # 1 ^ 1 = 0 | 4 ^ 4 = 0 | 3 ^ 3 = 0 | At last 0 ^ 2 = 2, We Return 2
        return single_num

#---------------------------------------------------------------------------------------------------
# 137. Single Number II -  Given an integer array nums where every element appears three times except for one, 
            # which appears exactly once. Find the single element and return it. must implement a solution with 
            # a linear runtime complexity and use only constant extra space.

class Solution:             # Time: O(32 * n) = O(n)        |       Space - O(1)
    def singleNumberII(self, nums: list[int]) -> int:
        our_number = 0
        for bitIndex in range(32):
            cnt_of_set_bits = 0
            for i in range(len(nums)):
                if nums[i] & (1 << bitIndex):
                    cnt_of_set_bits += 1
            if cnt_of_set_bits % 3 == 1:        # cause we wanna skip number with 3 occurances
                our_number = our_number | (1 << bitIndex)
                
        # Convert unsigned 32-bit result to signed 32-bit int - cause python treates 31st bit differently than other langs
        if our_number >= (1 << 31):
            our_number -= (1 << 32)
        return our_number

                                                # Sorting Approach - Time - O(N log N) + O(N / 3)  | Space - O(1)
    def singleNumberII_sortSoln(self, nums:List[int]) -> int:
        nums.sort()
        for i in range(1, len(nums), 3):
            if nums[i] != nums[i - 1]:
                return nums[i - 1]
        return nums[len(nums) - 1]

                                                # Optimal Bucket Soln. - Time  -  O(N)  |  Space - O(1)
    def singleNumberII_bucketSoln(self, nums:List[int]) -> int:
        ones = 0
        twos = 0
        for i in range(len(nums)):
            ones = (ones ^ nums[i]) & ~twos
            twos = (twos ^ nums[i]) & ~ones
        return ones
    
#---------------------------------------------------------------------------------------------------
# 260. Single Number III - Given an integer array nums, in which exactly two elements appear only once 
        # and all the other elements appear exactly twice. Find the two elements that appear only once. 
        # You can return the answer in any order.  must write an algorithm that runs in linear runtime complexity and uses only constant extra space.

class Solution:     # Map Soln. ,  Time - O(n log m) + m    |    Space - O(m)
    def singleNumber(self, nums: list[int]) -> list[int]:
        maps = {}
        for i in range(len(nums)):
            if nums[i] not in maps:
                maps[nums[i]] = 1
            else:
                maps[nums[i]] += 1
        ans = []
        for num, freq in maps.items():
            if freq < 2:
                ans.append(num)
        return ans

                # Optimal Bit Manipulation and Xor bucket Approach - Tcol - O(2N)   |   Space - O(1)
class Solution:
    def singleNumber(self, nums: list[int]) -> list[int]:
        xor_of_all = 0
        for i in range(len(nums)):
           xor_of_all ^= nums[i]

        number_with_right_most_bit_set = xor_of_all ^ (xor_of_all & (xor_of_all - 1))

        bucket1 = bucket2 = 0
        for i in range(len(nums)):
            if nums[i] & number_with_right_most_bit_set:
                bucket1 ^= nums[i]
            else:
                bucket2 ^= nums[i]
        return [bucket1, bucket2]

#---------------------------------------------------------------------------------------------------
# 921. Return the minimum number of moves required to make s valid. -- s = "()))(("  Output - 4
                    # Time - O(n), Space - O(1)
s = "()))(("
stack = [0]
count = 0
for i in range(len(s)):
    if s[i] == "(":
        stack[0] += 1
    else:
        if stack[0] > 0:
            stack[0] -= 1
        else:
            count += 1
if stack:
    count += stack[0]
print(count)

#---------------------------------------------------------------------------------------------------
# 223 - Given the coordinates of two rectilinear rectangles in a 2D plane, return the total area covered by the two rectangles.

class Solution:
    def computeArea(self, ax1: int, ay1: int, ax2: int, ay2: int, bx1: int, by1: int, bx2: int, by2: int) -> int:
        # 1. Calculate individual areas of both rectangles
        area_a = (ax2 - ax1) * (ay2 - ay1)
        area_b = (bx2 - bx1) * (by2 - by1)
        
        # 2. Calculate the dimensions of the overlapping region
        overlap_width = max(0, min(ax2, bx2) - max(ax1, bx1))
        overlap_height = max(0, min(ay2, by2) - max(ay1, by1))
        
        # 3. Total area is the sum of both minus the shared overlap
        return area_a + area_b - (overlap_width * overlap_height)

#---------------------------------------------------------------------------------------------------
# 2778. Sum of Squares of Special Elements 

class Solution:
    def sumOfSquares(self, nums: List[int]) -> int:
        if not nums:
            return 0
        op = 0
        n = len(nums)
        for i in range(n + 1):
            if n % (i + 1) == 0:
                print(i)
                op += nums[i] * nums[i]
        return op
    
#---------------------------------------------------------------------------------------------------
# 387. First Unique Character in a String - Input: s = "loveleetcode"  |  Output: 2

class Solution:
    def firstUniqChar(self, s: str) -> int:
        hash_map = {}
        for i,char in enumerate(s):
            if char not in hash_map:
                hash_map[char] = i
            elif char in hash_map:
                hash_map[char] = "repeating"
        print(hash_map)
        first_occ = -1
        for char, val in hash_map.items():
            if val != "repeating":
                first_occ = val
                break
        return first_occ

                # Array Soln. with comparision of ord(char)
class Solution:
    def firstUniqChar(self, s: str) -> int:
        arr = [0] * 26
        for i in range(len(s)):
            ch = s[i]
            arr[ord(ch) - ord('a')] += 1
        for i in range(len(s)):
            ch = s[i]
            if arr[ord(ch) - ord('a')] == 1:
                return i
        return -1

#---------------------------------------------------------------------------------------------------
# Given an integer n, return true if it is a power of two. Otherwise, return false. 
# An integer n is a power of two, if there exists an integer x such that n == 2x.  ---> Timw - O(Log(n)) 

class Solution: 
    def isPowerOfTwo(self, n: int) -> bool:
        if n <= 0:
            return False

        while n % 2 == 0:
            n = n // 2
        
        return n == 1
    
#---------------------------------------------------------------------------------------------------
# 1911. Maximum Alternating Subsequence Sum - space-optimized Dynamic Programming (DP) - Time - 0(n), Space - 0(1)

class Solution:
    def maxAlternatingSum(self, nums: List[int]) -> int:
        odd = even = 0
        for num in nums:
            even = max(even, odd + num)
            odd = max(odd, even - num)
        return even

#---------------------------------------------------------------------------------------------------
# 122. Best Time to Buy and Sell Stock II - space-optimized Dynamic Programming (DP) - Time - 0(n), Space - 0(1)

class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        even = 0
        odd = float('-inf')
        for num in prices:
            even = max(even, odd + num)
            odd = max(odd, even - num)
        return even

#---------------------------------------------------------------------------------------------------
# 62. Unique Paths - There is a robot on an m x n grid. The robot is initially located at the top-left corner (i.e., grid[0][0]). 
                   # The robot tries to move to the bottom-right corner (i.e., grid[m - 1][n - 1]). The robot can only move 
                   # either down or right at any point in time. Given the two integers m and n, return the number of possible 
                   # unique paths that the robot can take to reach the bottom-right corner.
# -- Recursive Soln.
                    #Tc -> O(2 ^ (n + m))   |   Sc -> O((n - 1)+(m - 1)) - ***Gets TLE 100%***
class Solution:
    def recursion(self, i, j):
        if i == 0 and j == 0:
            return 1
        if i < 0 or j < 0:
            return 0
        up = self.recursion(i - 1, j)
        left = self.recursion(i, j - 1)
        return up + left
    def uniquePaths(self, m: int, n: int) -> int:
        return self.recursion(m - 1, n - 1)
    
# -- Dynamic Programming Memoization Soln .
                    #Tc -> O(n x m)   |   Sc -> O((n - 1)+(m - 1)) + O(n x m)
class Solution:
    def recursion(self, i, j, dp):
        if i == 0 and j == 0:
            return 1
        if i < 0 or j < 0:
            return 0
        if dp[i][j] != -1:
            return dp[i][j]
        up = self.recursion(i - 1, j, dp)
        left = self.recursion(i, j - 1, dp)
        dp[i][j] = up + left
        return dp[i][j]
    def uniquePaths(self, m: int, n: int) -> int:
        dp = [[-1 for _ in range(n)] for _ in range(m)]
        return self.recursion(m - 1, n - 1, dp)

# -- Dynamic Programming Tabulation Soln .
                    #Tc -> O(n x m)   |   Sc -> O(n x m)
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp = [[0 for i in range(n)]for j in range(m)]
        for i in range(m):
            for j in range(n):
                if i == 0 and j == 0:
                    dp[i][j] = 1
                    continue
                up = 0
                left = 0
                if i > 0:
                    up = dp[i - 1][j]
                if j > 0:
                    left = dp[i][j - 1]
                dp[i][j] = up + left
        return dp[m - 1][n - 1]

# --------------------------------------------------------------------------------------------------
# 63. Unique Paths II - Given an m x n integer array grid. There is a robot initially located at the top-left corner
                      # and tries to move to the bottom-right corner - An obstacle and space are marked as 1 or 0 
                      # in grid. A path that the robot takes cannot include any obstacle.
                      # Return the number of possible --unique paths--

class Solution:       # -- Dynamic Programming Memoization Soln .
    def rec(self, i, j, obstacleGrid, dp):
        if i < 0 or j < 0 or obstacleGrid[i][j] == 1:
            return 0
        if i == 0 and j == 0:
            return 1
        if dp[i][j] != -1:
            return dp[i][j]
        up = self.rec(i - 1, j, obstacleGrid, dp)
        left = self.rec(i, j - 1, obstacleGrid, dp)
        dp[i][j] = up + left
        return dp[i][j]
    
    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
        n, m = len(obstacleGrid), len(obstacleGrid[0])
        if obstacleGrid[0][0] == 1 or obstacleGrid[n - 1][m - 1] == 1:
            return 0
        dp = [[-1 for _ in range(m)] for _ in range(n)]
        return self.rec(n - 1, m - 1, obstacleGrid, dp)

# -- Dynamic Programming Tabulation Soln .
class Solution: 
    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
        n, m = len(obstacleGrid), len(obstacleGrid[0])
        dp = [[-1 for _ in range(m)]for _ in range(n)]
        for i in range(n):
            for j in range(m):
                if obstacleGrid[i][j] == 1:
                    dp[i][j] = 0
                elif i == 0 and j == 0:
                    dp[i][j] = 1
                else:
                    up = 0
                    left = 0
                    if i > 0:
                        up = dp[i - 1][j]
                    if j > 0:
                        left = dp[i][j - 1]
                    dp[i][j] = up + left
        return dp[n - 1][m - 1]

# --------------------------------------------------------------------------------------------------
# 64. Minimum Path Sum - Given a m x n grid filled with non-negative numbers, find a path from top left to bottom right,
                                                                # which minimizes the sum of all numbers along its path.
# -- Dynamic Programming Memoization Soln .
class Solution:                           #Tc -> O(n x m)   |   Sc -> O((n - 1)+(m - 1)) + O(n x m)
    def rec(self, i, j, grid, dp):
        if i == 0 and j == 0:
            return grid[i][j]
        if i < 0 or j < 0:
            return float('inf')
        if dp[i][j] != -1:
            return dp[i][j]
        up = grid[i][j] + self.rec(i - 1, j, grid, dp)
        left = grid[i][j] + self.rec(i, j - 1, grid, dp)
        dp[i][j] = min(up, left)
        return dp[i][j]
    
    def minPathSum(self, grid: list[list[int]]) -> int:
        if not grid:
            return 0
        n, m = len(grid), len(grid[0])
        dp = [[-1 for _ in range(m)]for _ in range(n)]
        return self.rec(n - 1, m - 1, grid, dp)

# -- Dynamic Programming Tabulation Soln .
class Solution:                           #Tc -> O(n x m)   |   Sc -> O(n x m)
    def minPathSum(self, grid: list[list[int]]) -> int:
        if not grid:
            return 0
        n, m = len(grid), len(grid[0])
        dp = [[-1 for _ in range(m)] for _ in range(n)]
        for i in range(n):
            for j in range(m):
                if i == 0 and j == 0:
                    dp[i][j] = grid[0][0]
                else:
                    up = dp[i - 1][j] if i > 0 else float('inf')
                    left = dp[i][j - 1] if j > 0 else float('inf')
                    
                    # Minimum of the two incoming paths + current cell cost
                    dp[i][j] = grid[i][j] + min(up, left)
        return dp[n - 1][m - 1]
                
# --------------------------------------------------------------------------------------------------
# 3551. Minimum Swaps to Sort by Digit Sum - given an array nums of distinct positive integers. need to sort the array
                                            #in increasing order based on the sum of the digits of each number.
class Solution:                           #Return the minimum number of swaps required to rearrange nums into this sorted order
    def digit_sum(self, num):
        sum = 0
        while num != 0:                         # nums = [18,43,34,16] | Digit Sum - [9, 7, 7, 7] | Output: 2(swaps needed)
            digit = num % 10
            sum += digit
            num = num // 10
        return sum

    def minSwaps(self, nums: List[int]) -> int:
        if not nums:
            return 0
        digit_summed_arr = []
        for num in nums:
            digit_summed_arr.append(self.digit_sum(num))
        
        sorted_indices = list(range(len(nums)))      # Create a list of indices [0, 1, 2, ..., n-1]
        sorted_indices.sort(key=lambda x: (digit_summed_arr[x], nums[x]))  
        
        visited = [False] * len(nums)
        swaps = 0
        for i in range(len(nums)):
            if visited[i] or sorted_indices[i] == i:
                continue
            cycle_size = 0
            j = i
            while not visited[j]:
                visited[j] = True
                j = sorted_indices[j]   # Move to the index this element belongs to
                cycle_size += 1
            if cycle_size > 0:
                swaps += (cycle_size - 1)
        return swaps

# --------------------------------------------------------------------------------------------------
# 120. Triangle --- Given a triangle array, return the minimum path sum from top to bottom.
                    # EX - Input: triangle = [[2],[3,4],[6,5,7],[4,1,8,3]]  - Output: 11
                    # -- Dynamic Programming Memoization Soln. Tcol -> O(n x n)  |  Scol -> O(n x n) + O(n)
class Solution:     
    def rec(self, i, j, triangle, dp):
        if i == (len(triangle) - 1):                                               #    2
            return triangle[len(triangle) - 1][j]                                  #   3 4
        if dp[i][j] is not None:                                                   #  6 5 7
            return dp[i][j]                                                        # 4 1 8 3
        down = triangle[i][j] + self.rec(i + 1, j, triangle, dp)
        diagonal = triangle[i][j] + self.rec(i + 1, j + 1, triangle, dp)
        dp[i][j] = min(down, diagonal)
        return dp[i][j]
    
    def minimumTotal(self, triangle: list[list[int]]) -> int:
        if not triangle:
            return 0
        n = len(triangle)
        dp = [[None for _ in range(n)]for _ in range(n)]
        return self.rec(0, 0, triangle, dp)

class Solution:      # -- Dynamic Programming Tabukation Soln. Tcol -> O(n x n)  |  Scol -> O(n x n)
    def minimumTotal(self, triangle: list[list[int]]) -> int:
        n = len(triangle)
        dp = [[-1 for _ in range(n)]for _ in range(n)]

        # Fill the bottom row of dp with the actual bottom row of the triangle
        for j in range(n):
            dp[n - 1][j] = triangle[n - 1][j]

        for i in range(n - 2, -1, -1):
            for j in range(i, -1 , -1):
                down = triangle[i][j] + dp[i + 1][j]
                diagonal = triangle[i][j] + dp[i + 1][j + 1]
                dp[i][j] = min(down,diagonal)
        return dp[0][0]
        
# --------------------------------------------------------------------------------------------------
# 537. Complex Number Multiplication - A complex number can be represented as "a + bi" a = real, b = imaginary
                # Tcol -> O(1), Scol -> O(1)
class Solution:
    def complexNumberMultiply(self, num1: str, num2: str) -> str:
        def parse_complex(s):
            parts = s.split("+")
            real = int(parts[0]) 
            imag = int(parts[1][:-1])
            return real, imag

        a, b = parse_complex(num1)
        c, d = parse_complex(num2)
        real = a * c - b * d
        imag = a * d + b * c
        return str(real) + "+" + str(imag) + "i"

# --------------------------------------------------------------------------------------------------
# 931. - Minimum Falling Path Sum - Given an n x n array of integers matrix, 
                                     # return the minimum sum of any falling path through matrix.
# -- Dynamic Programming Memoization Soln. Tcol -> O(n x n)  |  Scol -> O(n x n) + O(n) 
class Solution:
    def rec(self, i, j, matrix, dp):
        if j < 0 or j >= len(matrix[0]):
            return float('inf')
        if i == 0:
            return matrix[0][j]
        if dp[i][j] != float('inf'):
            return dp[i][j]
        
        up = matrix[i][j] + self.rec(i - 1, j, matrix, dp)
        left_diagonal = matrix[i][j] + self.rec(i - 1, j - 1, matrix, dp)
        right_diagonal = matrix[i][j] + self.rec(i - 1, j + 1, matrix, dp)
        dp[i][j] = min(up, left_diagonal, right_diagonal)
        return dp[i][j]    
        
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        n, m = len(matrix), len(matrix[0])
        dp = [[float('inf') for _ in range(m)]for _ in range(n)]
        minimum_sum = float('inf')
        for j in range(m):
            minimum_sum = min(minimum_sum, self.rec(n - 1, j, matrix, dp))
        return minimum_sum

# -- Dynamic Programming Tabulation Soln. Tcol -> O(n x n) + O(n) |  Scol -> O(n x n)
    def minFallingPathSum_using_Tabulation(self, matrix: list[list[int]]) -> int:
        n, m = len(matrix), len(matrix[0])
        dp = [[float('inf') for _ in range(m)]for _ in range(n)]
        for j in range(m):
            dp[0][j] = matrix[0][j]
        
        for i in range(1, n):
            for j in range(m):
                up = matrix[i][j] + dp[i - 1][j]
                left_diagonal = float('inf')
                if j - 1 >= 0:
                    left_diagonal = matrix[i][j] + dp[i - 1][j - 1]
                right_diagonal = float('inf')
                if j + 1 < m:
                    right_diagonal = matrix[i][j] + dp[i - 1][j + 1]
                dp[i][j] = min(up, left_diagonal, right_diagonal)
        minimum_sum = float('inf')
        for j in range(m):
            minimum_sum = min(minimum_sum, dp[n - 1][j])
        return minimum_sum

# --------------------------------------------------------------------------------------------------
# 564. Find the Closest Palindrome - Given a string n representing an integer, 
# return the closest integer (not including itself), which is a palindrome. If there is a tie, return the smaller one.

class Solution:      # Tcol -> O(1), Scol-> O(1) |  n is representing an integer in the range [1, 1018 - 1].
    def nearestPalindromic(self, n: str) -> str:
        length = len(n)
        N = int(n)
        # Edge cases: e.g., 100 -> 99, 999 -> 1001
        candidates = { 10**(length - 1) - 1, 10**length + 1} 
        # Take the prefix (first half of the string)
        prefix = int(n[:(length + 1) // 2])
        # Try prefix - 1, prefix, and prefix + 1
        for p in (prefix - 1, prefix, prefix + 1):
            p_str = str(p)
            # Create a palindrome by mirroring the prefix
            if length % 2 == 0:
                pal = int(p_str + p_str[::-1])
            else:
                pal = int(p_str + p_str[:-1][::-1])
            # The problem requires a DIFFERENT palindrome
            if pal != N:
                candidates.add(pal)
        
        # Find the candidate with the minimum absolute difference.
        # Tie-breaker: choose the smaller palindrome value. # min(iterable, key=function)
        best = min(candidates, key=lambda x: (abs(x - N), x))
        
        return str(best)

# --------------------------------------------------------------------------------------------------
# 3863. Minimum Operations to Sort a String - In one operation, you can select any substring of s 
      # that is not the entire string and sort it in non-descending alphabetical order. Return the minimum number of operations 
      # required to make s sorted in non-descending order. If it is not possible, return -1.

class Solution:             # Tcol - O(NlogN), Scol - O(N)
    def minOperations(self, s: str) -> int:
        minChar, maxChar = min(s), max(s)
        if sorted(s) == list(s):
            return 0
        elif len(s) == 2:
            return -1
        elif minChar == s[0] or maxChar == s[-1]:
            return 1
        # Check if the exact boundary characters are unique (frequency == 1) Check the middle segment (handles "card")
        if any(c == minChar or c == maxChar for c in s[1:-1]):
            return 2
        # Tragic boundary state (handles "edc")
        else:
            return 3

# --------------------------------------------------------------------------------------------------
# 4083. Minimum Deletions to Make Array Sharp - Find the minimum number of deletions needed to remove all adjacent 
# duplicate elements from an array, so that no two neighboring numbers are equal.
# (Note: Since x XOR y == 0 only when x == y, the condition a[i] XOR a[i + 1] != 0 simply means adjacent elements 
                        # must be different.)
nums = [4,4,9,4]                            # Time - O(N), Space - O(1)
number_of_deletions = 0
current = 0
next_val = 1
while next_val < len(nums):
    if nums[current] ^ nums[next_val] == 0 or nums[current] ^ nums[next_val] < 0:
        print(f"{current},{next_val}")
        current = next_val
        next_val += 1
        number_of_deletions += 1
    else:
        current = next_val
        next_val += 1
    print(nums, current, next_val)

print(number_of_deletions)

# --------------------------------------------------------------------------------------------------
# 4084. Last Visited Cell in a Directional Grid - Find the 0-based coordinates [r, c] of the last cell reached 
# when starting at (0, 0) and following the directional instructions ('L', 'R', 'U', 'D') until the path goes out of bounds 
# or attempts to revisit a cell.(Note: The move that would leave the grid or cause a revisit is aborted, 
                                                # making the previous position the final stopping point.)
class Solution:
    def lastVisitedCell(self, grid: list[list[str]]) -> list[int]:
        n, m  = len(grid), len(grid[0])         # Time - O(n * m), Space - O(1)
        i = j = prev_i = prev_j = 0

        while 0 <= i < n and 0 <= j < m:
            if grid[i][j] == 'visited':
                return [prev_i, prev_j]

            dp = grid[i][j]
            prev_i, prev_j = i, j
            grid[i][j] = 'visited'
            
            if dp == 'L':
                j -= 1
            elif dp == 'R':
                j += 1
            elif dp == 'U':
                i -= 1
            elif dp == 'D':
                i += 1
        return [prev_i, prev_j]

# --------------------------------------------------------------------------------------------------
# 416. Partition Equal Subset Sum - Given an integer array nums, return true if you can partition the array 
#           into two subsets such that the sum of the elements in both subsets is equal or false otherwise.
                                        # ---*--- Dynamic Programming Tabulation Soln. ---*---       
def subset_sum_eq_K_Tabulation(array, k):       # Tcol -> O(n x k)  |  Scol -> O(n x k)
    dp = [[False for _ in range(k + 1)] for _ in range(len(array))]
    for i in range(len(array)):       # Base case: a target sum of 0 is always possible (with an empty subset)
        dp[i][0] = True
    if array[0] <= k:                 # Base case: for the first element
        dp[0][array[0]] = True

    for index in range(1, len(array)):
        for target in range(1, k + 1):
            not_take = dp[index - 1][target]
            take = False
            if target >= array[index]:
                take = dp[index - 1][target - array[index]]
            dp[index][target] = take | not_take
    return dp[len(array) - 1][k]

if __name__ == "__main__":
    array = [1, 5, 11, 5]
    total_sum = sum(array)

    if total_sum % 2 != 0:      # If the total sum is odd, we cannot partition it into two equal integer sums
        print(False)
    else:
        target = total_sum // 2
        print(subset_sum_eq_K_Tabulation(array, target))

# --------------------------------------------------------------------------------------------------
# 274. H-Index - Given an array of integers citations where citations[i] is the number of citations a researcher received 
# for their ith paper, return the researcher's h-index [the maximum value of h such that the given researcher has 
# published at least h papers that have each been cited at least h times.]  

class Solution:
    def hIndex(self, citations: list[int]) -> int:
        citations.sort()
        citations.reverse()
        res = 0
        for i in range(len(citations)):
            if i + 1 <= citations[i]:
                res = i + 1
        return res

# --------------------------------------------------------------------------------------------------
# 2035. Partition Array Into Two Arrays to Minimize Sum Difference - You need to partition nums into 
# two arrays of length n to minimize the absolute difference of the sums of the arrays.Return the 
                                                            # minimum possible absolute difference.
class Solution:                     # ---*--- Dynamic Programming Tabulation Soln. ---*---  
    def minimumDifference(self, nums: list[int]) -> int:
        total_sum = sum(nums)       # Tcol -> O(n x k)  |  Scol -> O(n x k)
        k = total_sum
        
        dp = [[False for _ in range(k + 1)]for _ in range(len(nums))]
        for i in range(len(nums)):
            dp[i][0] = True
        if nums[0] <= k:
            dp[0][nums[0]] = True
        for index in range(1, len(nums)):
            for target in range(1, k + 1):
                not_take = dp[index - 1][target]
                take = False
                if nums[index] <= target:
                    take = dp[index - 1][target - nums[index]]
                dp[index][target] = take or not_take

        # dp[n - 1][col 0 ->.....total_Sum]
        min_difference = float('inf')
        for s1 in range((total_sum // 2) + 1):
            if dp[len(nums) - 1][s1] == True:
                min_difference = min(min_difference, (total_sum - s1) - s1) 
        return min_difference

sol = Solution()
# print(sol.minimumDifference([3,9,7,3]))

# --------------------------------------------------------------------------------------------------
# 1254. Number of Closed Islands - Given a 2D grid consists of 0s (land) and 1s (water). An island is a maximal 
# 4-directionally connected group of 0s and a closed island is an island totally (all left, top, right, bottom) surrounded by 1s.
# Return the number of closed islands.  

class Solution:                      # Tcol -> O(M x N), Scol -> O(M x N), M = no. of cols. ; N = no. of rows
    def DFS(self, grid, i, j):
        if ( i < 0 or i >= len(grid) or j < 0 or j >= len(grid[0]) or grid[i][j] == 1):  
            return  
        grid[i][j] = 1
        self.DFS(grid, i + 1, j)
        self.DFS(grid, i - 1, j)
        self.DFS(grid, i, j + 1)
        self.DFS(grid, i, j - 1)

    def closedIsland(self, grid: list[list[int]]) -> int:
        n, m = len(grid), len(grid[0])
        for i in range(n):          # Step 1: Flood/destroy all land connected to the boundary
            for j in range(m):
                if (i == 0 or i == n - 1 or j == 0 or j == m - 1) and grid[i][j] == 0: # If it's on the border and it's land
                    self.DFS(grid, i, j)

        count = 0
        for i in range(1, n -1):    # Step 2: Count the remaining isolated closed islands
            for j in range(1, m - 1):
                if grid[i][j] == 0:
                    self.DFS(grid, i, j)
                    count += 1
        return count

# --------------------------------------------------------------------------------------------------
# 258. Add Digits - Given an integer num, repeatedly add all its digits until the result has only one digit, and return it.

num = 47865829
nums = str(num)
while len(nums) > 1:
    inner_num = int(nums)
    sum = 0
    while inner_num:
        digit = inner_num % 10
        sum += digit 
        inner_num = inner_num // 10
    nums = str(sum)
# print(nums)

# ---------------------------------------------------------------------------------------------------------------------
# 4092. Binary Digit Score - Given two integers a and b, - Let s1 and s2 be the number of set bits in the 
# binary representations of a and b, If s1 >= s2, the score is s1 * s2. Otherwise, s2 / s1 using **integer division.**

class Solution:                                         # a = 5     binary - 0101   2 < 4
    def calculateScore(self, a: int, b: int) -> int:    # b = 15    binary - 1111   $ 4 // 2 = 2
        s1 = f"{a:016b}"
        s2 = f"{b:016b}"

        inner_s1, inner_s2 = int(s1), int(s2)
        a_count, b_count = 0, 0

        while inner_s1 > 0 or inner_s2 > 0:
            digit1 = inner_s1 % 10
            digit2 = inner_s2 % 10
            if digit1 == 1:
                a_count += 1
            if digit2 == 1:
                b_count += 1
            inner_s1 = inner_s1 // 10
            inner_s2 = inner_s2 // 10

        if a_count >= b_count:
            return (a_count * b_count) 
        else:
            return (b_count // a_count)

# ---------------------------------------------------------------------------------------------------
# 283. Move Zeroes - Given an integer array nums, move all 0's to the end of it 
                    # while maintaining the relative order of the non-zero elements. - DO IT In - Place
nums = [0, 0, 1, 0, 1, 1, 0]

i = 0
j = len(nums)
while i < j:
    if nums[i] == 0:
        print(i)
        nums.pop(i)
        nums.append(0)
        j -= 1
    else:
        i += 1

# print(nums)

# ---------------------------------------------------------------------------------------------------
# 442. Find All Duplicates in an Array - Given an integer array nums of length n where all the integers of nums 
#      are in the range [1, n] and each integer appears at most twice, return an array of all the integers that appears twice.
                                # 0(N)
nums = [4, 3, 2, 7, 8, 2, 3, 1]
n = len(nums)
maps = {}
ans = []
for i in range(n):
    if nums[i] not in maps:
        maps[nums[i]] = 1
    else:
        maps[nums[i]] += 1
for num, count in maps.items():
    if count == 2:
        ans.append(num)

# print(maps)
# print(ans)

# ---------------------------------------------------------------------------------------------------
# 3963. Create Grid With Exactly One Path - Construct any m x n grid of '.' & '#', where: '.' - free cell.'#' - obstacle cell.
        # Starts AT [0, 0] ends at [m - 1[n - 1], can only move right and down, Return any grid such that 
                                                                        # there is exactly one valid path.
def rec(grid, i, j, m, n):
    if i >= m or j >= n:
        return False
    grid[i][j] = "."
    if i == m - 1 and j == n - 1:
        return True
    if rec(grid, i, j + 1, m, n):   # Right
        return True
    if rec(grid, i + 1, j, m, n):   # Down
        return True
    grid[i][j] = "#"    # Backtrack
    return False

m, n = 3, 4
grid = [['#' for _ in range(n)] for _ in range(m)]
rec(grid, 0, 0, m, n)
# print(["".join(row) for row in grid])

# ---------------------------------------------------------------------------------------------------
# 4088. Difference Between Peaks and Valleys - index i is a peak if   : 0 < i < n - 1  nums[i - 1] < nums[i] > nums[i + 1]
                                            #  index i is a valley if : 0 < i < n - 1  nums[i - 1] > nums[i] < nums[i + 1]
                                            #  Return (peak - valley)
peak = valley = 0
nums = [1,5,2,4,1,3,0]
n = len(nums)
i = 0
j = 1
k = 2
if len(nums) < 3:
    pass
    # print(0)
if len(nums) == 3:
    pass
    # print(nums[1])

while k < n:
    if nums[i] < nums[j] and nums[j] > nums[k]:
        peak += nums[j]
        i += 1
        j += 1
        k += 1
    elif nums[i] > nums[j] and nums[j] < nums[k]:
        valley += nums[j]
        i += 1
        j += 1
        k += 1
    else:
        i += 1
        j += 1
        k += 1

# print(peak - valley)

# ---------------------------------------------------------------------------------------------------
# 4079. Prime Subset Selection I - Given n (upper limit for primes), s (maximum allowed sum).
                  # Objective: Maximize the number of selected unique primes such that total sum of primes <= s

class Solution:
    def sieve_of_eratosthenes(self, n):
        is_prime = [True] * (n + 1)
        is_prime[0] = is_prime[1] = False

        for i in range(2, int(n ** 0.5) + 1):
            if is_prime[i]:
                for j in range(i * i, n + 1, i):
                    is_prime[j] = False
        primes = [i for i, prime in enumerate(is_prime) if prime]
        return primes
        
    def maxPrimes(self, n: int, s: int) -> list[int]:
        if n < 2:
            return []
        primes = self.sieve_of_eratosthenes(n)
        selected_primes = []
        current_sum = 0
        for p in primes:
            if current_sum + p <= s:
                current_sum += p
                selected_primes.append(p)
            else:
                break  # Any subsequent prime will also exceed s
        return selected_primes
    
# ---------------------------------------------------------------------------------------------------
# 3882. Minimum XOR Path in a Grid - Given a m x n grid filled with non-negative integers, find a path from top-left (0,0) to
                  # bottom-right (m-1, n-1), moving only right or down, which minimizes the bitwise XOR of all values 
                               # along the path (including both endpoints).
class Solution:
    def f(self, i, j, grid, dp):
        if i == 0 and j == 0:           # Time - O(n·m·K) where K = max set size;  Space - O(n·m·K)
            return {grid[0][0]}
        if i < 0 or j < 0:
            return set()                # Note: Unlike min-path-sum, XOR is not monotonic, so DP must track the
        if dp[i][j] != -1:              # set of all reachable XORs per cell — not a single best value.
            return dp[i][j]

        # Get all reachable XOR paths from UP and LEFT
        up_paths = self.f(i - 1, j, grid, dp)
        left_paths = self.f(i, j - 1, grid, dp)

        # Compute new XOR totals for current cell
        res = set()
        for p in up_paths:
            res.add(p ^ grid[i][j])
        for p in left_paths:
            res.add(p ^ grid[i][j])

        dp[i][j] = res
        return dp[i][j]

    def minCost(self, grid: list[list[int]]) -> int:
        n, m = len(grid), len(grid[0])
        dp = [[-1 for _ in range(m)] for _ in range(n)]
        
        all_possible_xors = self.f(n - 1, m - 1, grid, dp)
        return min(all_possible_xors)

# --------------------------------------------------------------------------------------------------
# 80. Remove Duplicates from Sorted Array II - Given an integer array nums sorted in non-decreasing order, 
                    # remove some duplicates in-place such that each unique element appears at most twice.

nums = [1, 1, 2, 2, 2, 3, 4, 4]
n = len(nums) - 1
k = 0
maps = {}
while n >= 0:
    if nums[n] not in maps:
        maps[nums[n]] = 1
        k += 1
    elif nums[n] in maps and maps[nums[n]] == 1:
        maps[nums[n]] += 1
        k += 1
    elif nums[n] in maps and maps[nums[n]] >= 2:
        nums.pop(n)
    n -= 1

# print(k)
# print(nums)

# --------------------------------------------------------------------------------------------------
# 1071. Greatest Common Divisor of Strings - Given two strings str1 and str2, return the largest string x 
                                        #    such that x divides both str1 and str2.
                                        #    Input: str1 = "ABABAB", str2 = "ABAB" Output: "AB"
s1 = "ABCABC"
s2 = "ABC"
flag = False

if s1 + s2 == s2 + s1:
    # print("gcd exits")
    flag = True
else:
    pass
    # print("nope lads, its doesn't")

def gcd(a, b):                            # Iterative GCD - W/O violating Recursion Stack Space
    while b:
        a, b = b, a % b
    return a

if flag:
    n = gcd(len(s1), len(s2))
    # print(s1[0 : n])

# --------------------------------------------------------------------------------------------------
# 1207. Unique Number of Occurrences - Given an array of integers arr, return true if the number of occurrences of each value 
                                     # in the array is unique or false otherwise.
                                     # arr = [1,2,2,1,1,3] Output: true - The value 1 has 3 occurrences, 
class Solution:                      # 2 has 2 and 3 has 1. No two values have the same number of occurrences.
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        maps = {}
        for num in arr:
            if num not in maps:
                maps[num] = 1
            elif num in maps:
                maps[num] += 1
            
        map2 = {}
        for vals in maps.values():
            if vals in map2:
                return False
            else:
                map2[vals] = 1
        return True

# --------------------------------------------------------------------------------------------------
# 74. Search a 2D Matrix - given an m x n integer matrix, Each row is sorted   | # Tcol -> O(log(n * m))
                          # The first integer of each row is greater than the last integer of the previous row.
                          # Given an integer 'target', return true if target is in matrix or false otherwise.

class Solution:          # Input: matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]], target = 3 | Output: True
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        if not matrix or not matrix[0]:
            return False
        n, m = len(matrix), len(matrix[0])
        left, right = 0, (n * m) - 1  # 0 indexed flattened array, starting and ending index no.

        while left <= right:
            mid = (left + right) // 2              # [ 1, 3, 5, 7]      target = 20
            row = mid // m                         # [10,11,16,20]  <-- Output: True
            cols = mid % m                         # [23,30,34,60]
                    # This trick allows the computer to treat the grid as one long line without wasting any memory rewriting it
            if matrix[row][cols] == target:
                return True
            elif matrix[row][cols] < target:
                left = mid + 1
            else:
                right = mid - 1
        return False

class Solution:          # Tcol -> 0(n + m)
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        n, m = len(matrix), len(matrix[0])         
        k = -1
        for i in range(n):
            if target < matrix[i][m - 1]:
                k = i
                break
        for j in range(m):
            if matrix[k][j] == target:
                return True
        return False

# --------------------------------------------------------------------------------------------------
# 622. Design Circular Queue - Pure List Implementation

class MyCircularQueue:
    def __init__(self, k: int):
        self.k = k
        self.Q = [None] * k

    def enQueue(self, value: int) -> bool:
        if self.Q[self.k - 1] == None:
            for i in range(self.k):
                if self.Q[i] == None:
                    self.Q[i] = value 
                    return True
        else:  
            return False

    def deQueue(self) -> bool:
        if self.Q[0] != None:
            for i in range(1, self.k):       # Shift all elements to the left by 1 position
                self.Q[i - 1] = self.Q[i]
            self.Q[self.k - 1] = None
            return True
        else:
            return False

    def Front(self) -> int:
        if self.Q[0] != None:
            return self.Q[0]
        else:
            return None

    def Rear(self) -> int:
        if self.Q[0] != None:
            for i in range(self.k - 1, -1, -1):
                if self.Q[i] != None:
                    return self.Q[i]
        else:
            return None

    def isEmpty(self) -> bool:
        if self.Q[0] == None:
            return True
        else:
            return False

    def isFull(self) -> bool:
        if self.Q[self.k - 1] != None:
            return True
        else:
            return False

                           # wrap-around modular arithmetic Implementation - No Loops / No Shifting

class MyCircularQueue2:    # Tcol -> O(1) | Scol -> O(k)
    def __init__(self, k: int):
        self.k = k
        self.Q = [None] * k
        self.head = 0
        self.tail = 0
        self.count = 0

    def enQueue(self, value: int) -> bool:
        if self.isFull():
            return False
        self.Q[self.tail] = value
        self.tail = (self.tail + 1) % self.k
        self.count += 1
        return True

    def deQueue(self) -> bool:
        if self.isEmpty():
            return False
        self.Q[self.head] = None
        self.head = (self.head + 1) % self.k
        self.count -= 1
        return True 

    def Front(self) -> int:
        if self.isEmpty():
            return -1
        return self.Q[self.head]

    def Rear(self) -> int:
        if self.isEmpty():
            return -1
        return self.Q[(self.tail - 1 + self.k) % self.k]

    def isEmpty(self) -> bool:
        return self.count == 0

    def isFull(self) -> bool:
        return (self.count == self.k)

myCircularQueue = MyCircularQueue(3)
myCircularQueue = MyCircularQueue2(3)

def tests():
    print(myCircularQueue.enQueue(1))  # return True
    print(myCircularQueue.enQueue(2))  # return True
    print(myCircularQueue.enQueue(3))  # return True
    print(myCircularQueue.enQueue(4))  # return False
    print(myCircularQueue.Rear())      # return 3
    print(myCircularQueue.isFull())    # return True
    print(myCircularQueue.deQueue())   # return True
    print(myCircularQueue.enQueue(4))  # return True
    print(myCircularQueue.Rear())      # return 4

# --------------------------------------------------------------------------------------------------
# 50. Pow(x, n) - Implement pow(x, n), which calculates x raised to the power n (i.e., xn). 
                # -100.0 < x < 100.0 | -231 <= n <= 231-1 | -104 <= xn <= 104

class Solution:                 # Exponentiation by Squaring - Tcol - O(logN) - Iterative Approach
    def myPow(self, x: float, n: int) -> float:
        exp = abs(n)            # Handle the negative exponent case using the absolute value
        ans = 1.0
        while exp > 0:
            if exp % 2 != 0:    # Check the current lowest bit of the exponent
                ans *= x
            x *= x
            exp //= 2           # Use integer division to reduce the exponent
                                # Invert exactly once at the end if n was originally negative
        if n < 0:
            return 1.0 / ans
        return ans
    # *** -------------------------------------------------------- *** #

    def power(self, x: float, exp: int, ans: float) -> float:
        if x == 0:
            return 0
        if exp == 0:
            return ans
        if exp % 2 != 0:
            ans *= x
        return self.power(x * x, exp // 2, ans) 
                                              # Exponentiation by Squaring - Tcol - O(logN) - Recursive Approach
    def myPow_using_Recursion(self, x: float, n: int) -> float:
        result = self.power(x, abs(n), 1.0)   # 1. Compute the result using the absolute value of the exponent
        if n < 0:                             # 2. Invert exactly once at the very end if n was negative
            return 1.0 / result
        return result

                    # Recursive Binary Exponenciation Soln. ,  Time - O(Log N),  Space - Auxiliary (O(Log N))
class Solution:
    def solvePow(self, x, n):
        if n == 0:
            return 1
        if n < 0:
            return 1 / self.solvePow(x, -n)
        if n % 2 == 0:
            return self.solvePow(x * x, n/2)
        else:
            return x * self.solvePow(x * x, (n-1)/2)
    
    def myPow(self, x: float, n: int) -> float:
        return self.solvePow(x, n)

#---------------------------------------------------------------------------------------------------
# 4097. Minimum Value of Merged Integers©leetcode - Given an even-length array nums:
            # • Pair and concatenate adjacent elements (e.g., nums[i] + nums[i+1] for even i).
            # • Return the minimum value among all merged integers.

def minimumValueOfMergedIntegers():
    nums = [23,55,42,21]
    stored = []
    i = 0
    while i < len(nums):
        stored.append(str(nums[i]) + str(nums[i + 1]))
        i += 2

    stored = [int(x) for x in stored]
    print(stored)

#---------------------------------------------------------------------------------------------------
# 453. Minimum Moves to Equal Array Elements - Given an integer array nums of size n, 
                            # return the minimum number of moves required to make all array elements equal.
                            # In one move, you can increment n - 1 elements of the array by 1.
def minMoves(self, nums: list[int]) -> int:
    nums = [-7, -5, -2, -1, 2, 10, 17]      # [-2, -1, 2], can increment all except the val we are 
    # nums = [-1, 0, 1]                                   # trying to converge all the other elements into

    minimum = min(nums)

    ans = 0                                 # Just Converge all into the minimum
    maps = {}
    for i, num in enumerate(nums):
        diff = minimum - num
        maps[i] = diff

    for vals in maps.values():
        ans += abs(vals)

    print(maps)
    print(ans)

#---------------------------------------------------------------------------------------------------
# 504. Base 7 - Given an integer num, return a string of its base 7 representation.

def convertToBase7(self, num: int) -> str:
    if num == 0:
        return "0"

    ans = deque()
    quotent = abs(num)
    while quotent != 0:
        rem = quotent % 7
        quotent = quotent // 7
        ans.appendleft(rem)

    result = int("".join(map(str, ans)))
    if num < 0:
        return (-result)
    else:
        return (result)

#---------------------------------------------------------------------------------------------------
# 462. Minimum Moves to Equal Array Elements II - Given an integer array nums of size n, 
                       # return the minimum number of moves required to make all array elements equal.
                        # In one move, you can increment or decrement an element of the array by 1.
class Solution:
    def minMoves2(self, nums: list[int]) -> int:
        nums.sort()
        minimum = min(nums)                     # nums = [1,2,3],  Output: 2 | [1,2,3]  =>  [2,2,3]  =>  [2,2,2]
        mid = len(nums) // 2
        maps = {}

        for i in range(len(nums)):
            diff = abs(nums[mid] - nums[i])
            maps[i] = diff

        res = 0
        for val in maps.values():
            res += val
        return res

#---------------------------------------------------------------------------------------------------
# 3736. Minimum Moves to Equal Array Elements III -In one move, you may increase the value of any single element 
# nums[i] by 1. - Return the minimum total number of moves required so that all elements in nums become equal.

class Solution:
    def minMoves(self, nums: List[int]) -> int:
        maximum = max(nums)
        maps = {}
        for i in range(len(nums)):
            diff = abs(maximum - nums[i])
            maps[i] = diff
        ans = 0
        for val in maps.values():
            ans += val
        return ans

#---------------------------------------------------------------------------------------------------
# 1979. Find Greatest Common Divisor of Array - Given an integer array nums, return the GCD of the smallest number 
     # and largest number in nums.The GCD of two numbers is the largest positive integer that evenly divides both numbers.

def findGCD(self, nums: list[int]) -> int:
    nums = [3,3]

    smallest = min(nums)
    largest = max(nums)

    factors_of_smallest = []
    for i in range(2, smallest + 1):
        if smallest % i == 0:
            factors_of_smallest.append(i)

    factors_of_smallest = factors_of_smallest[::-1]
    # print(factors_of_smallest)

    for j in range(len(factors_of_smallest)):
        if largest % factors_of_smallest[j] == 0:
            print(f"there we go, gcd is : {factors_of_smallest[j]}")
            return factors_of_smallest[j]
    return 1

#---------------------------------------------------------------------------------------------------
# 1081. Smallest Subsequence of Distinct Characters - Given a string s, return the lexicographically smallest 
                               # subsequence of s that contains all the distinct characters of s exactly once.
                               # s = "cbacdcbc" |  Output: "acdb"
class Solution:
    def smallestSubsequence(self, s: str) -> str:         #  Time - O(N) | Space - O(1)
        maps = {char: i for i, char in enumerate(s)}
        stack = []      # We use total 3 data structures here | hashmap - for recording the last appearance of each char
        seen = set()    # Stack - To perform Monotonic Stack Operation(stack chars in lexiographically Desc. order always)
                        # Set() - To keep Track of whats actually is in the stack
        for i, char in enumerate(s):
            if char in seen:
                continue
            while stack and stack[-1] > char and maps[stack[-1]] > i:
                removed_num = stack.pop()      
                seen.remove(removed_num)        # maps[stack[-1]] > i <- if the elmt at the top of the stack 
            stack.append(char)                                         # arrives later in the string Again or not
            seen.add(char)
        return "".join(char for char in stack)

#---------------------------------------------------------------------------------------------------
# 1291. Sequential Digits - An integer has sequential digits if and only if each digit in the number 
#       is one more than the previous digit. Return a sorted list of all the integers in the range [low, high] 
#                                                                       inclusive that have sequential digits.
def rec(index, arr:list):
    if index == 0:
        arr[index] = str(int(arr[index]) + 1)
    if index < len(arr):                                # low = 1000, high = 13000
        if index > 0:                                   # Output: [1234,2345,3456,4567,5678,6789,12345]    
            arr[index] = str(int(arr[index - 1]) + 1)
        return rec(index + 1, arr)
    return arr

if __name__ == "__main__":
    low, high = 1000, 13000
    start_len = len(str(low))
    curr_arr = [str(i + 1) for i in range(start_len)]

    result = []
    while True:
        curr = int("".join(curr_arr))
        if curr > high:
            break
        if curr >= low:
            result.append(curr)
        if curr_arr[-1] == 9:
            start_len += 1
            curr_arr = [str(i + 1) for i in range(start_len)]
        else:
            rec(0, curr_arr)

    # print(result)

#---------------------------------------------------------------------------------------------------
# 1331. Rank Transform of an Array - Dense Ranking - *** Very Very important code altogether ***
                    # Given an array of integers arr, replace each element with its rank.
class Solution:
    def arrayRankTransform(self, arr: list[int]) -> list[int]:
        temp = sorted(list(set(arr)))                     # Example 1:  arr = [40,10,20,30]  |  Output: [4,1,2,3]
        rank_map = {val:rank for rank, val in enumerate(temp, start=1)}
        rank_arr = [rank_map[num] for num in arr]         # Example 2:  arr = [100, 100, 1, 100]  |  Output: [1,1,2,1]  
        return(rank_arr)

# sol = Solution()
# print(sol.arrayRankTransform([40,10,20,30]))

#---------------------------------------------------------------------------------------------------
# 1260. Shift 2D Grid - Given a 2D grid of size m x n and an integer k. You need to shift the grid k times

class Solution:
    def shiftGrid(self, grid: list[list[int]], k: int) -> list[list[int]]:
        grid = [[1],[2],[3],[4],[7],[6],[5]]                # [[3,8,1,9],      ->     [[12,0,21,13],
        k = 4                                               # [19,7,2,5],      ->       [3,8,1,9],
                                                            # [4,6,11,10],     ->       [19,7,2,5],
        n, m = len(grid), len(grid[0])                      # [12,0,21,13]]    ->       [4,6,11,10]]
        total = n * m                                                       # k = 4
        res = [[0 for _ in range(m)] for _ in range(n)]
        for row in range(n):
            for col in range(m):
                new_1d_index = (((row * m) + col) + k) % total   # Total = (m * n) / We use this mod opr. to handle 
                # Jodi 1D array te Shift kori Tahole ki hobe     # out of bound cases, to wrap to the next available column
                # To find the index in the 1D array we'll use the formula
                # R (current row) * N (totql no. of columns) + C (current column)
                # New index in 1D = {(R * N) + C } + k(given)

                new_row = new_1d_index // m              # 1D arr index to 2D grid[row][col] ->
                new_column = new_1d_index % m                           # row num = Position in 1D arr // N<-(total n o. of columns)
                res[new_row][new_column] = grid[row][col]               # col num = position in 1D arr % N<-(total n o. of columns) 

        print(res)

#---------------------------------------------------------------------------------------------------
# 830. Positions of Large Groups - In a string s of lowercase letters, Some letters form consecutive 
            # groups of the same character. Example - s = "abbxxxxzyy" has the groups "a", "bb", "xxxx", "z", and "yy"
                       #  A group is considered large if it has 3 or more characters. A group is identified by 
class Solution:        # an interval [start, end], start and end denote the start and end indices (inclusive) of the group.
    def largeGroupPositions(self, s: str) -> list[list[int]]:
        i = 0
        res = []                       # Return the intervals of every large group
        while i + 2 < len(s):
            if s[i] == s[i + 1] == s[i + 2]:
                start = i
                end = i + 2
                if i + 3 < len(s):
                    for j in range(i + 3, len(s)):
                        if s[i] == s[j]:
                            end += 1
                        else:
                            break
                res.append([start, end])
                i = end + 1
            else:
                i += 1
        return res

# sol = Solution()
# print(sol.largeGroupPositions("aabbbbcccccttuuuv"))

#---------------------------------------------------------------------------------------------------
# 1267. Count Servers that Communicate - given a map of a server center, represented as a m * n integer matrix grid, 
# where 1 = server and 0 = no server. Two servers can communicate if they are on the same row or on the same column.
                # Return the number of servers that communicate with any other server.
class Solution:
    def countServers(self, grid: list[list[int]]) -> int:
        n, m = len(grid), len(grid[0])
        row_totals = [0] * n                       # [[1,1,1,0],
        column_totals = [0] * m                    #  [0,0,1,0],     O/P - 4 (multiple servers converging in one server
        count = 0                                  #  [0,0,1,0],                only get to count Once)
        for i in range(n):                         #  [0,0,0,1]]
            for j in range(m):
                if grid[i][j] == 1:
                    row_totals[i] += 1
                    column_totals[j] += 1

        for i in range(n):
            for j in range(m):
                if grid[i][j] == 1:
                    if row_totals[i] > 1 or column_totals[j] > 1:
                        count += 1

        print(row_totals, column_totals)
        return count

# sol = Solution()
# print(sol.countServers([[1,1,1,0],[0,0,1,0],[0,0,1,0],[0,0,0,1]]))

#---------------------------------------------------------------------------------------------------
# 4106. Find Mismatched Segments Between Two Strings - given two strings s1 and s2 of the same length.
          # A mismatched segment is contiguous range of indices where the characters of s1 and s2 differ at every index.
                    #  Return a 2D array containing [sub1, sub2] for each mismatched segment

def findMismatchedSegments(self, s1: str, s2: str) -> list[list[str]]:
    s1 = "abrakadabbra"
    s2 = "abacusababcu"
    res = []
    maps = {}                   # Input: s1 = "action", s2 = "nation"
                                # Output: [["ac","na"]]
    start = end = 0
    for i in range(len(s1)):
        if s1[i] != s2[i]:
            maps[i] = s1[i]

    indexes = []
    for index in maps.keys():
        indexes.append(index)
    print(indexes)

    res = []
    if indexes != None:
        start = prev = indexes[0]
        for i in range(1, len(indexes)):
            curr = indexes[i]
            if curr == prev + 1:
                prev = curr
            else:
                res.append([s1[start:prev + 1], s2[start:prev + 1]])
                start = curr
                prev = curr
        res.append([s1[start:prev + 1], s2[start:prev + 1]])
    print("Result:", res)

#---------------------------------------------------------------------------------------------------
# 4107. Count Valid Suffix Sorts I - given two integer arrays nums and target, both of length n.
                # For each index i, consider sorting the suffix nums[i..n - 1] of the original array in non-increasing order
class Solution:
    def countSuffix(self, nums: list[int], target: list[int]) -> int:
        nums = [7,6,8]
        target = [8, 6, 7]                 # Input: nums = [1,5,6,4,6], target = [1,5,6,6,4]
        res = []                           # Output: 2

        n = len(nums)
        prefix = []                       # Our Code Generates - all the suffix reorderd arrays  for the given nums, amd 
        suffix = []                # [[6, 6, 5, 4, 1], [1, 6, 6, 5, 4], [1, 5, 6, 6, 4], [1, 5, 6, 6, 4], [1, 5, 6, 4, 6]]
        for i in range(n):                # Count the number of matched nums == Target , op - 2
            prefix = nums[0:i]            
            suffix = nums[i:n]
            suffix_2 = sorted(suffix, reverse=True)
            res.append(prefix + suffix_2)
        print(res)

        count = 0
        for arr in res:
            if arr == target:
                count += 1
        print(count)

#---------------------------------------------------------------------------------------------------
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
# 867. Transpose Matrix - Given a 2D integer array matrix, return the transpose of matrix.
                      # The transpose of a matrix is the matrix flipped over its main diagonal, switching the matrix's row and column indices.

class Solution:                # Time -> 0(R x C), Space -> O(R x C)
    def transpose(self, matrix: list[list[int]]) -> list[list[int]]:
        row, column = len(matrix), len(matrix[0])
        Transposed = [[0 for _ in range(row)]for _ in range(column)]
        for i in range(row):
            for j in range(column):
                Transposed[j][i] = matrix[i][j]
        return Transposed

#---------------------------------------------------------------------------------------------------
# 3693. Climbing Stairs II - climbing a staircase with n + 1 steps, numbered from 0 to n. given a 1-indexed 
                           # integer array costs of length n, where costs[i] is the cost of step i.
                           # From step i, you can jump only to step i + 1, i + 2, or i + 3
                           # The cost of jumping from step i to step j is defined as: costs[j] + (j - i)2
                           # start from step 0 with cost = 0. Return the minimum total cost to reach step n.
class Solution:
    def climbStairs_Tabulation(self, n: int, costs: List[int]) -> int:     # Time -> O(N), Space -> O(N)
        dp = [-1] * (n + 1)                                                # Tabulation Soln.
        dp[n] = 0
        for i in range(n - 1, -1, -1):      
            cost = float('inf')
            j = i + 1
            if j <= n:                                  # Jump of 1 Step
                cost = (costs[j - 1] + (j - i) * (j - i)) + dp[j]
            j = i + 2
            if j <= n:                                  # Jump of 2 Step
                cost = min(cost, (costs[j - 1] + (j - i) * (j - i)) + dp[j])
            j = i + 3
            if j <= n:                                  # Jump of 3 Step
                cost = min(cost, (costs[j - 1] + (j - i) * (j - i)) + dp[j])

            dp[i] = cost
        return dp[0] 


    def rec_CS_II(self, i, n, dp, costs):                                  # Time -> O(N), Space -> O(N)
        if i == n:                      #   _____________________________  # Memoization Soln.
            return 0                    #   |   |   |   |   |   |   |   |
        if dp[i] != -1:                 #   ````````````````````````````
            return dp[i]                              #  <---------------               
        cost = float('-inf')            # Traversing from back to the front Top Down DP
        j = i + 1
        if j <= n:                                  # Jump of 1 Step
            cost = (costs[j - 1] + ((j - i) ** 2)) + self.rec_CS_II(j, n, dp, costs)
        j = i + 2
        if j <= n:                                  # Jump of 2 Step
            cost = min(cost, (costs[j - 1] + ((j - i) ** 2)) + self.rec_CS_II(j, n, dp, costs))
        j = i + 3
        if j <= n:                                  # Jump of 3 Step
            cost = min(cost, (costs[j - 1] + ((j - i) ** 2)) + self.rec_CS_II(j, n, dp, costs))

        dp[i] = cost
        return dp[i]

    def climbStairs(self, n: int, costs: List[int]) -> int:
        dp = [-1] * n
        return self.rec_CS_II(0, n, dp, costs)

# --------------------------------------------------------------------------------------------------
# 203. Remove Linked List Elements - Given the head of a linked list and an integer val, remove all the nodes 
                               #   of the linked list that has Node.val == val, and return the new head.

def removeElements(self, head: ListNode | None, val: int) -> ListNode | None:
    temp = head
    dummy = ListNode()
    dummy.next = head          #   head = [1,2,6,3,4,5,6], val = 6 Output: [1,2,3,4,5]
    prev = dummy
    while temp:
        if temp.val == val:
            prev.next = temp.next
            temp = temp.next
        else:
            prev = temp
            temp = temp.next
    return dummy.next

# ---------------------------------------------------------------------------------------------------
# 171. Excel Sheet Column Number - Given a string columnTitle that represents the column title as appears in an Excel sheet, 
     # return its corresponding column number. 1 <= columnTitle.length <= 7, columnTitle consists only of uppercase English letters.
                    # columnTitle is in the range ["A", "FXSHRXW"].
class Solution:     # columnTitle = "AB"  Output: 28  |  Input: columnTitle = "ZY"  Output: 701
    def titleToNumber(self, columnTitle: str) -> int:
        maps = {
            "A": 1, "B": 2, "C":3, "D":4, "E":5, "F":6, "G":7, "H":8, "I":9, "J":10, "K":11, "L":12,
            "M":13, "N":14, "O":15, "P":16, "Q":17, "R":18, "S":19, "T":20, "U":21, "V":22, "W":23,
            "X":24, "Y":25, "Z":26
        }
        n = len(columnTitle)
        if n == 1:
            return maps[columnTitle]
        ans = 0
        for i in range(len(columnTitle)):
            ans += maps[columnTitle[i]] * (26 ** (n - 1))
            n -= 1
        return ans

# ---------------------------------------------------------------------------------------------------
# 3364. Minimum Positive Sum Subarray given an integer array nums and two integers l and r. Your task is to find 
        # the minimum sum of a subarray whose size is between l and r (inclusive) and whose sum is greater than 0.

class Solution:
    def minimumSumSubarray(self, nums: List[int], l: int, r: int) -> int:
        min_sum = float('inf')
                                        # Input: nums = [3, -2, 1, 4], l = 2, r = 3  |  Output: 1
        for i in range(len(nums)):      # [3, -2] sum - 1 , [1, 4] sum - 5, [3, -2, 1] sum - 2, [-2, 1, 4] sum - 3
            curr_sum = 0                # the subarray [3, -2] has a sum of 1, which is the smallest positive sum.
            for j in range(i, len(nums)):
                curr_sum += nums[j]
                if j - i + 1 >= l and j - i + 1 <= r:
                    if curr_sum > 0:
                        min_sum = min(min_sum, curr_sum)
                
        return min_sum if min_sum > 0 and min_sum != float('inf') else -1

# ---------------------------------------------------------------------------------------------------
# 2567. Minimum Score by Changing Two Elements - given an integer array nums. The low score of nums is the 
        # minimum absolute difference between any two integers.The high score of nums is the maximum absolute difference 
        # between any two integers.The score of nums is the sum of the high and low scores.
                            # Return the minimum score after changing two elements of nums.
class Solution:
    def minimizeSum(self, nums: List[int]) -> int:
        """ Since we can modify up to two elements to match any existing values,
            we can make the minimum possible difference (low score) 0, leaving only
            the maximum difference (high score) to minimize."""
        
        nums.sort()     # Sort the array in ascending order to easily access the smallest and largest elements
        n = len(nums)

        # To minimize the range (max - min), we only consider modifying elements at the extremes.
        # There are three optimal ways to remove/change two extreme elements:

        # Case 1: Change the smallest element (nums[0]) and the largest element (nums[n - 1]).
        min1 = abs(nums[n - 2] - nums[1])   # The new range is determined by the second-smallest and second-largest elements.

        # Case 2: Change the two largest elements (nums[n - 1] and nums[n - 2]).
        min2 = abs(nums[n - 3] - nums[0])   # The new range is determined by the smallest and third-largest elements.

        # Case 3: Change the two smallest elements (nums[0] and nums[1]).
        min3 = abs(nums[n - 1] - nums[2])   # The new range is determined by the third-smallest and largest elements.
        return min(min1, min2, min3)        # Return the minimum possible range among all three cases

# ---------------------------------------------------------------------------------------------------
# 703. Kth Largest Element in a Stream - Design a system to dynamically track and retrieve the Kth highest score 
#      from a continuous stream of incoming data (such as university applicant test scores) in real time.
     # Implement a KthLargest class with the following methods: 
     # KthLargest(int k, int[] nums): Initializes the tracker with a target rank k and an initial collection of scores nums.
     # int add(int val): Appends a new score val to the existing pool and returns the updated kth 
                                                    # largest score overall (including duplicates).
import heapq
class KthLargest:                   # Min Heap Approach - Tcol - O(N log k), Scol - O(k)  
    def __init__(self, k: int, nums: list[int]):
        self.nums = nums
        self.k = k
        self.data = []
        heapq.heapify(self.data)
        for i in range(len(self.nums)):
            heapq.heappush(self.data, self.nums[i])

    def add(self, val: int) -> int:
        heapq.heappush(self.data, val)
        while len(self.data) > self.k:
            heapq.heappop(self.data)
            
        return self.data[0]

# ---------------------------------------------------------------------------------------------------
# 215. Kth Largest Element in an Array - Given an integer array nums and an integer k, return the kth largest element in the array.
     # Note that it is the kth largest element in the sorted order, not the kth distinct element.

class Solution:     # Brute Force Approach - Tcol - O(N Log N), Scol - O(N)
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

                    # Optimal Approach For Interviews, Implementation using Quick Select Algo
class Solution:                          # Tcol - O(N*N) <- Worst Case, O(N) <- Avg. Case    |   Scol - O(1), In place
    def partition_algorithm(self, L, R, nums):
        P = nums[L]
        i, j = L + 1, R
        while i <= j:
            if nums[i] < P and nums[j] > P:
                nums[i], nums[j] = nums[j], nums[i]
                i += 1
                j -= 1
            if nums[i] >= P:
                i += 1
            if nums[j] <= P:
                j -= 1
        nums[L], nums[j] = nums[j], nums[L]
        return j
    def findKthLargest(self, nums: list[int], k: int) -> int:
        N = len(nums)
        L = 0
        R = N - 1
        pivotIndex = 0
        while True:
            pivotIndex = self.partition_algorithm(L, R, nums)
            if pivotIndex == (k - 1):      # Cause its a 1 indexed array
                break  
            elif pivotIndex >= (k - 1):
                R = pivotIndex - 1  # Searching left side of the current pivot
            else:
                L = pivotIndex + 1  # Searching right side of the current pivot   

        return nums[pivotIndex]

# -----------------------------------------------------------------------------------------------------------
# 2124. Check if All A's Appears Before All B's - Given a string s consisting of only the characters 'a' and 'b', 
        # return true if every 'a' appears before every 'b' in the string. Otherwise, return false.
            
class Solution:     # Examples ->  s = "aaabbb"  |  O/p: true ;  s = "abab"  |  O/p: false  ;  s = "bbb"  |  O/p: true
    def checkString(self, s: str) -> bool:
        break_point = 0
        for i in range(len(s) - 1, -1, -1):
            if s[i] == "a":
                break_point = i
                break
        if break_point == 0:
            return True
        for i in range(break_point + 1):
            if s[i] == "b":
                return False
        return True

# -----------------------------------------------------------------------------------------------------------
# 4120. Count Dominant Elements - Given an integer array nums, return the count of dominant elements—elements 
    # that are greater than or equal to the average of their existing immediate neighbors (nums[i - 1] and nums[i + 1]). 
                    # A single element with no neighbors is considered dominant.
class Solution:
    def countDominantElements(self, nums: list[int]) -> int:
        N = len(nums)
        count = 0 
        for i in range(N):
            if (i - 1) > -1:
                if (i + 1) < N:
                    if ((nums[i - 1] + nums[i + 1]) / 2) <= nums[i]:
                        count += 1
                else:
                    if nums[i] >= nums[i - 1]:
                        count += 1
            elif (i + 1) < N:
                if nums[i] >= nums[i + 1]:
                    count += 1
            else:
                count += 1
        return count

# -----------------------------------------------------------------------------------------------------------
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
#  1352 : Product of the Last K Numbers - Design a data structure ProductOfNumbers() to track a stream of integers 
        # and query the product of the last $k$ elements in O(1) time.
        # ProductOfNumbers() — Initializes an empty stream.     |   add(num: int) -> None — Appends num to the stream.
        # getProduct(k: int) -> int — Returns the product of the last `K` integers 
                        # Assumes stream length >= k and product fits in 32-bit int.
class ProductOfNumbers:     # Time - O(1), Space - O(N)
    MOD = 10**4 * 4
    def __init__(self):
        self.pref = [1]

    def add(self, num: int) -> None:
        if num == 0:
            self.pref = [1]         # Reset prefix products because any product spanning this 0 will be 0
        else:
            self.pref.append(self.pref[-1] * num)

    def getProduct(self, k: int) -> int:
        if k >= len(self.pref):     # If k is at least the length of valid non-zero products, a 0 was included
            return 0
        else:
            return self.pref[-1] // self.pref[-1 - k]   # Product of last k is givem by = pref[-1] // pref[-1 - k]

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
# 3360. Stone Removal Game - Alice and Bob take turns removing stones from a pile of size n, with Alice going first. 
        # Alice removes 10 stones on turn 1, and each subsequent move removes 1 fewer stone than the previous turn. 
        # The first player unable to make a move loses. Return true if Alice wins, or false otherwise.

class Solution:                             # Time - O(N), Space - O(1)
    def canAliceWin(self, n: int) -> bool:
        pile = n - 10
        if pile < 0:
            return False
        if pile == 0:
            return True
        Flag = False        #Bob's Turn
        prev = 10
        while pile > 0:
            curr = prev - 1
            if curr <= pile:
                if Flag:
                    prev = curr
                    pile -= curr
                    Flag = False
                else:
                    prev = curr
                    pile -= curr
                    Flag = True
            else:
                return not Flag
        return not Flag

# -----------------------------------------------------------------------------------------------------------------
# 908. Smallest Range I - gGiven an integer array nums and an integer k, you may add any integer x in [-k, k] 
                        # to each element nums[i] at most once. The score of nums is max(nums) - min(nums).
                        # Return the minimum possible score after performing these operations.

class Solution:
    def smallestRangeI(self, nums: list[int], k: int) -> int:
        if not nums:
            return 0
        low_base = min(nums)
        high_base = max(nums)

        shifted_low = low_base + k      # The lowest number you can ever produce across the whole array is minVal - k.
        shifted_high = high_base - k    # The highest number you can ever produce across the whole array is maxVal + k.

        if shifted_low >= shifted_high: # If maxVal - minVal <= 2k, the windows of minVal and maxVal overlap, 
            return 0                    # meaning there is at least one shared number T reachable by every element 
                                        # (|x - T| <= k for all x). Picking T for every element gives a spread of 0.
        return shifted_high - shifted_low

# -----------------------------------------------------------------------------------------------------------------
# 4126. Count Valid K-Distance Strings - given two integers n and k. A string s of length n consisting of 
      # lowercase English letters is valid if s[i] and s[i + k] are different for every index 0 <= i < n - k.
      # Return the number of valid strings of length n, modulo 10^9 + 7.

class Solution:
    MOD = 10 ** 9 + 7
    def countValidStrings(self, n: int, k: int) -> int:
        N = n
        op = 1
        for i in range(N):
            curr = 26 if i < k else 25
            op = (op * curr) % self.MOD

        return op

# -----------------------------------------------------------------------------------------------------------------
# 4125. Find the Mirror Exception - An integer in nums is a Mirror Exception if reversing its digits (ignoring leading zeros) 
      # produces an integer that is not in nums. Return the value of the Mirror Exception, or -1 if none exists.
      # It is guaranteed that at most one distinct value in nums is a Mirror Exception, even if it appears multiple times.

class Solution:
    def findMirrorException(self, nums: list[int]) -> int:          # [19,18,18,18,91]
        unq_nums = set(nums)                                        # [91,81,81,81,19]
        for n in unq_nums:                                          # Ans - 18
            ghorano_number = int(str(n)[::-1])
            if ghorano_number not in unq_nums:
                return n
        return -1

# -----------------------------------------------------------------------------------------------------------------
# 1357. Apply Discount Every n Orders - Design a Cashier class for a supermarket where every n-th customer gets 
      # a discount percent off their subtotal.
      # -> Cashier(n, discount, products, prices): Initializes the register with discount interval n, percentage discount, 
      # and parallel arrays of product IDs (products[i]) and prices (prices[i]).
      # -> getBill(product, amount): Returns the final bill for a purchase (product[j] IDs and amount[j] quantities), 
      # applying bill * ((100 - discount) / 100) on every n-th call (within 10^-5 tolerance).

class Cashier:
    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.customer_counter = 0          # __init__: O(P) time and O(P) space, where P : number of products (len(products)).
        self.n = n
        self.discount = discount 
        self.product_dict = {}
        for i in range(len(products)):
            self.product_dict[products[i]] = prices[i]
            
    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customer_counter += 1         # getBill: O(K) time and O(1) auxiliary space, 
        bill = 0                                    # where K is the number of items in the current order (len(product)).
        for i in range(len(product)):
            bill += self.product_dict[product[i]] * amount[i]
        if self.customer_counter % self.n == 0:
            bill = bill * ((100 - self.discount) / 100)
        return bill

# -----------------------------------------------------------------------------------------------------------------
# 2914. Minimum Number of Changes to Make Binary String Beautiful - given a binary string s having an even length.
      # A string is beautiful if it's possible to partition it into one or more substrings such that:
      #   -> Each substring has an even length.       -> Each substring contains only 1's or only 0's.
                    # You can change any character in s to 0 or 1.
                    # Return the minimum number of changes required to make the string s beautiful.
class Solution:                     
    def minChanges(self, s: str) -> int:    # Time - O(N), Space - O(1)
        no_of_changes = 0
        for i in range(len(s)):         # "11000110001101" o/p - 3  /  Ans - "11000000001111"
            if i % 2 != 0:
                if s[i - 1] != s[i]:    # Main Intuition is - Any even-length block of identical characters—say 
                    no_of_changes += 1  # length 4 ("0000") or length 6 ("111111")—can always be cut into chunks 
        return no_of_changes            # of 2 ("00|00" or "11|11|11"). Just make the chunks of len 2 indentical

# -----------------------------------------------------------------------------------------------------------------
# 263. Ugly Number - An ugly number is a positive integer which does not have a prime factor other than 2, 3, and 5.
                   # Given an integer n, return true if n is an ugly number.
                   # Time - O(N), Space - O(1)
class Solution:
    def isUgly(self, n: int) -> bool:
        if n <= 0:
            return False
        while n > 1:            # Repeated Division Beats Scanning Up to n
            if n % 2 == 0:      # Instead of stepping through millions/billions of numbers:
                print(n // 2)   # Dividing n by 2 while n % 2 == 0 shrinks n in steps of powers of 2—at most ~31 steps for a 32-bit integer.
                n = n // 2
            else:
                break
                
        while n > 1:
            if n % 3 == 0:      
                print(n // 3)   # Dividing n by 3 while n % 3 == 0 shrinks n by factors of 3—at most ~20 steps.
                n = n // 3
            else:
                break

        while n > 1:
            if n % 5 == 0:
                print(n // 5)   # Dividing n by 5 while n % 5 == 0 shrinks n by factors of 5—at most ~14 steps.
                n = n // 5
            else:
                break
        if n > 1:               # At the end, n is ugly if and only if n == 1
            return False
        else:
            return True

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
# 3884. First Matching Character From Both Ends - You are given a string s of length n consisting of lowercase 
       # English letters. Return the smallest index i such that s[i] == s[n - i - 1]. If no such index exists, return -1.

class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        reverse = s[::-1]
        N = len(s)
        for i in range(N):
            if s[i] == reverse[i]:
                return i

        return -1

# -----------------------------------------------------------------------------------------------------------------
# 3946. Maximum Number of Items From Sale I    -   Time: O(N^2 + N x budget)  | Space: O(N x budget) (dominated by dp)

class Solution:         # KnapSack Approach - intuition Comes From Items, Cost, Budget
    def solve_using_KnpSck_Recursion(self, N, items, budget, dp, free_copies, min_price):
        if N == 0:
            return budget // min_price

        if dp[N][budget] != -1:
            return dp[N][budget]
        
        take = 0
        price = items[N - 1][1]     # Price of the Current item
        if price <= budget:
            take = (1 + free_copies[N - 1] 
                      + self.solve_using_KnpSck_Recursion(N - 1, items, budget - price, dp, free_copies, min_price))
        not_take = self.solve_using_KnpSck_Recursion(N - 1, items, budget, dp, free_copies, min_price)

        dp[N][budget] = max(take, not_take)
        return dp[N][budget]

    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        free_copies = []
        min_price = float('inf')
        N = len(items)
        dp = [[-1 for _ in range(budget + 1)]for _ in range(N + 1)]

        for i in range(N):      # Storing the amount of free copies we can get if we buy item i
            min_price = min(min_price, items[i][1])     # Finding the Minimum Price of An item on the items list
            copy = 0
            for j in range(N):      # O(N^2)
                if i != j and items[j][0] % items[i][0] == 0:
                    copy += 1
            free_copies.insert(i, copy)

        return self.solve_using_KnpSck_Recursion(N, items, budget, dp, free_copies, min_price)

# -----------------------------------------------------------------------------------------------------------------
# 3561. Resulting String After Adjacent Removals - Given a lowercase English string s, repeatedly remove the 
        # leftmost adjacent pair of consecutive letters (in either order, with 'a' and 'z' wrapping around as consecutive), 
        # shifting remaining characters left until no such pairs remain. Return the final string.

class Solution:                 # Time - O(N), Space - O(N)
    def resultingString(self, s: str) -> str:
        s = "adcb"
        stack = []              # Simple Implementation Using Stack
        for char in s:
            if stack and abs(ord(stack[-1]) - ord(char)) == 1:
                stack.pop()
            elif stack and (
                (char == "a" and stack[-1] == "z") or (char == "z" and stack[-1] == "a")
            ):
                stack.pop()
            else:
                stack.append(char)

        print("this is the op:", "".join(stack))

# -----------------------------------------------------------------------------------------------------------------
# 4130. Time Needed to Receive Candy - 
# Given numAdults and numChildren, return the time (in minutes) when Bob receives a candy across two queues:
        # Queues: Adults (numAdults) and children (numChildren ahead of Bob, so numChildren + 1 total).
        # Schedule: Every 5 minutes starting at t = 0, a bag of 12 candies is distributed (1 candy per person 
        #           from the front of each queue; recipients leave).
        # Allocation: 8 candies target the children's queue and 4 target the adults' queue. Unused candies from 
        #           either queue roll over to the other queue; excess candies are discarded.
                        # Time Complexity — O(1)  |   Time Complexity — O(1)
class Solution:
    def candyDistribution(self, numAdults: int, numChildren: int) -> int:
        numChildren += 1
        timeframe = 0
        while numChildren > 0:
            numAdults -= 4
            if numAdults <= 0:
                numChildren -= -(numAdults) + 8
                numAdults = 0
            else:
                numChildren -= 8
            
            if numChildren <= 0:
                return timeframe
                
            timeframe += 5
            
        return timeframe

# -----------------------------------------------------------------------------------------------------------------
# 4131. Decrypt the Message - given a string s representing an encrypted message consisting of one or more tokens.
        # Each token consists of lowercase English letters, followed by '#' and an integer representing its encryption key. 
        # The tokens are separated by single spaces. To decrypt a token, shift each letter backward by the number of 
        # positions specified by its key. The alphabet wraps around, so shifting 'a' backward by one position produces 'z'.
        # Return the decrypted message, with the keys removed and the decrypted words in their original order, 
        # separated by single spaces.  |  Time Complexity — O(n)  | Space Complexity — O(n) {O(len(tokens))}

class Solution:
    def decryptMessage(self, s: str) -> str:
        s = "az#2 bcd#27"
        tokens = s.split()
        # print(tokens)
        result_tokens = []
        for token in tokens:
            keystr = ""
            for j in range(len(token) - 1, -1, -1):
                if token[j] == "#":
                    break
                keystr += token[j]
            key = int(keystr[::-1]) % 26

            each_decoded_token = ""
            base = ord("a")        # a : 97 (Sequence consists of lowercase english letters)
            for k in range(len(token)):
                if token[k] == "#":
                    break
                curr = token[k]

                idx = ord(curr) - base
                each_decoded_token += chr(base + ((idx - key) % 26))
            result_tokens.append(each_decoded_token)

        print(" ".join(result_tokens))

# -----------------------------------------------------------------------------------------------------------------
# 1309. Decrypt String from Alphabet to Integer Mapping - given a string s formed by digits and '#'. 
            # We want to map s to English lowercase characters as follows:
                # Characters ('a' to 'i') are represented by ('1' to '9') respectively.
                # Characters ('j' to 'z') are represented by ('10#' to '26#') respectively.
            # Return the string formed after mapping.
                    # Time - O(n)
class Solution:
    def freqAlphabets(self, s: str) -> str:
        alphabets = {
            1 : "a", 2 : "b", 3 : "c", 4 : "d", 5 : "e", 6 : "f", 7 : "g", 8 : "h", 9 : "i", 10 : "j", 11 : "k", 12 : "l",
            13 : "m", 14 : "n", 15 : "o", 16 : "p", 17 : "q", 18 : "r", 19 : "s", 20 : "t", 21 : "u", 22 : "v", 23 : "w",
            24 : "x", 25 : "y", 26 : "z"
        }
        op = ""
        i = len(s) - 1
        while i >= 0:
            if s[i] == "#":
                num = int(s[i - 2 : i])
                op += alphabets[int(num)]
                i -= 3
            else:
                num = int(s[i])
                op += alphabets[int(num)]
                i -= 1

        return op[::-1]

# -----------------------------------------------------------------------------------------------------------------
# 1539. Kth Missing Positive Number - Given an array arr of positive integers sorted in a strictly increasing order, 
        # and an integer k.Return the kth positive integer that is missing from this array.
        # 1 <= arr.length <= 1000    |    1 <= arr[i] <= 1000    |    1 <= k <= 1000

class Solution:     # Time - O(N), Space - O(N)
    def findKthPositive(self, arr: list[int], k: int) -> int:
        our_count = 0
        for i in range(1, 1001):
            if i not in arr:
                our_count += 1
            if our_count == k:
                return i        # If the number is in the range between 1 - 1000, return immediately as soon as k == our_count
        return 1000 + (k - our_count)   # If number exceeds 1000, just add the remaining elements with 1000 and return

# -----------------------------------------------------------------------------------------------------------------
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

# -----------------------------------------------------------------------------------------------------------------
# 2295. Replace Elements in an Array - given a 0-indexed array nums that consists of n distinct positive integers. 
        # Apply m operations to this array, where in the ith operation you replace the number operations[i][0] with 
        # operations[i][1]. It is guaranteed that in the ith operation:
        #                                                         operations[i][0] exists in nums.
        #                                                         operations[i][1] does not exist in nums.
                          # Return the array obtained after applying all the operations.
class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        nums_dict = {}
        for i, n in enumerate(nums):
            nums_dict[n] = i
        for i in range(len(operations)):
            num = operations[i][0]
            idx = nums_dict[num]
            nums[idx] = operations[i][1]
            del nums_dict[num]                  # remove the old key num from nums_dict
            nums_dict[operations[i][1]] = idx   # store idx under new_val
        return nums

# -----------------------------------------------------------------------------------------------------------------
# 3983. Subsequence After One Replacement - Given two strings s and t consisting of lowercase English letters.
        # You may choose at most one index in s and replace the character at that index with any lowercase English letter.
        # Return true if it is possible to make s a subsequence of t; otherwise, return false.

class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n = len(s)
        m = len(t)

        no_replacement = 0
        one_replacement = 0

        for ch in t:
            if one_replacement < n and s[one_replacement] == ch:
                one_replacement += 1
            # Using our single replacement lets s[no_rep] match this position in t
            if no_replacement < n:
                one_replacement = max(one_replacement, no_replacement + 1)
            if one_replacement == n:
                return True
            if no_replacement < n and s[no_replacement] == ch:
                no_replacement += 1
        return one_replacement == n

# -----------------------------------------------------------------------------------------------------------------
# 3732. Maximum Product of Three Elements After One Replacement - given an integer array nums.
        # You must replace exactly one element in the array with any integer value in the range [-105, 105] (inclusive).
        # After performing this single replacement, determine the maximum possible product of any three elements at 
        # distinct indices from the modified array.Return an integer denoting the maximum product achievable.

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        largest = float('-inf')
        second_largest = float('inf')
        for num in nums:                        # nums = [-5,7,0]
            if abs(num) > largest:              # Output: 3500000
                second_largest = largest   # Replacing 0 with -105 gives the array [-5, 7, -105], which has 
                largest = abs(num)         # a product (-5) * 7 * (-105) = 3500000. The maximum product is 3500000.
            elif largest >= abs(num) > second_largest:
                second_largest = abs(num)
        print(largest, second_largest)
        return (largest * second_largest) * (10**5)

# -----------------------------------------------------------------------------------------------------------------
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
# 4139. Longest Subsequence With Prime Differences I - given an integer array nums. A subsequence of nums is called 
     #  good if the difference between the indices of every pair of adjacent elements in the subsequence is a prime number.
     #  In other words, if a subsequence is [nums[i1], nums[i2], ..., nums[ik]], where i1 < i2 < ... < ik, 
     #  then ij - ij-1 must be prime for every 2 <= j <= k.A subsequence consisting of a single element is always considered good.
     #  Return the length of the longest good subsequence of nums.

class Solution:
    def is_prime(self, num):
        if num <= 1:
            return False
        i = 2
        while (i * i) <= num:
            if num % i == 0:
                return False
            i += 1
        return True
        
    def longestGoodSubsequence(self, nums: list[int]) -> int:
        if not nums:
            return 0
        if len(nums) == 1:
            return 1
            
        output = 1
        dipi = [1] * len(nums)
        for i in range(len(nums)):
            for j in range(i):
                if self.is_prime(i - j):
                    if dipi[j] + 1 > dipi[i]:
                        dipi[i] = dipi[j] + 1
            if dipi[i] > output:
                output = dipi[i]
        return output

# -----------------------------------------------------------------------------------------------------------------
# 4141. Longest Subsequence With Prime Differences II - given an integer array nums. A subsequence of nums is called 
     #  good if the absolute difference between every pair of adjacent elements in the subsequence is a prime number.
     #  In other words, if a subsequence is [nums[i1], nums[i2], ..., nums[ik]], where i1 < i2 < ... < ik, 
     #  then abs(nums[ij] - nums[ij-1]) must be prime for every 2 <= j <= k. 
     #  Return the length of the longest good subsequence of nums.

                    # Time - O(M log log M + n^2)   |   Space - 0(M + len(nums))
class Solution:
    def is_prime(self, limit):
        prime = [True] * (limit + 1)    # Sieve of Eratosthenes. It precomputes prime numbers 
        if limit >= 0:                  # so that checking whether a difference is prime takes O(1).
            prime[0] = False
        if limit >= 1:
            prime[1] = False
        
        i = 2
        while (i * i) <= limit:
            if prime[i]:
                for j in range(i * i, limit + 1, i):
                    prime[j] = False
            i += 1
        return prime
        
    def longestGoodSubsequence(self, nums: list[int]) -> int:
        if len(nums) <= 1:
            return len(nums)

        limit = max(nums) - min(nums)
        primes_in_range = self.is_prime(limit)  
        dp = [1] * len(nums)
        best = 1
        
        for i in range(len(nums)):
            for j in range(i):
                curr = abs(nums[i] - nums[j])
                if primes_in_range[curr]:   # checking whether this number is prime, in the precomputed 
                    if dp[j] + 1 > dp[i]:   # primes_in_range - Array
                        dp[i] = dp[j] + 1
            if dp[i] > best:
                best = dp[i]
        return best

# -----------------------------------------------------------------------------------------------------------------
# 1844. Replace All Digits with Characters - Replace each digit s[i] at an odd index of a 0-indexed 
#       string s (even indices = lowercase letters, odd indices = digits) with the character int(s[i]) 
#       positions after s[i - 1] (never exceeding 'z'), and return the updated string. Implement shift(c, x) yourself.

class Solution:
    def replaceDigits(self, s: str) -> str:
        s_list = list(s)
        for i in range(1, len(s_list), 2):
            step = int(s_list[i])
            pre_char = ord(s_list[i - 1])
            post_char = chr(pre_char + step)
            s_list[i] = post_char
        return "".join(s_list)

# -----------------------------------------------------------------------------------------------------------------
# 1992. Find All Groups of Farmland - Given a binary matrix land of size m x n, find all disjoint, axis-aligned 
#       rectangular components of 1s (4-directionally non-adjacent).For each rectangular component, 
#       output its bounding coordinates as [r1, c1, r2, c2], where (r1, c1) is the top-left cell and 
#       (r2, c2) is the bottom-right cell.Input: land: int[][] (m x n matrix of 0s and 1s)
#       Output: int[][] — list of [r1, c1, r2, c2] in any order ([] if no 1s exist)

class Solution:
    def dfs(self, land, i, j, r2, c2):
        if ( i < 0 or i >= len(land) or j < 0 or j >= len(land[0]) or land[i][j] == 0 ):  # 0 - Means forest
            return r2, c2 # Base Case
            
        land[i][j] = 0  # Marking the cell as Visited 
        r2 = max(r2, i)
        c2 = max(c2, j)

        r2, c2 = self.dfs(land, i + 1, j, r2, c2)
        r2, c2 = self.dfs(land, i - 1, j, r2, c2)
        r2, c2 = self.dfs(land, i, j + 1, r2, c2)
        r2, c2 = self.dfs(land, i, j - 1, r2, c2)
        return r2, c2

    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        if not land or not land[0]:
            return []

        result = []
        n = len(land)       # row
        m = len(land[0])    # column
        for i in range(n):
            for j in range(m):
                if land[i][j] == 1:
                    r1, c1 = i, j
                    r2, c2 = self.dfs(land, r1, c1, i, j)    # so that we contineously update our r2 and c2
                    result.append([i, j, r2, c2])
        return result

# -----------------------------------------------------------------------------------------------------------------
# 2088. Count Fertile Pyramids in a Land - DP ON Grids / Time - O(m * n), Space - O(m * n)

class Solution:
    def countInvertedPyramid(self, grid):
        rows, cols = len(grid), len(grid[0])
        result = 0

        for i in range(1, rows):
            for j in range(cols):
                if grid[i][j] and grid[i - 1][j]:
                    left = grid[i - 1][j - 1] if j > 0 else 0
                    right = grid[i - 1][j + 1] if j + 1 < cols else 0
                    grid[i][j] = min(left, right) + 1
                    result += grid[i][j] - 1
        return result

    def countPyramids(self, grid: list[list[int]]) -> int:
        original_grid = [row[:] for row in grid]
        inverted_grid = [row[:] for row in reversed(grid)]
        
        result = self.countInvertedPyramid(original_grid)
        result += self.countInvertedPyramid(inverted_grid)
        return result

# -----------------------------------------------------------------------------------------------------------------
# 1961. Check If String Is a Prefix of Array - Given a string s and an array of strings words, determine whether s 
      # is a prefix string of words. A string s is a prefix string of words if s can be made by concatenating the 
      # first k strings in words for some positive k no larger than words.length. Return true if s is a prefix string 
                                                                                      # of words, or false otherwise.
class Solution:
    s = "iloveleetcide"
    words = ["i", "love", "leetocde", "apples"]
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        pref = ""
        for word in words:
            pref += word
            if pref == s:
                return True
            if len(pref) > len(s):
                return False
        return False
        
# -----------------------------------------------------------------------------------------------------------------
# 2220. Minimum Bit Flips to Convert Number - A bit flip of a number x is choosing a bit in the binary 
      # representation of x and flipping it from either 0 to 1 or 1 to 0. Given two integers start and goal, 
      # return the minimum number of bit flips to convert start to goal.

class Solution:
    def count_no_of_set_bits(self, num):
        count = 0
        while num != 0:
            num = num & (num - 1)
            count += 1
        return count

    def minBitFlips(self, start: int, goal: int) -> int:
        set_bits_check = start ^ goal
        return self.count_no_of_set_bits(set_bits_check)

# ---------------------------------------------------------------------------------------------------
# 2104. Sum of Subarray Ranges - given an integer array nums. The range of a subarray of nums is the difference 
        # between the largest and smallest element in the subarray.Return the sum of all subarray ranges of nums.
        # A subarray is a contiguous non-empty sequence of elements within an array.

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

# ----------------------------------------------------------------------------------------------------------------------
# 3545. Minimum Deletions for At Most K Distinct Characters - given a string s consisting of lowercase English letters, 
        # and an integer k. Your task is to delete some (possibly none) of the characters in the string so that the number 
        # of distinct characters in the resulting string is at most k. Return the minimum number of deletions required 
                                                                                                    # to achieve this.
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        nums_map = sorted(Counter(s).values())
        our_k = len(nums_map)
        if our_k <= k:
            return 0
        
        no_of_deletions = 0
        i = 0
        while our_k > k:
            no_of_deletions += nums_map[i]
            our_k -= 1
            i += 1
        return no_of_deletions

                                    # 26 - size array, alphabet freq storing Easy Soln.
    def minDeletion(self, s: str, k: int) -> int:
        nums = [0] * 26      # Cause 26 alphabets

        for i in range(len(s)):
            nums[ord(s[i]) - ord('a')] += 1
        print(nums)

        nums.sort()
        print(nums)

        to_delete = len(nums) - k

        if k == 0:
            return sum(nums)
        if to_delete <= 0:
            return 0

        deletions = 0
        for i in range(to_delete):
            deletions += nums[i]

        return deletions

# ---------------------------------------------------------------------------------------------------
# 29. Divide Two Integers - Given two integers dividend and divisor, divide two integers without using multiplication, 
        # division, and mod operator. Return the quotient after dividing dividend by divisor.

class Solution:     
    def divide(self, dividend: int, divisor: int) -> int:       # Time - O(log n ** 2)    |    Space - O(1)
        INT_MAX = (1 << 31) - 1       #  2147483647
        INT_MIN = -(1 << 31)          # -2147483648

        if dividend == divisor:
            return 1
        sign_flag = True              # initially assuming the answer is Positive
        if (dividend < 0 and divisor >= 0):
            sign_flag = False
        elif (dividend >= 0 and divisor < 0):
            sign_flag = False

        divid = abs(dividend)
        divis = abs(divisor)
        ans = 0

        while (divid >= divis):
            count = 0
            while (divid >= (divis << count + 1)):     # (divisor << count + 1) => divisor * (2 ** (count+1))
                count += 1
            ans += 1 << count                          # 1 << count  =>  2 ** count
            divid -= divis << count
        
        if ans >= (1 << 31) and sign_flag:
            return INT_MAX
        elif ans >= (1 << 31) and (not sign_flag):
            return INT_MIN
        
        return ans if sign_flag else -ans

# ---------------------------------------------------------------------------------------------------
# 2262. Total Appeal of A String - The appeal of a string is the number of distinct characters found in the string.
#       For example, the appeal of "abbca" is 3 because it has 3 distinct characters: 'a', 'b', and 'c'.
#       Given a string s, return the total appeal of all of its substrings.
#       A substring is a contiguous sequence of characters within a string.
    
class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        appeal = 0
        last_seen_for_each_char = [-1] * 26 

        for i in range(n):
            char_idx_in_alpha_order = ord('a') - ord(s[i])
            last_seen_curr = last_seen_for_each_char[char_idx_in_alpha_order]
            appeal += (i - last_seen_curr) * (n - i)
            last_seen_for_each_char[char_idx_in_alpha_order] = i
        return appeal

# ---------------------------------------------------------------------------------------------------
# 319. Bulb Switcher - There are n bulbs that are initially off. You first turn on all the bulbs, 
#      then you turn off every second bulb. On the third round, you toggle every third bulb 
#      (turning on if it's off or turning off if it's on). For the ith round, you toggle every i bulb. 
#      For the nth round, you only toggle the last bulb. Return the number of bulbs that are on after n rounds

class Solution:
    def bulbSwitch_Brute(self, n: int) -> int:   
        n = 13
        array = [0] * (n + 1)

        for i in range(1, n + 1):
            for j in range(i, n + 1, i):
                array[j] = 1 - array[j]

        return sum(array)

                # Each bulb starts off (0), so after all rounds, a bulb is on (1) if and only if it was 
                # toggled an odd number of times. Factors come in pairs (a, b) where a * b = k
                # For 12: (1, 12), (2, 6), (3, 4)$ → 6 divisors (even) → ends off.
                # For  9: (1, 9) , (3, 3) → 3 divisors (odd) → ends on.
    def bulbSwitch_Optimal(self, n: int) -> int:
        return math.isqrt(n)

# ---------------------------------------------------------------------------------------------------
# 225. Implement Stack using Queues - Implement a last-in-first-out (LIFO) stack using only two queues. 
#      The implemented stack should support all the functions of a normal stack (push, top, pop, and empty).
#      Implement the MyStack class:
#          void push(int x) Pushes element x to the top of the stack.
#          int pop() Removes the element on the top of the stack and returns it.
#          int top() Returns the element on the top of the stack.
#          boolean empty() Returns true if the stack is empty, false otherwise.

class MyStack:
    def __init__(self):
        self.Q = deque()

    def push(self, x: int) -> None:
        self.Q.append(x)

    def pop(self) -> int:
        if not self.Q:
            return None
        i = len(self.Q)
        while i > 1:
            front_el = self.Q.popleft()
            self.Q.append(front_el)
            i -= 1
        return self.Q.popleft()

    def top(self) -> int:
        if not self.Q:
            return None
        for _ in range(len(self.Q) - 1):
            self.Q.append(self.Q.popleft())
        res = self.Q[0]
        self.Q.append(self.Q.popleft())
        return res

    def empty(self) -> bool:
        if not self.Q:
            return True
        else:
            return False


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()

# ---------------------------------------------------------------------------------------------------















































































































































































































































































































































































































































































































































































































