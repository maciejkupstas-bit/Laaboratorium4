def potega(a, n):
    if n == 0:
        return 1
    else:
        return a * potega(a, n - 1)


a = float(input("Podaj liczbę: "))
n = int(input("Podaj wykładnik: "))

if n >= 0:
    print("Wynik:", potega(a, n))
else:
    print("Wykładnik musi być nieujemny.")