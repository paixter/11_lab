def kub(a = 1):
    print(a**3)

def sfera(r = 1):
    print(4/3*3.14*r**3)

def celindr(h = 1, r = 1):
    print(2*r*3.14*h)

def piramida(h = 1, a = 1):
    print(1/3*h*a**2)

k = input("1 - kub, 2 - sfera, 3 - celindr, 4 - piramida: ")
if k == "1":
    kub(int(input("storona: ")))

if k == "2":
    sfera(int(input("radius: ")))

if k == "3":
    celindr(int(input("vblsota: ")), int(input("radius: ")))

if k == "4":
    piramida(int(input("vblsota: ")), int(input("storona: ")))
    
