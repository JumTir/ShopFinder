N = int(input()) 

sum = 0

while N > 0:
    d = N % 10
    N = (N - d) // 10
    sum = sum + d

print(sum) 