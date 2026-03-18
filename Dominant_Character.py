def dominant_character(s):
    min_len = float('inf')
    n = len(s)

    for i in range(n):
        for j in range(i+2, n+1):  
            sub = s[i:j]
            if sub.count('a') > sub.count('b') and sub.count('a') > sub.count('c'):
                min_len = min(min_len, len(sub))
                break  

    return min_len if min_len != float('inf') else -1

if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        n = int(input())
        s = input()
        print(dominant_character(s))