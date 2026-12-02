#Foydalanuvchidan ism va familiya alohida qabul qilinsin. Ikkalasi kichik harflarga o'tkazilib,
#  bo'sh joylarsiz birlashtirilib, login sifatida ekranga chiqarilsin.

ism = input("Ismingizni kiriting: ")
familiya = input("Familiyangizni kiriting: ")

login = ism.lower().strip() + familiya.lower().strip()

print(login)