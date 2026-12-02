#"Aziz, Dilnoza, Sardor, Malika, Javlon" ko'rinishidagi talabalar ro'yxati berilgan.
#  Foydalanuvchidan bitta ism qabul qilinsin va shu ism ro'yxatda mavjudligi 
# (katta-kichik harflarga qaramasdan) tekshirilib, natija ekranga chiqarilsin.

talabalar = "Aziz, Dilnoza, Sardor, Malika, Javlon"

ism = input("Ism kiriting: ")

talabalar = talabalar.lower()
ism = ism.lower().strip()

if ism in talabalar:
    print("Ism ro'yxatda mavjud")
else:
    print("Ism ro'yxatda mavjud emas")