#Foydalanuvchidan bitta xabar matni qabul qilinsin. Oldindan berilgan 
# taqiqlangan so'zlar ro'yxati asosida (masalan: "ahmoq", "yomon", "spam") 
# xabar tekshirilsin. Agar shu so'zlardan biri xabarda uchrasa - "Xabarda taqiqlangan
#  so'z bor" deb, aks holda "Xabar yuborildi" deb chiqarilsin.

xabar = input("Xabar kiriting: ")

taqiqlangan = ["ahmoq", "yomon", "spam"]

bor = False

for i in taqiqlangan:
    if i in xabar.lower():
        bor = True

if bor:
    print("Xabarda taqiqlangan so'z bor")
else:
    print("Xabar yuborildi")