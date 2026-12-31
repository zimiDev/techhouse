from reports import summary

def admin_menyu(db):
    while True:
        print("\n" + "=" * 60)
        print("ADMIN PANEL".center(60))
        print("=" * 60)
        print("1. Mahsulot qo'shish")
        print("2. Mahsulot o'chirish")
        print("3. Mahsulot o'zgartirish")
        print("4. Barcha mahsulotlar")
        print("5. Barcha mijozlar")
        print("6. Sotuvlar hisoboti")
        print("7. Statistika")
        print("8. Ombor holati")
        print("9. Savdo va ombor ko'rsatkichlari")
        print("0. Chiqish")
        print("=" * 60)

        t = input("\nTanlang: ")

        if t == "1":
            mah_qush(db)
        elif t == "2":
            mah_ochir(db)
        elif t == "3":
            mah_uzgart(db)
        elif t == "4":
            barcha_mah(db)
        elif t == "5":
            barcha_mij(db)
        elif t == "6":
            sot_hisobot(db)
        elif t == "7":
            statistika(db)
        elif t == "8":
            ombor_holati(db)
        elif t == "9":
            report = summary(db)
            print(f"Yalpi savdo: {report['gross_sales']:,} so'm")
            print(f"Sotilgan birliklar: {report['units_sold']}")
            print(f"Ombor qiymati: {report['inventory_value']:,} so'm")
            for pid, name, stock in report["low_stock"]:
                print(f"Kam qoldiq: #{pid} {name} — {stock}")
        elif t == "0":
            print("\n[OK] Admin paneldan chiqdingiz!")
            break
        else:
            print("\n[XATO] Noto'g'ri tanlov!")


def mah_qush(db):
    print("\n--- MAHSULOT QO'SHISH ---")
    nom = input("Nomi: ").strip()

    if not nom:
        print("[XATO] Nom bo'sh bo'lmasligi kerak!")
        return

    try:
        narx = int(input("Narx (so'm): "))
        if narx <= 0:
            print("[XATO] Narx musbat bo'lishi kerak!")
            return
    except ValueError:
        print("[XATO] Noto'g'ri narx!")
        return

    print("\nKategoriyani tanlang:")
    print("1. Oshxona")
    print("2. Tozalash")
    print("3. Isitish")
    print("4. Sovitish")
    print("5. Parvarish")
    print("6. Aqlli uy")

    kat_map = {
        "1": "Oshxona",
        "2": "Tozalash",
        "3": "Isitish",
        "4": "Sovitish",
        "5": "Parvarish",
        "6": "Aqlli uy"
    }

    k = input("Tanlang: ")
    kat = kat_map.get(k, "Oshxona")

    try:
        miqdor = int(input("Ombordagi miqdori: "))
        if miqdor < 0:
            print("[XATO] Miqdor manfiy bo'lishi mumkin emas!")
            return
    except ValueError:
        print("[XATO] Noto'g'ri miqdor!")
        return

    tavsif = input("Tavsif (ixtiyoriy): ").strip()

    t = db.tex_qush(nom, narx, kat, miqdor, tavsif)
    print(f"\n[OK] Mahsulot qo'shildi! ID: {t.id}")
    print(f"Nomi: {t.nom}")
    print(f"Narx: {t.narx:,} so'm")
    print(f"Kategoriya: {t.kat}")
    print(f"Miqdor: {t.miqdor}")


def mah_ochir(db):
    print("\n--- MAHSULOT O'CHIRISH ---")

    tex = db.barcha_tex()
    if not tex:
        print("\nMahsulot yo'q!")
        return

    print("\n" + "-" * 95)
    print(f"{'ID':<5} {'Nomi':<30} {'Narx':<15} {'Kategoriya':<15} {'Miqdor':<10}")
    print("-" * 95)
    for t in tex:
        print(f"{t.id:<5} {t.nom:<30} {t.narx:<15,} {t.kat:<15} {t.miqdor:<10}")
    print("-" * 95)

    try:
        id = int(input("\nO'chirish uchun ID: "))
    except ValueError:
        print("[XATO] Noto'g'ri ID!")
        return

    # Mahsulotni topish va ko'rsatish
    t_obj = db.tex_id_topish(id)
    if not t_obj:
        print("[XATO] Mahsulot topilmadi!")
        return

    print(f"\nO'chiriladigan mahsulot:")
    print(f"Nomi: {t_obj.nom}")
    print(f"Narx: {t_obj.narx:,} so'm")
    print(f"Omborda: {t_obj.miqdor} ta")

    tas = input("\nRostdan ham o'chirmoqchimisiz? (1-ha, 0-yo'q): ")
    if tas == "1":
        if db.tex_ochir(id):
            print("\n[OK] Mahsulot o'chirildi!")
        else:
            print("\n[XATO] Mahsulot o'chirilmadi!")
    else:
        print("\n[INFO] Bekor qilindi.")


def mah_uzgart(db):
    print("\n--- MAHSULOT O'ZGARTIRISH ---")

    tex = db.barcha_tex()
    if not tex:
        print("\nMahsulot yo'q!")
        return

    print("\n" + "-" * 95)
    print(f"{'ID':<5} {'Nomi':<30} {'Narx':<15} {'Kategoriya':<15} {'Miqdor':<10}")
    print("-" * 95)
    for t in tex:
        print(f"{t.id:<5} {t.nom:<30} {t.narx:<15,} {t.kat:<15} {t.miqdor:<10}")
    print("-" * 95)

    try:
        id = int(input("\nO'zgartirish uchun ID: "))
    except ValueError:
        print("[XATO] Noto'g'ri ID!")
        return

    t_obj = db.tex_id_topish(id)
    if not t_obj:
        print("[XATO] Mahsulot topilmadi!")
        return

    print(f"\nJoriy ma'lumotlar:")
    print(f"Nomi: {t_obj.nom}")
    print(f"Narx: {t_obj.narx:,} so'm")
    print(f"Kategoriya: {t_obj.kat}")
    print(f"Miqdor: {t_obj.miqdor}")
    print(f"Tavsif: {t_obj.tavsif if t_obj.tavsif else 'Yo\'q'}")

    print("\nYangi ma'lumotlarni kiriting (bo'sh qoldirish - o'zgartirmaslik):")

    nom = input("Yangi nom: ").strip()
    narx_str = input("Yangi narx: ").strip()

    narx = None
    if narx_str:
        try:
            narx = int(narx_str)
            if narx <= 0:
                print("[XATO] Narx musbat bo'lishi kerak!")
                return
        except ValueError:
            print("[XATO] Noto'g'ri narx!")
            return

    print("\nYangi kategoriya:")
    print("1. Oshxona, 2. Tozalash, 3. Isitish")
    print("4. Sovitish, 5. Parvarish, 6. Aqlli uy")

    kat_map = {
        "1": "Oshxona",
        "2": "Tozalash",
        "3": "Isitish",
        "4": "Sovitish",
        "5": "Parvarish",
        "6": "Aqlli uy"
    }

    k = input("Tanlang (bo'sh - o'zgartirmaslik): ").strip()
    kat = kat_map.get(k) if k else None

    miqdor_str = input("Yangi miqdor: ").strip()
    miqdor = None
    if miqdor_str:
        try:
            miqdor = int(miqdor_str)
            if miqdor < 0:
                print("[XATO] Miqdor manfiy bo'lishi mumkin emas!")
                return
        except ValueError:
            print("[XATO] Noto'g'ri miqdor!")
            return

    tavsif = input("Yangi tavsif: ").strip()

    if db.tex_uzgart(id, nom if nom else None, narx, kat, miqdor, tavsif if tavsif else None):
        print("\n[OK] Mahsulot o'zgartirildi!")
        t_yangi = db.tex_id_topish(id)
        print(f"\nYangilangan ma'lumotlar:")
        print(f"Nomi: {t_yangi.nom}")
        print(f"Narx: {t_yangi.narx:,} so'm")
        print(f"Kategoriya: {t_yangi.kat}")
        print(f"Miqdor: {t_yangi.miqdor}")
    else:
        print("\n[XATO] Mahsulot o'zgartirilmadi!")


def barcha_mah(db):
    print("\n--- BARCHA MAHSULOTLAR ---")

    tex = db.barcha_tex()
    if not tex:
        print("\nMahsulot yo'q!")
        return

    print("\n" + "-" * 95)
    print(f"{'ID':<5} {'Nomi':<30} {'Narx':<15} {'Kategoriya':<15} {'Miqdor':<10}")
    print("-" * 95)
    for t in tex:
        holat = "OK" if t.miqdor > 5 else "KAM" if t.miqdor > 0 else "YO'Q"
        print(f"{t.id:<5} {t.nom:<30} {t.narx:<15,} {t.kat:<15} {t.miqdor:<10} [{holat}]")
        if t.tavsif:
            print(f"      {t.tavsif}")
    print("-" * 95)
    print(f"Jami: {len(tex)} ta mahsulot")

    mavjud = sum(1 for t in tex if t.miqdor > 0)
    tugagan = sum(1 for t in tex if t.miqdor == 0)

    print(f"Mavjud: {mavjud} ta | Tugagan: {tugagan} ta")


def barcha_mij(db):
    print("\n--- BARCHA MIJOZLAR ---")

    mij = db.barcha_mij()
    if not mij:
        print("\nMijoz yo'q!")
        return

    print("\n" + "-" * 110)
    print(f"{'ID':<5} {'Ism':<20} {'Manzil':<30} {'Telefon':<15} {'A\'zolik':<10} {'Ballar':<10}")
    print("-" * 110)
    for m in mij:
        print(f"{m.id:<5} {m.ism:<20} {m.man:<30} {m.tel:<15} {m.azl:<10} {m.ballar:<10,}")
    print("-" * 110)
    print(f"Jami: {len(mij)} ta mijoz")

    # A'zolik bo'yicha statistika
    azl_stat = {}
    for m in mij:
        azl_stat[m.azl] = azl_stat.get(m.azl, 0) + 1

    print("\nA'zolik bo'yicha:")
    for azl, son in azl_stat.items():
        print(f"  {azl}: {son} ta")


def sot_hisobot(db):
    print("\n--- SOTUVLAR HISOBOTI ---")

    sot = db.barcha_sot()
    if not sot:
        print("\nSotuv yo'q!")
        return

    print("\n" + "-" * 110)
    print(f"{'ID':<5} {'Mahsulot':<30} {'Mijoz ID':<12} {'Soni':<8} {'Narx':<15} {'Jami':<15} {'Sana':<20}")
    print("-" * 110)

    jami_summa = 0
    for s in sot:
        print(f"{s.id:<5} {s.tex_nom:<30} {s.mij_id:<12} {s.son:<8} {s.narx:<15,} {s.jami:<15,} {s.san:<20}")
        jami_summa += s.jami

    print("-" * 110)
    print(f"Jami sotuvlar: {len(sot)} ta")
    print(f"Umumiy daromad: {jami_summa:,} so'm")

    # Eng ko'p sotiladigan mahsulotlar
    mah_stat = {}
    for s in sot:
        key = s.tex_nom
        if key in mah_stat:
            mah_stat[key]['son'] += s.son
            mah_stat[key]['summa'] += s.jami
        else:
            mah_stat[key] = {'son': s.son, 'summa': s.jami}

    if mah_stat:
        print("\nEng ko'p sotilgan mahsulotlar:")
        sorted_mah = sorted(mah_stat.items(), key=lambda x: x[1]['son'], reverse=True)
        for i, (nom, data) in enumerate(sorted_mah[:5], 1):
            print(f"  {i}. {nom}: {data['son']} ta ({data['summa']:,} so'm)")


def statistika(db):
    print("\n--- STATISTIKA ---")

    tex = db.barcha_tex()
    mij = db.barcha_mij()
    sot = db.barcha_sot()

    mavjud = [t for t in tex if t.miqdor > 0]
    tugagan = [t for t in tex if t.miqdor == 0]
    kam = [t for t in tex if 0 < t.miqdor <= 5]

    print(f"\nMAHSULOTLAR: {len(tex)} ta")
    print(f"  - Mavjud: {len(mavjud)} ta")
    print(f"  - Tugagan: {len(tugagan)} ta")
    print(f"  - Kam qolgan: {len(kam)} ta")

    if kam:
        print("\n  OGOHANTIRISH - Kam qolgan mahsulotlar:")
        for t in kam:
            print(f"    - {t.nom}: {t.miqdor} ta")

    print(f"\nMIJOZLAR: {len(mij)} ta")

    azl_stat = {}
    for m in mij:
        azl_stat[m.azl] = azl_stat.get(m.azl, 0) + 1

    print("\nA'zolik bo'yicha:")
    for azl, son in azl_stat.items():
        print(f"  - {azl}: {son} ta")

    print(f"\nSOTUVLAR: {len(sot)} ta")

    jami_summa = 0
    jami_dona = 0
    for s in sot:
        jami_summa += s.jami
        jami_dona += s.son

    print(f"Sotilgan mahsulotlar: {jami_dona} dona")
    print(f"Jami daromad: {jami_summa:,} so'm")

    if sot:
        ortacha = jami_summa // len(sot)
        print(f"O'rtacha sotuv: {ortacha:,} so'm")

    # Kategoriya bo'yicha statistika
    kat_stat = {}
    for t in tex:
        kat_stat[t.kat] = kat_stat.get(t.kat, 0) + 1

    print("\nKategoriya bo'yicha mahsulotlar:")
    for kat, son in sorted(kat_stat.items()):
        print(f"  - {kat}: {son} ta")


def ombor_holati(db):
    print("\n--- OMBOR HOLATI ---")

    tex = db.barcha_tex()
    if not tex:
        print("\nMahsulot yo'q!")
        return

    tugagan = []
    kam = []
    yetarli = []

    for t in tex:
        if t.miqdor == 0:
            tugagan.append(t)
        elif t.miqdor <= 5:
            kam.append(t)
        else:
            yetarli.append(t)

    print(f"\nUMUMIY: {len(tex)} ta mahsulot")
    print(f"Yetarli: {len(yetarli)} ta")
    print(f"Kam qolgan: {len(kam)} ta")
    print(f"Tugagan: {len(tugagan)} ta")

    if tugagan:
        print("\n[OGOHANTIRISH] Tugagan mahsulotlar:")
        print("-" * 70)
        for t in tugagan:
            print(f"  - {t.nom} ({t.kat})")

    if kam:
        print("\n[DIQQAT] Kam qolgan mahsulotlar:")
        print("-" * 70)
        for t in kam:
            print(f"  - {t.nom}: {t.miqdor} ta ({t.kat})")

    if yetarli:
        print("\n[OK] Yetarli miqdorda mavjud:")
        print("-" * 70)
        print(f"{'Nomi':<35} {'Miqdor':<10} {'Kategoriya':<15}")
        print("-" * 70)
        for t in yetarli:
            print(f"{t.nom:<35} {t.miqdor:<10} {t.kat:<15}")

    umumiy_miqdor = sum(t.miqdor for t in tex)
    umumiy_qiymat = sum(t.miqdor * t.narx for t in tex)

    print("\n" + "-" * 70)
    print(f"Umumiy mahsulotlar: {umumiy_miqdor} dona")
    print(f"Ombor qiymati: {umumiy_qiymat:,} so'm")

    print("-" * 70)
