#Foydalanuvchidan bitta qiymat matn sifatida qabul qilinsin.
#  Agar kiritilgan qiymat faqat raqamlardan iborat bo'lsa, songa aylantirilib,
#  juft yoki toqligi aniqlansin. Agar raqam bo'lmasa - "Bu son emas" deb chiqarilsin.

son = input("Qiymat kiriting: ")

if son.isdigit():
    son = int(son)

    if son % 2 == 0:
        print("Juft son")
    else:
        print("Toq son")
else:
    print("Bu son emas")