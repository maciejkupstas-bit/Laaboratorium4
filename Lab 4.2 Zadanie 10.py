import random

a = int(input("Podaj początek przedziału: "))
b = int(input("Podaj koniec przedziału: "))

krotka = ()

for i in range(10):
    krotka += (random.randint(a, b),)

iloczyn = 1

for liczba in krotka:
    iloczyn *= liczba

srednia = iloczyn ** (1 / len(krotka))

print("Krotka:", krotka)
print("Średnia geometryczna:", srednia)