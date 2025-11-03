
def topla(asayi,bsayi):
    print(asayi,bsayi)
    global sonuc
    sonuc=asayi+bsayi

def çikarma(asayi,bsayi):
    print(asayi,bsayi)
    global sonuc
    sonuc=asayi-bsayi

def çarpma(asayi,bsayi):
    print(asayi,bsayi)
    global sonuc
    sonuc=asayi*bsayi

def bolme(asayi,bsayi):
    print(asayi,bsayi)
    global sonuc
    sonuc=asayi/bsayi



asayi=int(input("sayı 1 gir"))
bsayi=int(input("sayı 2 gir"))
print("""İŞLEM MENÜSÜ
             1-TOPLAMA
              2-ÇIKARMA
               3-ÇARPMA
                 4-BÖLME""")
islem=int(input("işlemi giriniz"))
if islem==1:
    topla(asayi,bsayi)
elif islem==2:
    çikarma(asayi,bsayi)





