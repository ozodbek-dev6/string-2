#"Non-5000,Sut-12000,Yog'-25000" ko'rinishidagi chek matni berilgan. 
# Matn mahsulot va narxlarga ajratilib, barcha narxlar yig'indisi hisoblanib, 
# umumiy summa ekranga chiqarilsin.

chek = input("Chekdagi qiymati kiriting: ")

yigindi = 0

mahsulotlar = chek.split(",")

for i in mahsulotlar:
    narx = i.split("-")
    yigindi += int(narx[1])

print(yigindi)