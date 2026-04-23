password = input()
b = ""
a = "5" + str(password)
if password.isdigit() and len(a) == 8:
    password2 = a[::-1]
    for i in range(len(password2)):
        if password2[i] == '0':
            b += "A"
        elif password2[i] == '1':
            b += "B"
        elif password2[i] == '2':
           b += "C"
        elif password2[i] == '3':
            b += "D"
        elif password2[i] == '4':
            b += "E"
        elif password2[i] == '5':
            b += "F"
        elif password2[i] == '6':
           b += "G"
        elif password2[i] == '7':
            b += "H"
        elif password2[i] == '8':
            b += "K"
        elif password2[i] == '9':
            b += "L"
else:
    print('WRONG')
print(b)
