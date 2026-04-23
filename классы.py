class Eat:
    def __init__(self, name, weight, freshness, useable):
        self.name = name
        self.weight = weight
        self.freshness = freshness
        self.useable = useable

    def cook(self):
        self.useable = 1

    def eat(self):
        if self.weight >= 100:
            self.weight -= 100
        else:
            self.weight = 0
        print("я поел")

    def get_name(self):
        print(self.name)

    def get_freshness(self):
        print(self.freshness)

    def get_weight(self):
        print(self.weight)

    def set_freshness(self):
        if self.freshness < 4:
            self.freshness += 1

    def set_weight(self, w):
        self.weight += w


meat = Eat("мясо", 1000, 3, 0)
pizza = Eat("пицца", 1000, 2, 1)
food = meat

while True:
    print("Выберите еду:\n 1. мясо\n 2.пицца\nНажмите X для выхода.")
    cooking = input()
    if cooking == "1":
        food = meat
    elif cooking == "2":
        food = pizza
    elif cooking == "X" or cooking == "Х":
        break
    else:
        print("Я тебя не понял!\nВведи число от 1 до 2.")
    print(
        "Выберите желаемое действие:\n 1. приготовить еду\n 2. поесть\n 3. получить название еды\n 4. получить свежесть "
        "еды\n 5.получить вес еды\n 6. освежить еду\n 7. Докупить еды")
    choose = input()
    if choose == "1":
        food.cook()
    elif choose == "2":
        food.eat()
    elif choose == "3":
        food.get_name()
    elif choose == "4":
        food.get_freshness()
    elif choose == "7":
        print("Введите кол-во еды: ")
        weight = int(input())
        food.set_weight(weight)
    else:
        print("Я тебя не понял!\nВведи число от 1 до 7.")
print("Вы вышли с кухни!")
