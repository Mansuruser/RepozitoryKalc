from Amallar import Amallar

class Kalkulyator:
    def __init__(self):
        self.Amallar = Amallar()
        a = float(input("1-сонни киритинг: "))
        b = float(input("2-сонни киритинг: "))

        print("Амални танланг:")
        print("+  Қўшиш")
        print("-  Айириш")
        print("*  Кўпайтириш")
        print("/  Бўлиш")

        amal = input("Амални киритинг: ")

        if amal == "+":
            natija = self.Amallar.qoshish(a, b)
        elif amal == "-":
            natija = self.Amallar.ayirish(a, b)
        elif amal == "*":
            natija = self.Amallar.kopaytirish(a, b)
        elif amal == "/":
            natija = self.Amallar.bolish(a, b)
        else:
            natija = "Нотўғри амал"

        print("Натижа:", natija)

Kalkulyator()
