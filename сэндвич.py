def bulka(bulochka):
    def wrapper():
        print("БУЛОЧКА")
        bulochka()
        print("БУЛОЧКА")

    return wrapper


def salat(salatik):
    def wrapper():
        print("САЛАТИК")
        salatik()
        print("САЛАТИК")

    return wrapper


def sirik(sir):
    def wrapper():
        print("СЫР")
        sir()
        print("СЫР")

    return wrapper


@bulka
@sirik
@salat
def func():
    print("котлеточка")


func()
