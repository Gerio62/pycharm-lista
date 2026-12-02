# index   0   1   2    3  4    5    6
adatok = [3, -5, 21, 125, 0, 22, -91]

i = 0
while i < len(adatok):
    print(adatok[i], end=" ")
    i += 1
print()

index = 0
while index < len(adatok):
    ertek=adatok[index]
    print(f"[{index}] = {ertek:>3}")
    index += 1
print()

print("össz érték:", end="")
osszeg = 0
i = 0
while i < len(adatok):
    osszeg += adatok[i]
    i += 1
print(osszeg)
