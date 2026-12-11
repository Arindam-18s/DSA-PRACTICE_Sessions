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

def binary_to_decimal(binary):
    str_bin = str(binary)
    bin = [int(i) for i in str_bin]
    idx = 0
    decimal = 0
    for i in range(len(bin) - 1, -1, -1):
        decimal += bin[i] * (2 ** idx)
        idx += 1
    return decimal

def right_shift(num, k):
    return num >> 2     # 1101 -- right shifted -> 0110  | Right Shift Formula is -> for x >> k = (x // 2 ** k)

def left_shift(num, k):
    return num << k     # 1111 -- left shifted -> 11110  | Left Shift Formula is -> x << k = x * (2 ** k)
                                                # Number left shifted by k = number multipled by (2 ** k)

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