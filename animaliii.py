class Animal:
    def __init__(self,name,age):
        self.is_life = True
        self.name = name
        self.age = age
        self.food = 40

    def foodik(self,amount):
        self.food += amount
        print("Животное поело")

    def sleepee(self):
        print("Животное пошло спать")
        self.food -= self.food * 0.2
        if self.food < 1:
            self.died()


    def died(self):
        self.is_life = False
        print("Животное умерло")

    def info(self):
        print(f"Имя:{self.name},возраст:{self.age},Живой или неживой:{self.is_life}",
              f"Голоден или нет: {self.food}")

class Cats(Animal):
    def __init__(self,name,age,sherst,speed):
        super().__init__(name,age)
        self.sherst = sherst
        self.laps = 4
        self.speed = speed

    def move(self):
        print(f"Кошка бежит со скоростью {self.speed} ")

animi = Cats("Стёпа", 2, "Коричневый", 3000)
animi.sleepee()
animi.foodik(1)
animi.info()
animi.sleepee()
animi.sleepee()
animi.sleepee()
animi.sleepee()
animi.info()
animi.sleepee()
animi.sleepee()
animi.sleepee()
animi.info()
animi.sleepee()
animi.sleepee()
animi.sleepee()
animi.sleepee()
animi.sleepee()
animi.sleepee()
animi.sleepee()
animi.sleepee()
animi.sleepee()
animi.sleepee()
animi.sleepee()
animi.sleepee()
animi.sleepee()
animi.sleepee()
animi.sleepee()
animi.sleepee()
animi.sleepee()
animi.sleepee()
animi.sleepee()
animi.sleepee()
animi.info()