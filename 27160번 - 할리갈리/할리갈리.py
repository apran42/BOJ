import sys

n = int(sys.stdin.readline())

nums = [0, 0, 0, 0]

for _ in range(n):
    s, num = sys.stdin.readline().split()

    if s[0] == 'S': 
        nums[0] += int(num)
    elif s[0] == 'B':
        nums[1] += int(num)
    elif s[0] == 'L':
        nums[2] += int(num)
    else:
        nums[3] += int(num)

if 5 in nums:
    sys.stdout.write('YES')
else:
    sys.stdout.write('NO')