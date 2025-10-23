class Customer:
    def __init__(self, name: str, money: float):
        self.name = name
        self.money = float(money)
        self.cart = []
        self.purchases = []

    def __str__(self):
        return f"{self.name} — balanc: {self.money}$"

    def add_to_cart(self, product, qty: int):
        self.cart.append((product, qty))

    def view_cart(self):
        if not self.cart:
            print("korzina pusta.")
            return
        for i, (p, q) in enumerate(self.cart, start=1):
            print(f"{i}. {p.name} x{q}kg = {p.price * q}$")

    def checkout(self, market):
        if not self.cart:
            print("korzina pusta.")
            return False

        for p, q in self.cart:
            if p.quantity < q:
                print(f"nedostatochno {p.name} v magazine. dostupno: {p.quantity}кг")
                return False
        total = sum(p.price * q for p, q in self.cart)
        if self.money < total:
            print("nedostatochno srevst na schetu klienta.")
            return False

        self.money -= total
        for p, q in self.cart:
            p.quantity -= q
            market.cash += p.price * q
            self.purchases.append((p, q, p.price * q))
        self.cart = []
        print(f"oplata proshla uspeshno. suma: {total}$")
        return True
