import sys
import bisect

input = sys.stdin.readline


n, d = map(int, input().split())
recipes = []
for _ in range(n):
    recipes.append(list(map(int, input().split())))

recipes.sort(key=lambda x: (x[0], -x[2]))

candidate_b = []
current_max_b = -1
for t, a, b in recipes:
    if b > current_max_b:
        candidate_b.append((t, b))
        current_max_b = b

total_best = 0

b_times = [x[0] for x in candidate_b]
b_scores = [x[1] for x in candidate_b]

for t_a, a_i, b_a in recipes:
    rem_time = d - t_a
    if rem_time < 0:
        continue
    
    res_score = a_i + b_a
    
    idx = bisect.bisect_right(b_times, rem_time) - 1
    if idx >= 0:
        res_score = max(res_score, a_i + b_scores[idx])
        
    if res_score > total_best:
        total_best = res_score

print(total_best)

