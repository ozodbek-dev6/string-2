#Foydalanuvchidan email manzili qabul qilinsin. Email pastki registrga(lower case) 
# o'tkazilib, bo'sh joylardan tozalansin. Agar email tarkibida 
# "@" belgisi bo'lsa va ".com" yoki ".uz" bilan tugasa - "Email to'g'ri" deb chiqarilsin,
#  aks holda "Email noto'g'ri" deb chiqarilsin.

email = input("Email kiriting: ")

email = email.lower().strip()

if "@" in email and (email.endswith(".com") or email.endswith(".uz")):
    print("Email to'g'ri")
else:
    print("Email notog'ri")