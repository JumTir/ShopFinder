def engine(dvigatel):
    def wrapper():
        print("Устанавливаем двигатель")
        dvigatel()

    return wrapper


def bak(toplivo):
    def wrapper():
        print("Подключаем топливный бак")
        toplivo()

    return wrapper


def gps(navig):
    def wrapper():
        print("Настраиваем систему навигации")
        navig()

    return wrapper


def komand(modul):
    def wrapper():
        print("Устанавливаем командный модуль")
        modul()

    return wrapper


@engine
@bak
@gps
@komand
def gotovo():
    print("")
