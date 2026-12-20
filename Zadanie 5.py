def oblicz_bmi(waga, wzrost):
    return waga / wzrost ** 2


waga = float(input("Podaj wagę w kg: "))
wzrost = float(input("Podaj wzrost w metrach: "))

bmi = oblicz_bmi(waga, wzrost)
print("Twoje BMI wynosi:", round(bmi, 2))

if bmi < 18.5:
    print("Niedowaga")
elif bmi < 25:
    print("Pożądana masa ciała")
elif bmi < 30:
    print("Nadwaga")
elif bmi < 35:
    print("Otyłość I stopnia")
elif bmi < 40:
    print("Otyłość II stopnia")
else:
    print("Otyłość III stopnia")