
#zad1

# x1 = float(input("Wprowadź pierwszą liczbę: "))
# x2 = float(input("Wprowadź drugą liczbę: "))
# if x2 == 0:
#     print("Nie można dzielić przez zero")
# else: 
#     print(f"({x1/x2})")


#zad2
# n = int(input("Wprowadź dodatnią liczbę całkowitą n: "))
# lista = []
# suma = 0
# for i in range (1,n+1):
#     lista.append(i)
# for liczba in lista:
#     if liczba % 2 == 1:
#         suma = suma + liczba
# print(suma)        


#zad3
# suma = 0
# lista = []
# LW = 0
# x = int(input("Wprowadź liczbę całkowitą: "))
# while x > -1 or x < -1:
#     lista.append(x)
#     LW = LW +1
#     x = int(input("Wprowadź liczbę całkowitą: "))
# for liczba in lista:
#     suma = suma + liczba    
# print(f"Suma : {suma}")   
# print(f"Liczba wartości: {LW}")

#zad4
# n = int(input("Wprowadź dodatnią liczbę całkowitą: "))
# lista = []
# for i in range (0,n):
#     x = int(input("Wprowadź liczbę całkowitą: "))
#     lista.append(x)

# Low = lista[0]
# indeks = 0
# for i in range(1,n):
#     if lista[i]<Low:
#         Low = lista[i]
#         indeks = i
# print(f"Najmniejsza: {Low}") 
# print(f"Indeks: {indeks}")    
# 
#zad5
# n = int(input("Wprowadź liczbę studentów: "))   
# lista = []
# suma = 0
# NZ = 0

# for i in range(0,n):
#     W = int(input("Wprowadź wynik studenta: "))
#     while W not in range(0,101):
#         print("Niepoprawny wynik")
#         W = int(input("Wprowadź wynik studenta: "))
#     lista.append(W)    
# p = int(input("Wprowadź próg zaliczenia: "))   
# for liczba in lista: 
#     if liczba<p:
#         suma = suma + liczba
#         NZ = NZ + 1

# print(f"Wyniki: {lista}") 
# print(f"Poniżej progu: {NZ}")    
# print(f"Suma poniżej progu: {suma}")   
