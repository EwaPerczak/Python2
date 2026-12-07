# zad1
# imiona = []
# punkty = []
# for i in range (0,3):
#     imie = input("Wprowadź imię: ")
#     imiona.append(imie)
#     pkt = int(input("Wprowadź liczbę punktów: "))
#     punkty.append(pkt)

# for n in range (0,3):
#     if punkty[n] in range (0,55):
#         print(f"{imiona[n]}: 2")
#     if punkty[n] in range (55,70):
#         print(f"{imiona[n]}: 3")
#     if punkty[n] in range (70,90):
#         print(f"{imiona[n]}: 4")  
#     if punkty[n] in range (90,100):
#         print(f"{imiona[n]}: 5")      
        

#zad2
# lista = []
# imiona = []
# for i in range (0,3):
#     imie = input("Wprowadź imię: ")
#     imiona.append(imie)
#     prc = int(input("Wprowadź liczbę punktów: "))
#     lista.append(prc)
# for n in range (0,3):
#     pkt = lista[n]
#     def ocena(pkt):
#         if pkt < 55:
#             return 2
#         if pkt< 70:
#             return 3
#         if pkt < 90:
#             return 4
#         return 5
#     wynik = ocena(pkt)
#     print(f"{imiona[n]} : {wynik}")

#zad3
# imiona = []
# for i in range(0,2):
#     im = input("Wprowadź imię: ")
#     imiona.append(im)
    
# for n in range(0,2):
#     imie = imiona[n]
#     def przywitaj(imie):
#         print(f"Cześć, {imie}!") 
#     przywitaj(imie)   

#zad4
# liczba = int(input("Wprowadź liczbę całkowitą: "))
# def kwadrat(liczba):
#     print(f"{liczba*liczba}")
# kwadrat(liczba)    

#zad5
# liczba = int(input("Wprowadź liczbę całkowitą: "))
# def czy_parzysta(liczba):
#     if liczba%2 == 0:
#         return True
#     return False
# if czy_parzysta(liczba) == True:
#     print("Parzysta")
# else: 
#     print("Nieparzysta")    

#zad6
# n = int(input("Wprowadź liczbę nieujemną liczbę całkowitą: "))
# lista = []

# def suma_liczby(liczby):
#     suma = 0
#     for v in range (0,n):
#         suma = suma + lista[v]
#     return suma    


# for i in range(0,n):
#     p = int(input("Wprowadź liczbę całkowitą: "))
#     lista.append(p)
# wynik = suma_liczby(lista)
# print(wynik)

        

      
