import sys

n = int(sys.stdin.readline())
temp = 1
for i in range(1, n*2+1):
    print(' '*(2*n-i)+'*', end='')
    if i <= n:
        print(' '*n+'*'+' '*(i*2-1)+'*'+' '*(n-i), end='')

    else:
        print(' '*(n+(i-n)*2-1)+'*'+' '*((i-temp)*2-1)+'*'+' '*(temp//2), end='')
        temp += 2
    print()