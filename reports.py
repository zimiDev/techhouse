"""Customer-free inventory and gross sales summaries for the classroom shop."""
from collections import defaultdict

def summary(db, low_stock=5):
    if type(low_stock) is not int or low_stock < 0:
        raise ValueError("low_stock must be a nonnegative integer")
    by_product = defaultdict(lambda: [0, 0])
    for sale in db.sot:
        row = by_product[sale.tex_id]
        row[0] += sale.son
        row[1] += sale.jami
    return {
        "gross_sales": sum(s.jami for s in db.sot),
        "units_sold": sum(s.son for s in db.sot),
        "inventory_value": sum(p.narx * p.miqdor for p in db.tex),
        "low_stock": sorted((p.id, p.nom, p.miqdor) for p in db.tex if p.miqdor <= low_stock),
        "top_products": sorted(((pid, qty, gross) for pid, (qty, gross) in by_product.items()),
                               key=lambda x: (-x[1], x[0])),
    }
