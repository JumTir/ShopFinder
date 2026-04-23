x = int(input())
y = int(input())
x0 = int(input())
y0 = int(input())
x1 = int(input())
y1 = int(input())

S0 = (abs(x0 - x)) + (abs(y0 - y))
S1 = (abs(x1 - x)) + (abs(y1 - y))
maximum = max(S0, S1)
if S0 == S1:
    print(0)
elif maximum == S0:
    print(1)
elif maximum == S1:
    print(0)


