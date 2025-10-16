import random

def elsofeladat():
    szam=0
    szam=int(input("Adjon meg egy kétjegyű számot: "))
    while szam <10 or szam >99:
        szam=int(input("Adjon meg egy tényleges kétjegyű számot: "))
    print("Helyes válasz!")




def masodikfeladat():
    i=0
    szamok=[]
    while i <10:
        szamok.append(random.randint(-30,5))
    i= i+1
    print("Generalt szamok:",szamok)

    db=0
    j=0
    while j<len(szamok):
        if szamok[j] <0:
            db=db +1
        j=j +1
    print("A számok között", db, "db negativ szam van!")


def harmasfeladat():
    szoveg= input("Adjon meg egy szöveget: ")
    i= len(szoveg) -1
    while i >=0:
        print(szoveg[i], end="")
        i=i -1
print("")




def negyesfeladat():
    nev=input("Adj meg egy nevet")
    nevek=[]
    while(nev!="@"):
        nev=input("Adj meg egy nevet: ")
        nevek.append(nev)
    print(f"Ennyi nevet adtal meg: {len(nevek)}")





def otodikfeladat():
    szavak=["alma","körte","szilva","szőlő"]
    i=0
    db=0
    while i < len(szavak):
        if len(szavak[i]) ==5:
            db=db +1
        i=i+1
    print("A listában", db, "darab 5 betű szó van")
