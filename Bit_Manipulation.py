def decimal_to_binary(decimal):     # Tcol - O(log n)   |   Scol - O(log n)
    # binary = int(f"{decimal:b}")    # Easiest Pythonic way
    binary = ""
    sign = ""
    if decimal < 0:
        sign = "-"
    decimal = abs(decimal)

    while decimal > 0:
        binary += str(decimal % 2)
        decimal = decimal // 2

    return sign + "".join(reversed(binary))

# ---------------------------------------------------------------------------------------------------

def binary_to_decimal(binary):
    str_bin = str(binary)
    bin = [int(i) for i in str_bin]
    idx = 0
    decimal = 0
    for i in range(len(bin) - 1, -1, -1):
        decimal += bin[i] * (2 ** idx)
        idx += 1
    return decimal

# ---------------------------------------------------------------------------------------------------

def right_shift(num, k):                # Right shoft by 1 means dividing by 2, which is a bit faster
    return num >> 2     # 1101 -- right shifted -> 0110  | Right Shift Formula is -> for x >> k = (x // 2 ** k)

def left_shift(num, k):
    return num << k     # 1111 -- left shifted -> 11110  | Left Shift Formula is -> x << k = x * (2 ** k)
                                                # Number left shifted by k = number multipled by (2 ** k)

# ---------------------------------------------------------------------------------------------------

def ones_complement(number):
    # return ~number    # for signed 1's Complement, it will also flip the leading 0's into 1 | 5 = 101 -> 
                                                                                        # ...111010(-6 in 2's Complement)

    # For UnSigned 1's Complement
    if number == 0:
        return 1

    # Creating a mask of 1s matching the bit length of n (Only look at these specific bit positions and ignore everything to the left.)
    mask = (1 << number.bit_length()) - 1    # bit_length() -> no. of bits in the binary representation (5 - 101 -> 3)
        # for example 5 - 101, bitmask = 1 << 3 shifts 1 to the left 3 times, giving 1000 (which is 8).
        # Subtracting 1 gives 0111 (which is 7).      101  (5 in binary)
    return number ^ mask                         #  ^ 111  (The 3-bit mask)
                                                 #   -----
                                                 #    010  (2 in binary - every bit is flipped!)

# print(decimal_to_binary(7))
# print(binary_to_decimal(1101))
# print(left_shift(13, 2))

# ---------------------------------------------------------------------------------------------------
# Swap two numbers without using a Third Variable

def swap_two_numbers():
    a = 34
    b = 72
                    # 5 ^ 5 = 0 (Xor of Same numbers is 0)
    a = a ^ b
    b = a ^ b       #  (a ^ b) ^ b => a
    a = a ^ b       #  (a ^ b) ^ a = b
    return a, b

# ---------------------------------------------------------------------------------------------------
# Given a number num and an ith index, Check if the ith bit of that number is Set or not
         # P.S. Num will be in decimal, and i will have the index of the binary representation of the number

def ith_bit_set_or_not_L(): # Using the Left Shift Operator     -    Time - O(1), Space - O(1)
    num = 13
    i = 2

    if (num & (1 << i)) != 0:
        return 1
    else:
        return 0

def ith_bit_set_or_not_R(): # Using the Right Shift Operator    -    Time - O(1), Space - O(1)
    num = 9
    i = 2

    if (1 & (num >> i)) != 0:
        return 1
    else:
        return 0

# ---------------------------------------------------------------------------------------------------
# Given a number N and an ith index, Set the ith index of the number to 1

def Set_ith_Bit():
    N = 9       # 1 0 0 1
    i = 1       # 1 0 1 1 <- Expected Output

    return (N | (1 << i))   # 1 0 0 1 || ( ... 0 0 0 0 1 << 1) -> 1 0 1 1

# ---------------------------------------------------------------------------------------------------
# Given a number N and an ith index, Clear the ith bit entirely from the Given number (if 1 to 0, if 0 it stays as is) 
#       and return the new number

def Clear_ith_Bit():
    N = 24     # 1 1 0 0 0 -> 1 0 0 0 0 
    i = 3
                                 # ~ <- Not Operator flips all the set bits to 0 and 0's to 1
    return (N & (~(1 << i)))     # (1 << i) <- this creates mask which have 1 in the ith position and others stay as 0

# ---------------------------------------------------------------------------------------------------
# Given a number N and an ith index, Toggling the ith Bit - means just flip the ith bit and return the new number

def Toggle_ith_bit():
    N = 25    # 1 1 0 0 1
    i = 1

    return (N ^ (1 << i))

# ---------------------------------------------------------------------------------------------------
# Given a number N, Remove the last Set bit , for example - 1 1 1 0 (14) -> 1 1 0 0 (12)

def remove_last_Set_bit():
    N = 40      #   1 0 1 0 0 0 -> 1 0 0 0 0 0  

    return (N & (N - 1))    # 1 0 1 0 0 0    &&    1 0 0 1 1 1   =   1 0 0 0 0 0 

# ---------------------------------------------------------------------------------------------------
# Given a number N, check if the number is power of 2 or not

def check_num_is_power_of_twoOrNot():
    N = 13

    if (N & (N - 1)) == 0:          # 32 = 1 0 0 0 0 0  &&  (32 - 1) = 0 1 1 1 1 1   => 0 0 0 0 0 0
        return f"yes, {N} is a power of 2"
    else:
        return f"No, {N} is not a power of 2"

# ---------------------------------------------------------------------------------------------------
# Given a number N, Count and Return the number of set bits in that number

def count_number_of_set_bits():
    N = 29          # 1 1 1 0 1 -> return 4

    count = 0
    while N > 1:
        # if N % 2 == 1:    <- Mathematical Answer
        #     count += 1
        # N = N // 2

        count += N & 1    # <- Bit Manipulation Answer
        N = N >> 1

    if N == 1:
        count += 1
    return count
                                        # Better Approach   |    Time - O(no. of set bits)
def count_number_of_set_bits_by_Right_bit_elemination():
    N = 32

    count = 0
    while N != 0:
        N = (N & (N - 1))
        count += 1

    return count

# ---------------------------------------------------------------------------------------------------
# 2220. Minimum Bit Flips to Convert Number - A bit flip of a number x is choosing a bit in the binary 
      # representation of x and flipping it from either 0 to 1 or 1 to 0. Given two integers start and goal, 
      # return the minimum number of bit flips to convert start to goal.
                                # Time - O(log(start ^ goal)), Space - O(1)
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
# 78. Subsets - Given an integer array nums of unique elements, return all possible subsets (the power set).
              # The solution set must not contain duplicate subsets. Return the solution in any order.
              # Time - n * 2^n      Space - 2^n * n     |    POWER SET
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

#---------------------------------------------------------------------------------------------------
# 137. Single Number II -  Given an integer array nums where every element appears three times except for one, 
            # which appears exactly once. Find the single element and return it. must implement a solution with 
            # a linear runtime complexity and use only constant extra space.

class Solution:             # Time: O(32 * n) = O(n)        |       Space - O(1)
    def singleNumber(self, nums: list[int]) -> int:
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
    
#---------------------------------------------------------------------------------------------------
# 260. Single Number III - Given an integer array nums, in which exactly two elements appear only once 
        # and all the other elements appear exactly twice. Find the two elements that appear only once. 
        # You can return the answer in any order.  must write an algorithm that runs in linear runtime complexity and uses only constant extra space.

class Solution:     # Optimal Bit Manipulation and Xor bucket Approach - Tcol - O(2N)   |   Space - O(1)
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
# 1486. XOR Operation in an Array - You are given an integer n and an integer start. Define an array nums 
      # where nums[i] = start + 2 * i (0-indexed) and n == nums.length. Return the bitwise XOR of all elements of nums

class Solution:
    def xorOperation(self, n: int, start: int) -> int:
        nums = [None] * n
        for i in range(len(nums)):
            nums[i] = start + (2 * i)
        curr_num = nums[0]
        for i in range(1, len(nums)):
            curr_num ^= nums[i]
        return curr_num
#---------------------------------------------------------------------------------------------------
# Problem - Given an integer N, find find the XoR of all numbers from 1 to N

class Solution:         # Most Intuitive Soln., But blows off python's time limit and Gives TLE
    def findXOR_from_1_to_N(self, N: int) -> int:   # Time - O(n)   |    Space - O(1)
        op = 0
        for i in range(1, N + 1):
            op ^= i
        return op
                        # Most Optimal Soln. prefix XOR trick
                        # (XOR of 0...n) repeats in a clean 4-step cycle based on n % 4 ->
                        # N = 1 -> 1          N = 5 -> 1          N = 9 -> 1
                        # N = 2 -> 3          N = 6 -> 7
                        # N = 3 -> 0          N = 7 -> 0
                        # N = 4 -> 4          N = 8 -> 8
                        # i.e.
                        # if, n % 4 == 0 -> then the xor 1 to n is N itself    
                        # if, n % 4 == 1 -> then the xor 1 to n is 1
                        # if, n % 4 == 2 -> then the xor 1 to n is n + 1        
                        # if, n % 4 == 3 -> then the xor 1 to n is 0
                        
    def findXOR_from_1_to_N_Optimal(self, N: int) -> int:
        if N % 4 == 0:       # Time - O(1)   |    Space - O(1)
            return N
        elif N % 4 == 1:
            return 1
        elif N % 4 == 2:
            return N + 1
        else:
            return 0

# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# Similar Problem - XOR of Number Range - Given two integers l and r, find the bitwise XOR of all integers in 
          # the range [l, r] (both inclusive).

class Solution:         # Most Intuitive Soln., But blows off python's time limit and Gives TLE
    def findXOR_in_range(self, l: int, r: int) -> int:   # Time - O(n)   |    Space - O(1)
        # code here
        op = 0
        while l <= r:
            op ^= l 
            l += 1
        return op

                        # Most Optimal Soln. using prefix XOR trick
    def findXOR_from_1_to_N_Optimal(self, N: int) -> int:
        if N % 4 == 0:       # Time - O(1)   |    Space - O(1)
            return N
        elif N % 4 == 1:
            return 1
        elif N % 4 == 2:
            return N + 1
        else:
            return 0 
    def findXOR_in_range_Optimal(self, l: int, r: int) -> int:   # Time - O(1)   |    Space - O(1)
        return self.findXOR_from_1_to_N_Optimal(l - 1) ^ self.findXOR_from_1_to_N_Optimal(r)

#--------------------------------------------------------------------------------------------------------------------   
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

# print(count_number_of_set_bits_by_Right_bit_elemination())

