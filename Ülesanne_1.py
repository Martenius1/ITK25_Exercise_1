import math, random

nimi = input("Sisesta oma nimi: ")
arvud = int(input("Mitu juhuslikku arvu soovid genereerida? "))

print(f"\nTere, {nimi}!")

juhuarvud = []

for i in range(arvud):
    juhuslik_arv = random.uniform(1, 100)
    juhuarvud.append(juhuslik_arv)

print("Genereeritud arvud:", ", ".join(f"{arv}" for arv in juhuarvud))

keskmine = math.fsum(juhuarvud) / len(juhuarvud)

print(f"Nende arvude keskmine on {keskmine:.2f}")