import sys

input = sys.stdin.readline

line = input().strip()

if line:
    t = int(line)
    
    for _ in range(t):
        n_line = input().strip()
        if not n_line:
            continue
        n = int(n_line)
        
        cur_a, cur_b, cur_c = 0, 0, 0
        total_days = 0
        possible = True
        
        for _ in range(n):
            a, b, c, p = map(int, input().split())
            
            if not possible:
                continue

            diff_a = max(0, a - cur_a)
            diff_b = max(0, b - cur_b)
            diff_c = max(0, c - cur_c)
            
            days_needed = diff_a + diff_b + diff_c + 1
            total_days += days_needed
            
            if total_days > p:
                possible = False
            else:
                cur_a = max(cur_a, a)
                cur_b = max(cur_b, b)
                cur_c = max(cur_c, c)
        
        if possible:
            print("YES")
        else:
            print("NO")