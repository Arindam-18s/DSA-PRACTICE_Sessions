# def rec(s, i, j):
#     if i == len(s):
#         return 0

#     if j > i:
#         return rec(s, i + 1, 0)
#     else:
#         curr = set(s[j:i + 1])
#         print(curr)
#     return len(curr) + rec(s, i, j+1)

if __name__ == "__main__":
    s = "abbca"
    n = len(s)
    appeal = 0
    last_seen_for_each_char = [-1] * 26 

    for i in range(n):
        char_idx_in_alpha_order = ord('a') - ord(s[i])
        last_seen_curr = last_seen_for_each_char[char_idx_in_alpha_order]
        appeal += (i - last_seen_curr) * (n - i)
        last_seen_for_each_char[char_idx_in_alpha_order] = i
    print(appeal)
