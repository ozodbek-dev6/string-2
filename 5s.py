#"Noutbuk - 8500000 som" ko'rinishidagi matn berilgan. 
# Matndan faqat narx qismi ajratib olinsin, songa aylantirilsin
#  va agar narx 5000000 so'mdan katta bo'lsa - "Qimmat mahsulot", aks 
# holda "Arzon mahsulot" deb chiqarilsin.

mahsulot = input("tivari kiriting: ")

narx = ""

for i in mahsulot:
    if i.isdigit():
        narx += i

narx = int(narx)

if narx > 5000000:
    print("Qimmat mahsulot")
else:
    print("Arzon mahsulot")