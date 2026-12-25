def rec(N, rev):
    if N == 0:
        return rev
    rev = (rev * 10) + (N % 10)
    return rec(N // 10, rev)

print(rec(465, 0))