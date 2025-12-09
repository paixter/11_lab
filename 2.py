a = {"сфера": lambda: 4/3*3.14*int(input("radius: "))**3,
     "куб": lambda: int(input("storona: "))**3,
     "пирамида": lambda: 1/3*int(input("vblsota: "))*int(input("storona: "))**2,
     "цилиндр": lambda: 2*int(input("radius: "))*3.14*int(input("vblsota: "))}
k = input("сфера/куб/пирамида/цилиндр: ")
print(a[k]())
