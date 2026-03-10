#1
class GymMember:
    def __init__(self, ism, yosh, phone, tarif, obuna_oylari):
        self.ism = ism
        self.yosh = yosh
        self.phone = phone
        self.tarif = tarif
        self.obuna_oylari = obuna_oylari

    @property
    def ism(self):
        return getattr(self, "_GymMember__ism")

    @ism.setter
    def ism(self, value):
        setattr(self, "_GymMember__ism", value)

    @ism.deleter
    def ism(self):
        delattr(self, "_GymMember__ism")

    @property
    def yosh(self):
        return getattr(self, "_GymMember__yosh")

    @yosh.setter
    def yosh(self, value):
        if value <= 0:
            raise ValueError("Yosh 0 dan katta bolishi kerak")
        setattr(self, "_GymMember__yosh", value)

    @yosh.deleter
    def yosh(self):
        delattr(self, "_GymMember__yosh")

    @property
    def phone(self):
        return getattr(self, "_GymMember__phone")

    @phone.setter
    def phone(self, value):
        setattr(self, "_GymMember__phone", value)

    @phone.deleter
    def phone(self):
        delattr(self, "_GymMember__phone")

    @property
    def tarif(self):
        return getattr(self, "_GymMember__tarif")

    @tarif.setter
    def tarif(self, value):
        setattr(self, "_GymMember__tarif", value)

    @tarif.deleter
    def tarif(self):
        delattr(self, "_GymMember__tarif")

    @property
    def obuna_oylari(self):
        return getattr(self, "_GymMember__obuna_oylari")

    @obuna_oylari.setter
    def obuna_oylari(self, value):
        if value <= 0:
            raise ValueError("Obuna oylar soni musbat bolishi kerak")
        setattr(self, "_GymMember__obuna_oylari", value)

    @obuna_oylari.deleter
    def obuna_oylari(self):
        delattr(self, "_GymMember__obuna_oylari")

    def extend_membership(self, months):
        if months <= 0:
            raise ValueError("Oylar musbat bolishi kerak")
        self.obuna_oylari += months

    def __str__(self):
        return f"{self.ism} ({self.yosh} yosh) - Tarif: {self.tarif}"

    def __repr__(self):
        return f"GymMember(ism={self.ism}, yosh={self.yosh})"


#2

class Product:
    def __init__(self, mahsulot_nomi, kategoriya, miqdor, narx):
        self.mahsulot_nomi = mahsulot_nomi
        self.kategoriya = kategoriya
        self.miqdor = miqdor
        self.narx = narx

    @property
    def mahsulot_nomi(self):
        return getattr(self, "_Product__mahsulot_nomi")

    @mahsulot_nomi.setter
    def mahsulot_nomi(self, value):
        setattr(self, "_Product__mahsulot_nomi", value)

    @property
    def kategoriya(self):
        return getattr(self, "_Product__kategoriya")

    @kategoriya.setter
    def kategoriya(self, value):
        setattr(self, "_Product__kategoriya", value)

    @property
    def miqdor(self):
        return getattr(self, "_Product__miqdor")

    @miqdor.setter
    def miqdor(self, value):
        if value < 0:
            raise ValueError("Miqdor manfiy bolmasligi kerak")
        setattr(self, "_Product__miqdor", value)

    @property
    def narx(self):
        return getattr(self, "_Product__narx")

    @narx.setter
    def narx(self, value):
        if value <= 0:
            raise ValueError("Narx 0 dan katta bolishi kerak")
        setattr(self, "_Product__narx", value)

    def sell(self, count):
        if count > self.miqdor:
            raise ValueError("Yetarli mahsulot yoq")
        self.miqdor -= count

    def restock(self, count):
        self.miqdor += count

    def __str__(self):
        return f"{self.mahsulot_nomi} - {self.miqdor} dona"

    def __repr__(self):
        return f"Product(nomi={self.mahsulot_nomi}, narx={self.narx})"

#3

class FoodOrder:
    def __init__(self, buyurtma_raqami, taom_nomi, soni, umumiy_narx=0):
        self.buyurtma_raqami = buyurtma_raqami
        self.taom_nomi = taom_nomi
        self.soni = soni
        self.umumiy_narx = umumiy_narx

    @property
    def buyurtma_raqami(self):
        return getattr(self, "_FoodOrder__buyurtma_raqami")

    @buyurtma_raqami.setter
    def buyurtma_raqami(self, value):
        setattr(self, "_FoodOrder__buyurtma_raqami", value)

    @property
    def taom_nomi(self):
        return getattr(self, "_FoodOrder__taom_nomi")

    @taom_nomi.setter
    def taom_nomi(self, value):
        setattr(self, "_FoodOrder__taom_nomi", value)

    @property
    def soni(self):
        return getattr(self, "_FoodOrder__soni")

    @soni.setter
    def soni(self, value):
        if value <= 0:
            raise ValueError("Soni musbat bolishi kerak")
        setattr(self, "_FoodOrder__soni", value)

    @property
    def umumiy_narx(self):
        return getattr(self, "_FoodOrder__umumiy_narx")

    @umumiy_narx.setter
    def umumiy_narx(self, value):
        if value < 0:
            raise ValueError("Umumiy narx manfiy bolmasin")
        setattr(self, "_FoodOrder__umumiy_narx", value)

    def calculate_total(self, price_per_item):
        self.umumiy_narx = self.soni * price_per_item

    def __str__(self):
        return f"Buyurtma #{self.buyurtma_raqami} - {self.taom_nomi}"

    def __repr__(self):
        return f"FoodOrder(raqam={self.buyurtma_raqami})"
