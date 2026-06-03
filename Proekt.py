# Проект №1: «Генератор NPC для RPG»
# Заказчик: Студия разработки игр "GigaGames". Суть: Нам нужен инструмент для быстрого создания армии врагов.
# Функциональные требования:
# Программа должна уметь создавать персонажа с именем и случайным уровнем здоровья.
# Должна быть возможность нанести урон персонажу и вылечить его.
# Нужно уметь выводить «карточку героя» в красивом виде.
# Технические требования (Архитектура):
# Класс Enemy: Все данные персонажа должны быть упакованы в класс.
# Методы: Урон и лечение должны быть методами внутри класса (.take_damage() и .heal()).
# Масштабируемость: В основном цикле создай список из 5 разных монстров.
# Приемка: Если я захочу добавить 100 монстров, мне не нужно копировать твой код 100 раз.
import random


class Enemy:

    def __init__(self,name):
        self.name = name
        self.hp = random.randint(50,100)


    def damage(self,damage):
        self.hp -= damage
        print(f"{self.name}, получил {damage} урона, и у него осталось {self.hp}")

    def heal(self,heal):
        self.hp += heal
        print(f"{self.name} нашёл лекарство и восстановил себе {heal} здоровья,\nтеперь у него {self.hp} здоровья")

    def krasivay_kartochka(self):
        print(f"Названия вида врага: {self.name},\n"
              f"Здоровье врага: {self.hp}")


names = ["Демон", "Тень", "Василиск", "Тролль", "Дракон"]
army = []
for i in names:
    army.append(Enemy(i))
def print_army():
    for i in range(len(army)):
        army[i].krasivay_kartochka()
print_army()
army[2].damage(50)
army[2].heal(1)
army[3].damage(60)
army[4].damage(20)
print_army()





