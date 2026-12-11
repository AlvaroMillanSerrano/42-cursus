def is_palindrome(substr: str) -> bool:
    return substr == substr[::-1]

def palindrome_partitioner(s: str) -> int:
    if len(s) < 2:
        return 0

    n = len(s)
    cuts = [0] * n

    for i in range(n):
        curr_min = i 
        for j in range(i + 1):
            if is_palindrome(s[j:i+1]):
                if j == 0:
                    curr_min = 0
                else:
                    curr_min = min(curr_min, cuts[j - 1] + 1)

        cuts[i] = curr_min
        
    return cuts[n - 1]


if __name__ == "__main__":
    print(palindrome_partitioner("aab"))  # Expected: 1
    print(palindrome_partitioner("aba"))  # Expected: 0
    print(palindrome_partitioner("abc"))  # Expected: 2