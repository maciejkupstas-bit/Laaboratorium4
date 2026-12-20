import datetime

miesiace = ["stycznia", "lutego", "marca", "kwietnia", "maja", "czerwca",
            "lipca", "sierpnia", "września", "października", "listopada", "grudnia"]

dzis = datetime.date.today()
laboratorium = datetime.date.fromisoformat(input("Podaj datę ostatnich zajęć (RRRR-MM-DD): "))
kolokwium = datetime.date(2024, 12, 17)

print("Dzisiaj jest:", dzis.day, miesiace[dzis.month - 1], dzis.year)
print("Od ostatnich laboratoriów minęło:", (dzis - laboratorium).days, "dni")

if kolokwium >= dzis:
    print("Do kolokwium pozostało:", (kolokwium - dzis).days, "dni")
else:
    print("Od kolokwium minęło:", (dzis - kolokwium).days, "dni")