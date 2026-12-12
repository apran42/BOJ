from itertools import combinations

def diff(a:str, b:str) -> int:
    d = 0
    for i in range(len(a)):
        if a[i] != b[i]:
            d += 1

    return d

test_case = int(input())

for _ in range(test_case):
    num = int(input())
    mbti = input().split()

    # 인원 수가 33명 이상이면 무조건 mbti가 같은 사람이 3명이상임
    if num >= 33:
        print(0)
        continue
    
    answer = 12
    for a, b, c in combinations(mbti, 3):
        answer = min(answer, (diff(a, b) + diff(b, c) + diff(a, c)))

    print(answer)