def pole_trojkata(a, b, c):
    if a + b > c and a + c > b and b + c > a:
        s = (a + b + c) / 2
        return (s * (s - a) * (s - b) * (s - c)) ** 0.5
    else:
        return "Nie można utworzyć trójkąta."


try:
    a = float(input("Podaj bok a: "))
    b = float(input("Podaj bok b: "))
    c = float(input("Podaj bok c: "))

    print(pole_trojkata(a, b, c))

except ValueError:
    print("Podano błędne dane.")