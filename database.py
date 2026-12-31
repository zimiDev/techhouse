from datetime import datetime


class Texnika:
    def __init__(self, id, nom, narx, kat, miqdor=10, tavsif=""):
        self.id = id
        self.nom = nom
        self.narx = narx
        self.kat = kat
        self.miqdor = miqdor  # Ombordagi miqdor
        self.tavsif = tavsif


class Mijoz:
    def __init__(self, id, ism, man, tel, azl="Bronze"):
        self.id = id
        self.ism = ism
        self.man = man
        self.tel = tel
        self.azl = azl
        self.ballar = 0

    def chegirma_hisoblash(self, jami):
        """A'zolik darajasiga ko'ra chegirma hisoblash"""
        chegirma_foiz = {
            'Bronze': 0.05,  # 5%
            'Silver': 0.10,  # 10%
            'Gold': 0.15,  # 15%
            'Biznes': 0.20  # 20%
        }
        foiz = chegirma_foiz.get(self.azl, 0)
        chegirma = jami * foiz
        yakuniy = jami - chegirma
        return yakuniy, chegirma

    def ball_qoshish(self, summa):
        """Xarid uchun ball qo'shish"""
        ball_koef = {
            'Bronze': 0.01,  # 1%
            'Silver': 0.02,  # 2%
            'Gold': 0.03,  # 3%
            'Biznes': 0.05  # 5%
        }
        koef = ball_koef.get(self.azl, 0.01)
        self.ballar += int(summa * koef)


class Sotuv:
    def __init__(self, id, tex_id, tex_nom, mij_id, son, narx, san):
        self.id = id
        self.tex_id = tex_id
        self.tex_nom = tex_nom
        self.mij_id = mij_id
        self.son = son
        self.narx = narx
        self.san = san
        self.jami = narx * son


class SavatItem:
    def __init__(self, tex, son):
        self.tex = tex
        self.son = son

    def jami(self):
        return self.tex.narx * self.son


class Savat:
    def __init__(self):
        self.mah = []

    def qush(self, tex, son=1):
        """Mahsulotni savatga qo'shish"""
        if type(son) is not int or son <= 0:
            return False, "Miqdor musbat butun son bo’lishi kerak!"
        if tex.miqdor < son:
            return False, f"Omborda faqat {tex.miqdor} ta mavjud!"

        for item in self.mah:
            if item.tex.id == tex.id:
                if tex.miqdor < (item.son + son):
                    return False, f"Omborda faqat {tex.miqdor} ta mavjud!"
                item.son += son
                return True, f"{son} ta qo'shildi"

        self.mah.append(SavatItem(tex, son))
        return True, f"{son} ta savatga qo'shildi"

    def kur(self):
        return self.mah

    def tos(self):
        self.mah = []

    def jam(self):
        return sum([item.jami() for item in self.mah])

    def ochir(self, tex_id):
        for i, item in enumerate(self.mah):
            if item.tex.id == tex_id:
                del self.mah[i]
                return True
        return False

    def son_uzgart(self, tex_id, son):
        if type(son) is not int or son <= 0:
            return False, "Miqdor musbat butun son bo’lishi kerak!"
        for item in self.mah:
            if item.tex.id == tex_id:
                if item.tex.miqdor < son:
                    return False, f"Omborda faqat {item.tex.miqdor} ta mavjud!"
                item.son = son
                return True, "Miqdor o'zgartirildi"
        return False, "Mahsulot topilmadi"


class Admin:
    def __init__(self, login, parol):
        self.login = login
        self.parol = parol


class Malumot:
    def __init__(self):
        self.tex = []
        self.mij = []
        self.sot = []
        self.sav = Savat()
        self.adm = Admin("admin", "1234")
        self.dokonlar = self.dokon_manzillar()
        self.bosh_malumot()

    def dokon_manzillar(self):
        """Do'konlar manzillari"""
        return {
            "1": {
                "nom": "Tech House - Chilonzor filiali",
                "manzil": "Toshkent sh., Chilonzor tumani, Bunyodkor ko'chasi 12",
                "tel": "+998 71 200-00-01",
                "vaqt": "9:00 - 20:00 (har kun)"
            },
            "2": {
                "nom": "Tech House - Yunusobod filiali",
                "manzil": "Toshkent sh., Yunusobod tumani, Amir Temur ko'chasi 107",
                "tel": "+998 71 200-00-02",
                "vaqt": "9:00 - 21:00 (har kun)"
            },
            "3": {
                "nom": "Tech House - Sergeli filiali",
                "manzil": "Toshkent sh., Sergeli tumani, Yangi Sergeli 5",
                "tel": "+998 71 200-00-03",
                "vaqt": "10:00 - 19:00 (Dush-Shan)"
            },
            "4": {
                "nom": "Tech House - Samarqand filiali",
                "manzil": "Samarqand sh., Registon ko'chasi 25",
                "tel": "+998 66 233-00-04",
                "vaqt": "9:00 - 20:00 (har kun)"
            }
        }

    def bosh_malumot(self):
        """Boshlang'ich demo ma'lumotlar"""
        self.tex = [
            Texnika(1, "Mikser Philips HR3705", 350000, "Oshxona", 15, "Kuchli 700W mikser, 5 tezlik"),
            Texnika(2, "Pech Samsung MC28H5013AK", 2500000, "Oshxona", 8, "28L mikroto'lqinli pech"),
            Texnika(3, "Blender Bosch MMB42G0B", 450000, "Oshxona", 12, "600W blender, 1.5L idish"),
            Texnika(4, "Changyutgich LG VC53202NHTR", 1800000, "Tozalash", 10, "2000W quvvatli changyutgich"),
            Texnika(5, "Isitgich Artel ART-H2000", 650000, "Isitish", 20, "2000W elektr isitgich"),
            Texnika(6, "Konditsioner Midea MSMA-12HRDN1", 3200000, "Sovitish", 5, "Inverter konditsioner 12000 BTU"),
            Texnika(7, "Soch quritgich Xiaomi Mijia", 180000, "Parvarish", 25, "1800W professional fen"),
            Texnika(8, "Aqlli kolonka Yandex Station Mini", 850000, "Aqlli uy", 18, "Aqlli ovozli yordamchi"),
            Texnika(9, "Elektr choynagi Tefal KI240D30", 220000, "Oshxona", 30, "1.7L tez qaynatadigan choynak"),
            Texnika(10, "Dazmol Philips GC2998", 380000, "Parvarish", 14, "Bug'li dazmol 2400W"),
        ]

        self.mij = [
            Mijoz(1, "Aziz Karimov", "Toshkent, Chilonzor 12-17", "+998901234567", "Silver"),
            Mijoz(2, "Malika Toshmatova", "Samarqand, Registon ko'chasi", "+998901234568", "Bronze"),
            Mijoz(3, "Sardor Yusupov", "Toshkent, Yunusobod 5-45", "+998901234569", "Gold"),
        ]

    def tex_qush(self, nom, narx, kat, miqdor=10, tavsif=""):
        """Yangi texnika qo'shish"""
        id = max([t.id for t in self.tex], default=0) + 1
        t = Texnika(id, nom, narx, kat, miqdor, tavsif)
        self.tex.append(t)
        return t

    def tex_kur(self, kat=None):
        """Texnikalarni ko'rish (mavjud bo'lganlarini)"""
        if kat:
            return [t for t in self.tex if t.kat == kat and t.miqdor > 0]
        return [t for t in self.tex if t.miqdor > 0]

    def tex_qidir(self, nom):
        """Texnikani nom bo'yicha qidirish"""
        return [t for t in self.tex if nom.lower() in t.nom.lower() and t.miqdor > 0]

    def tex_id_topish(self, id):
        """ID bo'yicha texnika topish"""
        for t in self.tex:
            if t.id == id:
                return t
        return None

    def mij_qush(self, ism, man, tel, azl="Bronze"):
        """Yangi mijoz qo'shish"""
        id = max([m.id for m in self.mij], default=0) + 1
        m = Mijoz(id, ism, man, tel, azl)
        self.mij.append(m)
        return m

    def mij_top(self, id):
        """Mijozni topish"""
        for m in self.mij:
            if m.id == id:
                return m
        return None

    def sot_qil(self, tex_id, mij_id, son, san):
        """Texnika sotish"""
        if type(son) is not int or son <= 0:
            return False, "Miqdor musbat butun son bo’lishi kerak!"
        tex = self.tex_id_topish(tex_id)
        mij = self.mij_top(mij_id)

        if not tex or not mij:
            return False, "Texnika yoki mijoz topilmadi!"

        if tex.miqdor < son:
            return False, f"Omborda faqat {tex.miqdor} ta mavjud!"

        # Ombordagi miqdorni kamaytirish
        tex.miqdor -= son

        # Sotuv yozuvini yaratish
        sot_id = max([s.id for s in self.sot], default=0) + 1
        s = Sotuv(sot_id, tex.id, tex.nom, mij.id, son, tex.narx, san)
        self.sot.append(s)

        # Mijoz uchun ball berish
        mij.ball_qoshish(s.jami)

        return True, "Muvaffaqiyatli sotildi!"

    def savat_sot(self, mij_id, san):
        """Validate the complete cart before changing stock or sales."""
        if not self.mij_top(mij_id) or not self.sav.kur():
            return False, "Mijoz yoki savat topilmadi!"
        items = list(self.sav.kur())
        for item in items:
            stock = self.tex_id_topish(item.tex.id)
            if stock is None or type(item.son) is not int or not 0 < item.son <= stock.miqdor:
                return False, f"Mahsulot mavjud emas: {item.tex.nom}"
        for item in items:
            self.sot_qil(item.tex.id, mij_id, item.son, san)
        return True, "Buyurtma qabul qilindi"

    def xar_kur(self, mij_id):
        """Mijoz xarid tarixini ko'rish"""
        return [s for s in self.sot if s.mij_id == mij_id]

    def azl_info(self, azl):
        """A'zolik ma'lumotlari"""
        info = {
            "Bronze": "5% chegirma, 1% ball to'planadi",
            "Silver": "10% chegirma, 2% ball to'planadi, ustuvor qo'llab-quvvatlash",
            "Gold": "15% chegirma, 3% ball to'planadi, bepul yetkazish",
            "Biznes": "20% chegirma, 5% ball to'planadi, ulgurji narxlar"
        }
        return info.get(azl, "Ma'lumot topilmadi")

    def admin_tekshir(self, login, parol):
        """Admin login tekshirish"""
        return login == self.adm.login and parol == self.adm.parol

    def tex_ochir(self, id):
        """Texnikani o'chirish"""
        for i, t in enumerate(self.tex):
            if t.id == id:
                del self.tex[i]
                return True
        return False

    def tex_uzgart(self, id, nom=None, narx=None, kat=None, miqdor=None, tavsif=None):
        """Texnikani o'zgartirish"""
        for t in self.tex:
            if t.id == id:
                if nom:
                    t.nom = nom
                if narx:
                    t.narx = narx
                if kat:
                    t.kat = kat
                if miqdor is not None:
                    t.miqdor = miqdor
                if tavsif:
                    t.tavsif = tavsif
                return True
        return False

    def barcha_tex(self):
        """Barcha texnikalar"""
        return self.tex

    def barcha_mij(self):
        """Barcha mijozlar"""
        return self.mij

    def barcha_sot(self):
        """Barcha sotuvlar"""
        return self.sot

    def telefon_tekshir(self, tel):
        """Telefon raqam formatini tekshirish"""
        if not tel.startswith('+998'):
            return False
        if len(tel) != 13:
            return False
        return tel[1:].isdigit()

    def yetkazish_narx(self, azl):
        """Yetkazish narxini hisoblash"""
        if azl == "Gold" or azl == "Biznes":
            return 0  # Bepul
        return 30000  # Oddiy yetkazish narxi