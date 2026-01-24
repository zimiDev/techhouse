from database import Malumot
from datetime import datetime


def bosh_menyu():
    print("\n" + "=" * 60)
    print("TECH HOUSE - Maishiy texnika do'koni".center(60))
    print("=" * 60)
    print("1. Mahsulotlarni ko'rish")
    print("2. Mahsulot qidirish")
    print("3. Savat")
    print("4. Mijoz ro'yxatdan o'tish")
    print("5. Xarid tarixini ko'rish")
    print("6. A'zolik ma'lumotlari")
    print("7. Qo'llab-quvvatlash")
    print("8. Admin paneli")
    print("0. Chiqish")
    print("=" * 60)


def jadval_chop(tex, tavsif=False):
    """Texnikalarni jadval ko'rinishida chop etish"""
    print("\n" + "-" * 95)
    if tavsif:
        print(f"{'ID':<5} {'Nomi':<30} {'Narx':<15} {'Kategoriya':<15} {'Miqdor':<10}")
    else:
        print(f"{'ID':<5} {'Nomi':<30} {'Narx':<15} {'Kategoriya':<20}")
    print("-" * 95)
    for t in tex:
        if tavsif:
            print(f"{t.id:<5} {t.nom:<30} {t.narx:<15,} {t.kat:<15} {t.miqdor:<10}")
            if t.tavsif:
                print(f"      {t.tavsif}")
        else:
            print(f"{t.id:<5} {t.nom:<30} {t.narx:<15,} {t.kat:<20}")
    print("-" * 95)


def mah_kur(db):
    print("\n--- KATEGORIYALAR ---")
    print("1. Oshxona texnikasi")
    print("2. Tozalash uskunalari")
    print("3. Isitish qurilmalari")
    print("4. Sovitish qurilmalari")
    print("5. Parvarish qurilmalari")
    print("6. Aqlli uy texnikasi")
    print("7. Barcha mahsulotlar")

    t = input("\nKategoriya raqamini tanlang: ")

    kat_map = {
        "1": "Oshxona",
        "2": "Tozalash",
        "3": "Isitish",
        "4": "Sovitish",
        "5": "Parvarish",
        "6": "Aqlli uy"
    }

    if t == "7":
        tex = db.tex_kur()
    elif t in kat_map:
        tex = db.tex_kur(kat_map[t])
    else:
        print("Noto'g'ri tanlov!")
        return

    if not tex:
        print("\nMahsulot topilmadi!")
        return

    jadval_chop(tex, tavsif=True)

    s = input("\nSavatga qo'shmoqchimisiz? (id kiriting yoki 0-bekor qilish): ")
    if s.isdigit() and int(s) != 0:
        tid = int(s)
        t_obj = db.tex_id_topish(tid)
        if t_obj:
            try:
                son = int(input("Nechta: "))
                if son <= 0:
                    print("Noto'g'ri miqdor!")
                    return

                muvaffaq, xabar = db.sav.qush(t_obj, son)
                if muvaffaq:
                    print(f"\n[OK] {t_obj.nom} - {xabar}")
                else:
                    print(f"\n[XATO] {xabar}")
            except ValueError:
                print("Noto'g'ri miqdor kiritdingiz!")
        else:
            print("Mahsulot topilmadi!")


def qidir(db):
    nom = input("\nMahsulot nomini kiriting: ")
    tex = db.tex_qidir(nom)

    if not tex:
        print("\nMahsulot topilmadi!")
        return

    jadval_chop(tex, tavsif=True)

    s = input("\nSavatga qo'shmoqchimisiz? (id kiriting yoki 0-bekor qilish): ")
    if s.isdigit() and int(s) != 0:
        tid = int(s)
        t_obj = db.tex_id_topish(tid)
        if t_obj:
            try:
                son = int(input("Nechta: "))
                if son <= 0:
                    print("Noto'g'ri miqdor!")
                    return

                muvaffaq, xabar = db.sav.qush(t_obj, son)
                if muvaffaq:
                    print(f"\n[OK] {t_obj.nom} - {xabar}")
                else:
                    print(f"\n[XATO] {xabar}")
            except ValueError:
                print("Noto'g'ri miqdor kiritdingiz!")
        else:
            print("Mahsulot topilmadi!")


def savat_kur(db):
    mah = db.sav.kur()

    if not mah:
        print("\nSavat bo'sh!")
        return

    print("\n--- SAVAT ---")
    print("-" * 85)
    print(f"{'ID':<5} {'Nomi':<30} {'Narx':<15} {'Soni':<10} {'Jami':<15}")
    print("-" * 85)
    for item in mah:
        print(f"{item.tex.id:<5} {item.tex.nom:<30} {item.tex.narx:<15,} {item.son:<10} {item.jami():<15,}")
    print("-" * 85)
    print(f"{'JAMI:':<60} {db.sav.jam():<15,}")
    print("-" * 85)

    print("\n1. Buyurtma berish")
    print("2. Mahsulot sonini o'zgartirish")
    print("3. Mahsulotni o'chirish")
    print("4. Savatni tozalash")
    print("0. Orqaga")

    t = input("\nTanlang: ")

    if t == "1":
        buyurtma(db)
    elif t == "2":
        son_uzgart(db)
    elif t == "3":
        mah_ochir(db)
    elif t == "4":
        db.sav.tos()
        print("\n[OK] Savat tozalandi!")


def son_uzgart(db):
    try:
        tid = int(input("\nMahsulot ID: "))
        son = int(input("Yangi soni: "))
        if son <= 0:
            print("Noto'g'ri miqdor!")
            return

        muvaffaq, xabar = db.sav.son_uzgart(tid, son)
        if muvaffaq:
            print(f"\n[OK] {xabar}")
        else:
            print(f"\n[XATO] {xabar}")
    except ValueError:
        print("Noto'g'ri ma'lumot!")


def mah_ochir(db):
    try:
        tid = int(input("\nO'chirish uchun mahsulot ID: "))
        if db.sav.ochir(tid):
            print("\n[OK] Mahsulot savatdan o'chirildi!")
        else:
            print("\n[XATO] Mahsulot topilmadi!")
    except ValueError:
        print("Noto'g'ri ID!")


def buyurtma(db):
    if not db.sav.kur():
        print("\nSavat bo'sh!")
        return

    print("\n--- BUYURTMA BERISH ---")
    mid = input("Mijoz ID ni kiriting: ")

    if not mid.isdigit():
        print("Noto'g'ri ID!")
        return

    m = db.mij_top(int(mid))
    if not m:
        print("Mijoz topilmadi!")
        return

    print(f"\nMijoz: {m.ism}")
    print(f"A'zolik: {m.azl}")
    print(f"Ro'yxatdagi manzil: {m.man}")

    jami = db.sav.jam()
    yakuniy, chegirma = m.chegirma_hisoblash(jami)

    print(f"\nOraliq jami: {jami:,} so'm")
    print(f"Chegirma ({m.azl}): {chegirma:,} so'm")

    print("\n1. Yetkazib berish")
    print("2. Do'kondan olib ketish")

    yet = input("\nTanlang: ")

    # Yetkazish uchun manzil
    yet_manzil = m.man  # Standart manzil
    yet_narx = 0
    dokon_info = ""

    if yet == "1":
        print("\nYetkazish manzili:")
        print(f"Joriy manzil: {m.man}")
        yangi_manzil = input("Boshqa manzil kiritmoqchimisiz? (1-ha, 0-yo'q): ")

        if yangi_manzil == "1":
            yet_manzil = input("Yangi manzilni kiriting: ").strip()
            if not yet_manzil:
                print("Manzil bo'sh bo'lishi mumkin emas!")
                return

        yet_narx = db.yetkazish_narx(m.azl)
        if yet_narx > 0:
            print(f"Yetkazish narxi: {yet_narx:,} so'm")
            yakuniy += yet_narx
        else:
            print("Yetkazish: BEPUL")

    elif yet == "2":
        print("\n--- DO'KONLARIMIZ ---")
        print("-" * 80)
        for key, dokon in db.dokonlar.items():
            print(f"{key}. {dokon['nom']}")
            print(f"   Manzil: {dokon['manzil']}")
            print(f"   Telefon: {dokon['tel']}")
            print(f"   Ish vaqti: {dokon['vaqt']}")
            print("-" * 80)

        dokon_tanlov = input("\nQaysi filialdan olib ketasiz? (raqamni tanlang): ")

        if dokon_tanlov not in db.dokonlar:
            print("Noto'g'ri tanlov!")
            return

        tanlangan_dokon = db.dokonlar[dokon_tanlov]
        dokon_info = f"\n{tanlangan_dokon['nom']}\n{tanlangan_dokon['manzil']}\n{tanlangan_dokon['tel']}"
        yet_manzil = tanlangan_dokon['manzil']

    print(f"\nYAKUNIY SUMMA: {yakuniy:,} so'm")

    tasdiqlash = input("\nBuyurtmani tasdiqlaysizmi? (1-ha, 0-yo'q): ")
    if tasdiqlash != "1":
        print("Buyurtma bekor qilindi.")
        return

    san = datetime.now().strftime("%Y-%m-%d %H:%M")

    # Har bir mahsulotni sotish
    for item in db.sav.kur():
        muvaffaq, xabar = db.sot_qil(item.tex.id, m.id, item.son, san)
        if not muvaffaq:
            print(f"[XATO] {item.tex.nom}: {xabar}")
            return

    if yet == "1":
        yet_text = f"Yetkazib berish\nManzil: {yet_manzil}"
    else:
        yet_text = f"Do'kondan olib ketish{dokon_info}"

    print(f"\n{'=' * 80}")
    print("BUYURTMA QABUL QILINDI".center(80))
    print(f"{'=' * 80}")
    print(f"Buyurtma raqami: #{len(db.sot)}")
    print(f"Mijoz: {m.ism}")
    print(f"\n{yet_text}")
    print(f"\nTo'lov summasi: {yakuniy:,} so'm")
    print(
        f"To'plangan ballar: {int(yakuniy * (0.01 if m.azl == 'Bronze' else 0.02 if m.azl == 'Silver' else 0.03 if m.azl == 'Gold' else 0.05))}")
    print(f"\nAloqa uchun: +998 71 200-00-00")
    print(f"{'=' * 80}")
    print("\nXaridingiz uchun rahmat!")

    db.sav.tos()


def mij_qush(db):
    print("\n--- MIJOZ RO'YXATDAN O'TISH ---")
    ism = input("Ism: ").strip()

    if not ism:
        print("Ism bo'sh bo'lishi mumkin emas!")
        return

    man = input("Manzil: ").strip()
    if not man:
        print("Manzil bo'sh bo'lishi mumkin emas!")
        return

    tel = input("Telefon (+998XXXXXXXXX): ").strip()

    if not db.telefon_tekshir(tel):
        print("Telefon raqam noto'g'ri formatda! (+998XXXXXXXXX ko'rinishida kiriting)")
        return

    print("\nA'zolik turini tanlang:")
    print("1. Bronze - 5% chegirma, 1% ball to'planadi")
    print("2. Silver - 10% chegirma, 2% ball to'planadi")
    print("3. Gold - 15% chegirma, 3% ball, BEPUL yetkazish")
    print("4. Biznes - 20% chegirma, 5% ball, ulgurji narxlar")

    azl_map = {"1": "Bronze", "2": "Silver", "3": "Gold", "4": "Biznes"}
    azl = input("\nTanlang: ")
    azl_turi = azl_map.get(azl, "Bronze")

    m = db.mij_qush(ism, man, tel, azl_turi)

    print(f"\n[OK] Ro'yxatdan o'tdingiz!")
    print(f"Sizning ID: {m.id}")
    print(f"A'zolik: {m.azl}")
    print(f"Imtiyozlar: {db.azl_info(m.azl)}")


def xar_kur(db):
    mid = input("\nMijoz ID ni kiriting: ")

    if not mid.isdigit():
        print("Noto'g'ri ID!")
        return

    m = db.mij_top(int(mid))

    if not m:
        print("Mijoz topilmadi!")
        return

    xar = db.xar_kur(int(mid))

    if not xar:
        print(f"\n{m.ism} ning xarid tarixi bo'sh!")
        return

    print(f"\n--- {m.ism} ning xaridlari ---")
    print(f"A'zolik: {m.azl}")
    print(f"To'plangan ballar: {m.ballar:,}")
    print("-" * 85)
    print(f"{'Nomi':<35} {'Soni':<10} {'Narx':<15} {'Jami':<15}")
    print("-" * 85)

    umumiy = 0
    for x in xar:
        print(f"{x.tex_nom:<35} {x.son:<10} {x.narx:<15,} {x.jami:<15,}")
        umumiy += x.jami

    print("-" * 85)
    print(f"{'UMUMIY:':<60} {umumiy:<15,}")
    print("-" * 85)


def azl_kur(db):
    print("\n--- A'ZOLIK MA'LUMOTLARI ---")
    print("\n1. Bronze - 5% chegirma, 1% ball to'planadi")
    print("2. Silver - 10% chegirma, 2% ball to'planadi, ustuvor qo'llab-quvvatlash")
    print("3. Gold - 15% chegirma, 3% ball to'planadi, BEPUL yetkazish")
    print("4. Biznes - 20% chegirma, 5% ball to'planadi, ulgurji narxlar")

    t = input("\nBatafsil ma'lumot olish uchun raqamni kiriting (0-orqaga): ")

    azl_map = {"1": "Bronze", "2": "Silver", "3": "Gold", "4": "Biznes"}
    if t in azl_map:
        info = db.azl_info(azl_map[t])
        print(f"\n{azl_map[t]} a'zolik:")
        print(f"- {info}")

        if azl_map[t] == "Gold" or azl_map[t] == "Biznes":
            print("- Bepul yetkazish xizmati")

        print("\nA'zo bo'lish uchun ro'yxatdan o'ting (menyu 4)!")


def qollab_quvvatlash():
    print("\n" + "=" * 60)
    print("QO'LLAB-QUVVATLASH".center(60))
    print("=" * 60)
    print("\nBiz bilan bog'lanish:")
    print("\n  Telefon: +998 71 200-00-00")
    print("  Email:   support@techhouse.uz")
    print("  Telegram: @techhouse_support")
    print("\n  Manzil:  Toshkent sh., Amir Temur ko'chasi 107")
    print("\n  Ish vaqti:")
    print("    Dushanba - Juma:  9:00 - 18:00")
    print("    Shanba:           10:00 - 16:00")
    print("    Yakshanba:        Dam olish")
    print("\n" + "=" * 60)
    print("\nSavollaringiz bo'lsa, yuqoridagi raqamlarga qo'ng'iroq qiling!")
    print("Biz sizga yordam berishga doim tayyormiz!")


def admin_panel(db):
    print("\n--- ADMIN PANELI ---")
    login = input("Login: ")
    parol = input("Parol: ")

    if not db.admin_tekshir(login, parol):
        print("\n[XATO] Login yoki parol noto'g'ri!")
        return

    import admin
    admin.admin_menyu(db)


def main():
    db = Malumot()

    print("\n" + "=" * 60)
    print("TECH HOUSE ga xush kelibsiz!".center(60))
    print("Sifatli maishiy texnika - qulay narxlarda".center(60))
    print("=" * 60)

    while True:
        bosh_menyu()
        t = input("\nTanlang: ")

        if t == "1":
            mah_kur(db)
        elif t == "2":
            qidir(db)
        elif t == "3":
            savat_kur(db)
        elif t == "4":
            mij_qush(db)
        elif t == "5":
            xar_kur(db)
        elif t == "6":
            azl_kur(db)
        elif t == "7":
            qollab_quvvatlash()
        elif t == "8":
            admin_panel(db)
        elif t == "0":
            print("\n" + "=" * 60)
            print("Xayr! Tech House bilan xarid qilganingiz uchun rahmat!")
            print("Sizni yana kutamiz!".center(60))
            print("=" * 60)
            break
        else:
            print("\n[XATO] Noto'g'ri tanlov! Qaytadan urinib ko'ring.")


if __name__ == "__main__":
    main()