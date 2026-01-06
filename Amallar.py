class Amallar:
    def qoshish(self, a, b):
        return a + b

    def ayirish(self, a, b):
        return a - b

    def kopaytirish(self, a, b):
        return a * b

    def bolish(self, a, b):
        if b == 0:
            return "0 га бўлиш мумкин эмас"
        return a / b
