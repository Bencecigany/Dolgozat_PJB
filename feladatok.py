import random

def elsofeladat():
    szam=0
    while szam <10 or szam >99:
        szam=int(input("Adjon meg egy kétjegyű számot: "))
        if szam <10 or szam >99:
            szam=int(input("Adjon meg egy kétjegyű számot: "))
    print("Helyes válasz!")




def masodikfeladat():
    neg=0
    cv=0
    szamok=[]
    while(cv!=10):
        szamok.append(random.randint(-30,5))
        if szamok[cv]<0:
            neg+=1
        cv+=1
    print(f"A legenált számok:  {szamok}")
    print(f"Ennyi negatív szám van: {neg}")



def harmasfeladat():
    szoveg= input("Adjon meg egy szöveget: ")
    i= len(szoveg) -1
    while i >=0:
        print(szoveg[i], end="")
        i=i -1
    print(" ")




def negyesfeladat():
    nev=input(f"Adj meg egy nevet: ")
    nevek=[]
    while(nev!="@"):
        nev=input("\nAdj meg egy nevet: ")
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
    print(szavak)
    print("A listában", db, "darab 5 betű szó van")


