versenyzok = []
print (f"versenyzők száma : {len(versenyzok)}")

versenyzok.append("Péter") # Bíró
print (f"versenyzők száma : {len(versenyzok)}") # 1
print (f"első versenyző : {versenyzok[0]}")

""" BEKÉREM """
#jatekos = input("1. versenyző neve: ")
#versenyzok.append(jatekos)
#jatekos = input("2. versenyő neve: ")
#versenyzok.append(jatekos)
i = 0
while i < 4:
    jatekos = input(f"{i+1}. játékos neve: ")
    versenyzok.append(jatekos)
    i += 1

"""Bejárás"""
i = 0
while i < len(versenyzok):
    print(versenyzok[i])
    i += 1
print()

print(f"bír: {versenyzok[0]}")
i = 1
while i < len(versenyzok):
    print(f"{i}. játékos: {versenyzok[i]}")
    i += 1
print()
#Index               0  1  2   3   4
jatekosokPontjai = [-1, 5, 7 , 9, 11]
jatekos = versenyzok[1]
pont = jatekosokPontjai[1]

i = 0
while i < len(jatekosokPontjai):