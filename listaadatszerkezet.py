import random
# harcos varazsló listával
palya = ["H","_","V"]
i = 0
while i < len(palya):
    print(palya[i], end="")
    i += 1
print()
#Csere
eredeti0 = palya[0]
palya[0] = palya[2]
palya[2] = eredeti0

i = 0
while i < len(palya):
    print(palya[i], end="")
    i += 1
print()

'''veletlen'''
hPoz = random.randint(0,3)
palya[hPoz] = "H"
