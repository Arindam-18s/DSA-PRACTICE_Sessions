def rec(N):
    if N <= 0:
        return
    
    rec(N - 1)          # Head Recursion  - where the operations are done after the recursion call
    print(N)

def rec2(N):
    if N == 0:
        return
     
    print(N)
    return rec2(N - 1)  # Tail Recursion  - whern the recursion call is the final operation 


if __name__ == "__main__":
    rec2(5)