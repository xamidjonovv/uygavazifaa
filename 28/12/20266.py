class Kitob:
    def __init__(self, nomi, muallifi):
        self.nomi = nomi
        self.muallifi = muallifi

class Oquvchi:
    def __init__(self, ism, familiya, sinfi, kitob):
        self.ism = ism
        self.familiya = familiya
        self.sinfi = sinfi
        self.kitob = kitob

    def malumoti(self):
        return f"{self.ism} {self.familiya} - {self.sinfi} sinf - Olgan kitobi: {self.kitob.nomi}"

kitob1 = Kitob("Sehrli qalam", "Xudoyberdi To'xtaboyev")
kitob2 = Kitob("Zamonamiz qahramonlari", "Muallif 2")
kitob3 = Kitob("Bahor nafasida", "Muallif 3")

oquvchi1 = Oquvchi("Ali", "Karimov", "7A", kitob1)
oquvchi2 = Oquvchi("Malika", "Saidova", "8B", kitob2)
oquvchi3 = Oquvchi("Javohir", "Abdullayev", "9A", kitob3)

print(oquvchi1.malumoti())
print(oquvchi2.malumoti())
print(oquvchi3.malumoti())