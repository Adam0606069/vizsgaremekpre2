# szotar={
#     "nev":"Tibi",
#     "tantargy":"matematika",
#     "jegy":"4"
# }


# for kulcs in szotar:
#     print(szotar[kulcs])


#0.Olvasd be a "data.txt" fájlt
tanulok=[]

with open("data.txt", "r", encoding="utf-8") as fin:
    fin.readline()
    for sor in fin:
        reszek=sor.strip().split(";")
        rekord={
            "nev":reszek[0],
            "tantargy":reszek[1],
            "jegy":int(reszek[2])
        }
        tanulok.append(rekord)

print(tanulok)

#2. Mennyi az osztályátlag?
osszeg=0
for tanulo in tanulok:
    osszeg+=tanulo["jegy"]

print(f"Az osztályátlag {osszeg/len(tanulok):.2f}")
#3.Mennyi Tibi átkaga?
Tibiosszeg=0
Tibi_db=0

for tanulo in tanulok:
    if tanulo["nev"] == "Tibi":
        Tibiosszeg+=tanulo["jegy"]
        Tibi_db+=1

print(f"Tibi átlaga {Tibiosszeg/Tibi_db:.2f}.")

#Mennyi a tanulók átlaga?
atlagok={}
nevek=[]

for tanulo in tanulok:
    if tanulo["nev"] not in nevek:
        nevek.append(tanulo["nev"])

for nev in tanulok:
    nev_osszeg=0
    nev_db=0
    for tanulo in tanulok:
        if nev==tanulo["nev"]:
            nev_osszeg+=tanulok["jegy"]
            nev_db+=1
    nevatlag=nev_osszeg/nev_db
    atlagok[nev]=nevatlag

print(atlagok)
#.Kinek van 5öse infóból?
#4.Kik kaptak tesiből jegyet?
#5.Sorold fel a tantárgyakat.
#6.Sorold fel a jegyeket.
#7.Jegyek összege?
#8.Jegyek átlaga?