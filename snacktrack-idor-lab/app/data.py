"""Fake seed data. Every person, address and order here is invented."""

_NAMES = ["Andi", "Sari", "Dewi", "Agus", "Putri", "Joko", "Rina", "Wahyu",
          "Lestari", "Bayu", "Maya", "Budi", "Citra", "Dimas", "Eka"]
_ITEMS = ["Nasi Goreng", "Mie Ayam", "Sate Ayam", "Gado-Gado", "Bakso",
          "Es Teh", "Martabak", "Soto Betawi"]

USERS = {
    uid: {"username": name.lower(), "name": name, "address": f"Jl. Contoh No. {uid}",
          "phone": f"+62 812 0000 {uid:04d}"}
    for uid, name in enumerate(_NAMES, start=1)
}
USERS[12]["password"] = "snack123"  # your demo account: budi
USERS[7]["sealed_note"] = "gpZuDDhwt5M9P2RkvEXru7YSZpeyuuGihMHI0FhgK9y563AjQ2zllXM="

ORDERS = {
    oid: {
        "user_id": (oid * 7) % 15 + 1,
        "item": _ITEMS[oid % len(_ITEMS)],
        "note": "Extra sambal, please" if oid % 4 == 0 else "",
    }
    for oid in range(1001, 1061)
}
# Budi's two orders, and one order with an interesting note.
for _oid, _o in ORDERS.items():
    if _o["user_id"] == 12:
        _o["user_id"] = 11
ORDERS[1042].update(user_id=12, item="Nasi Goreng", note="")
ORDERS[1057].update(user_id=12, item="Es Teh", note="Less sugar")
ORDERS[1013].update(user_id=7, item="Martabak",
                    note="Courier: my gate code is in the private note on my profile.")
