kilo=float(input("Lütfen kilonuzu sisteme giriniz: "))
boy=float(input("Lütfen boyunuzu sisteme giriniz: "))
vki=kilo/boy**2

if vki<18.5:
    print("Siz zayif birisiniz.")
elif vki>18.5 and vki<25:
    print("Sizin kilonuz normal.")
elif vki>=25 and vki<30:
    print("Siz fazla kilolu birisiniz.")
elif vki>=30:
    print("Siz obez birisiniz.")
    
    