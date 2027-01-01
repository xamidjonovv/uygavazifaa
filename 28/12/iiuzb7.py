class Oyin:
    def __init__(self, nomi, janri):
        self.nomi = nomi
        self.janri = janri

class Oyinchi:
    def __init__(self, ism, familiya, yoshi, oyin):
        self.ism = ism
        self.familiya = familiya
        self.yoshi = yoshi
        self.oyin = oyin

    def malumoti(self):
        return f"{self.ism} {self.familiya} - {self.yoshi} yosh - O'ynayotgan o'yini: {self.oyin.nomi} ({self.oyin.janri})"

oyin1 = Oyin("CS2", "Shooter")
oyin2 = Oyin("Minecraft", "Sandbox")
oyin3 = Oyin("FIFA 25", "Sport")

oyinchi1 = Oyinchi("Ali", "Karimov", 14, oyin1)
oyinchi2 = Oyinchi("Malika", "Saidova", 13, oyin2)
oyinchi3 = Oyinchi("Javohir", "Abdullayev", 15, oyin3)

print(oyinchi1.malumoti())
print(oyinchi2.malumoti())
print(oyinchi3.malumoti())