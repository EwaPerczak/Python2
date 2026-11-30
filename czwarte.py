#zad1

# liczby = [4, 7, 2, 9]
# print(f"długość: {len(liczby)}")
# print(f"pierwszy element: {liczby[0]}")
# print(f"ostatni element: {liczby[-1]}")
# liczby[1] = 10
# print(f"lista: {liczby}")

#zad2
# liczby = []
# NC = int(input())
# for i in range(0,NC):
#     k = int(input("wpisz liczbę całkowitą: ")) 
#     liczby.append(k)

# for i in range(0,NC):
#     print(f"{liczby[i]}")

#zad3

# liczby = []
# suma = 0
# NC = int(input())
# for i in range(0,NC):
#     k = int(input("wpisz liczbę całkowitą: ")) 
#     liczby.append(k)

# for i in range(0,NC):
#     suma = suma + int(liczby[i])
# sr = suma/len(liczby)
# print(f"Suma: {suma}")
# print(f"Średnia: {sr}")

#zad4

# liczby = []
# plus = []
# NC = int(input())
# for i in range(0,NC):
#     k = int(input("wpisz liczbę całkowitą: ")) 
#     liczby.append(k)

# for i in range(0,NC):
#     if liczby[i] > 0:
#         plus.append(liczby[i])

# print(f"Dodatnie: {plus}")      
# print(f"Liczba dodatnich: {len(plus)}")     

#zad5
# liczby = []
# NC = int(input())
# for i in range(0,NC):
#     k = int(input("wpisz liczbę całkowitą: ")) 
#     liczby.append(k)

# max = liczby[0]
# for i in range(1,NC):
#     if liczby[i] > max:
#         max = liczby[i]
# print(f"Największa: {max}")            

#poczatkowe 0 daje zly wynik, poniewaz przy max = liczby[0] bierzemy pierwszą liczbę z listy, co oznacza, że w niej musi być co najmniej jedna liczba, co się nie dzieje. W wynik błędu jest prawidłowy logicznie, bo nie da się wybrać największej wartości z pustego zbioru

#zad6
# liczby = []
# NC = int(input())
# zal = 0
# sm = 0
# for i in range(0,NC):
    
#     k = int(input("wpisz wynik procentowy: ")) 
#     while k not in range (0,101):
#         print("Niepoprawny wynik")
#         k = int(input("wpisz liczbę całkowitą: ")) 

#     liczby.append(k)

# for i in range(0,NC):
#     sm = sm + liczby[i]
#     if liczby[i]>= 50:
#         zal = zal + 1
        

# print(f"Wyniki: {liczby}")    
# print(f"Średnia: {sm/len(liczby)}")
# print(f"Liczba zaliczeń : {zal}")

#zad7
liczby = []
m=0
NC = int(input())
for i in range(0,NC):
    k = int(input("wpisz liczbę całkowitą: ")) 
    liczby.append(k)
SL = int(input("Wprowadź szukaną listę: "))

for i in range(0,NC):
    if liczby[i] == SL:
        print(f"Indeks: {i}")
        m = m+1

if m == 0:
    print("nie znaleziono")