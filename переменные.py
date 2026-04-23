a = 10
print(a)


def func():
    global a
    print(a)
    b = 20
    a = a + b


func()

print(a)