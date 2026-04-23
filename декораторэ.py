
# def name_func(parametr1, parametr2, parametr3=10, parametr4=40):
#     return parametr1 + parametr2 + parametr3 + parametr4


def my_new_decorator(func_to_decorate):
    def wrapper():
        print("Я - код, который отрабатывает перед вызовом нашей функции")
        func_to_decorate()
        print("А я - код, который срабатывает после вызова нашей функции")
    return wrapper

@my_new_decorator
def func():
    print("ЭТО ОСНОВНОЙ КОД ФУНКЦИИ")


func()
