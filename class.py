# # ЗАДАНИЕ 1 (простое):
# # Создай класс Book с полями:
# # - title (название)
# # - author (автор)
# # - pages (количество страниц)
# # Методы:
# # - info() печатает "Book(title=..., author=..., pages=...)"
# class Booksi:
#
#     def __init__(self, title,author,pages):
#         self.title = title
#         self.author = author
#         self.pages = pages
#
#     def info(self,):
#         print(f"Информация о книге = Название: {self.title}\n , Автор: {self.author}\n, Количество страниц: {self.pages}")
#
# book = Booksi("Винни-Пух","Питер Виннипухский", pages = 147)
# book.info()











# ЗАДАНИЕ 2 (чуть сложнее):
# Создай класс BankAccount:
# - owner (владелец)
# - balance (баланс, по умолчанию 0)
# Методы:
# - deposit(amount): пополнить (если amount <= 0 — не пополнять)
# - withdraw(amount): снять (если не хватает денег — отказ)
# - info(): печатает владельца и баланс




class BankAccount:

    def __init__(self,owner,balance):
        self.owner = owner
        self.balance = balance

    def deposit(self,amount):
        if amount > 0:
            self.balance += amount
            print(f"Баланс пополнен на {amount}, Итог баланса {self.balance} ")
        else:
            print("Чтобы пополнить надо баланс больше 0")

    def withdraw(self,amount):
        if amount > 0:
            self.balance -= amount
            print(f"Всего {amount}")
        else:
            print("У Вас недостаточно на балансе!")
    # def transfer(self,):

    def info(self):
        print(f"Владелец:{owner},")
    deposit(1494)
    withdraw(184)
    info()

owner = BankAccount( "Артём", 1348)

