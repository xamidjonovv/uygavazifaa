class Avtomobil:
    def __init__(self, rusumi, rangi, ishlab_chiqarilgan_yili, ishlab_chiqarilgan_davlati, narxi):
        self.rusumi = rusumi
        self.rangi = rangi
        self.ishlab_chiqarilgan_yili = ishlab_chiqarilgan_yili
        self.ishlab_chiqarilgan_davlati = ishlab_chiqarilgan_davlati
        self.narxi = narxi

    def malumoti(self):
        return f"Rusumi: {self.rusumi}, rangi: {self.rangi}, yili: {self.ishlab_chiqarilgan_yili}, davlati: {self.ishlab_chiqarilgan_davlati}, narxi: {self.narxi}"


avto1 = Avtomobil("BMW M5", "qora", 2024, "Germaniya", "110000$")
avto2 = Avtomobil("BMW X7", "oq", 2023, "Germaniya", "120000$")
avto3 = Avtomobil("Mercedes-Benz G63", "kulrang", 2024, "Germaniya", "180000$")
avto4 = Avtomobil("Chevrolet Malibu 2", "qora", 2022, "O'zbekiston", "30000$")
avto5 = Avtomobil("Toyota Camry", "kumush", 2023, "Yaponiya", "40000$")

print(avto1.malumoti())
print(avto2.malumoti())
print(avto3.malumoti())
print(avto4.malumoti())
print(avto5.malumoti())