from admins.admin import Admin
from customers.customer import Customer


class Product:
    def __init__(self, name: str, price: float, quantity: int):
        self.name = name
        self.price = float(price)
        self.quantity = int(quantity)

    def __str__(self):
        return f"{self.name} {self.price}$ {self.quantity}кг"


class Supermarket:
    def __init__(self):
        self.products = []
        self.cash = 0.0

    def add_product(self, name: str, price: float, quantity: int):
        self.products.append(Product(name, price, quantity))

    def show_products(self):
        if not self.products:
            print("tovarov net.")
            return
        for i, p in enumerate(self.products, start=1):
            print(f"{i}. {p}")

    def get_product(self, index: int):
        if 0 <= index < len(self.products):
            return self.products[index]
        return None


def supermarket_menu(market: Supermarket, customers: list):
    while True:
        print("\n--- supermarket ---")
        market.show_products()
        print("3. nazad")
        choice = input("viberite nomer tovara: ").strip()
        if choice == "3":
            break
        try:
            idx = int(choice) - 1
        except ValueError:
            print("neverni vvod.")
            continue
        product = market.get_product(idx)
        if not product:
            print("neverni nomer tovara.")
            continue

        try:
            qty = int(input(f"skolko kg {product.name} hotite? ").strip())
        except ValueError:
            print("neverni vvod kolichestvo.")
            continue
        if qty <= 0:
            print("kolichestvo dolzhno bit polozhitelnim.")
            continue
        if qty > product.quantity:
            print("net stolko tovara na sklade.")
            continue

        total = qty * product.price
        print(f"{qty} kg budet stoit {total}$")
        print("1. kupit seichas")
        print("2. dobavit v korzinu u klienta")
        print("3. sdelat vozvrat po pokuoke klienta")
        print("4. viti bez pokupki")
        sub = input("vash vibor: ").strip()

        if sub == "1":

            if not customers:
                print("net klientov dobavte klienta v razdele klienti.")
                continue
            for i, c in enumerate(customers, start=1):
                print(f"{i}. {c}")
            try:
                ci = int(input("viberite nomer klienta dlya pokupki: ").strip()) - 1
            except ValueError:
                print("neverni vvod.")
                continue
            if not (0 <= ci < len(customers)):
                print("neverni klient.")
                continue
            cust = customers[ci]
            if cust.money < total :
                print("u klienta nedostatochno deneg.")
                continue

            cust.money -= total
            product.quantity -= qty
            market.cash += total
            cust.purchases.append((product, qty, total))
            print(f"{cust.name} kupil {qty}kg {product.name} za {total}$")

        elif sub == "2":
            if not customers:
                print("net klientov dobavte klienta v razdele klienti.")
                continue
            for i, c in enumerate(customers, start=1):
                print(f"{i}. {c}")
            try:
                ci = int(input("komu dobavit v korzinu (nomer klienta)? ").strip()) - 1
            except ValueError:
                print("neverni vvod.")
                continue
            if not (0 <= ci < len(customers)):
                print("neverni klient.")
                continue
            customers[ci].add_to_cart(product, qty)
            print("tovar dobavlen v korzinu u klienta.")

        elif sub == "3":
            if not customers:
                print("net klientov.")
                continue
            for i, c in enumerate(customers, start=1):
                print(f"{i}. {c}")
            try:
                ci = int(input("klient dlya vozvrata (nomer): ").strip()) - 1
            except ValueError:
                print("neverni vvod.")
                continue
            if not (0 <= ci < len(customers)):
                print("neverni klient.")
                continue
            cust = customers[ci]
            if not cust.purchases:
                print("u klienta net pokupok.")
                continue
            for j, (p, q, tot) in enumerate(cust.purchases, start=1):
                print(f"{j}. {p.name} x{q}кг = {tot}$")
            try:
                pj = int(input("kakuy pokupku vernut (nomer): ").strip()) - 1
            except ValueError:
                print("neverni vvod.")
                continue
            if not (0 <= pj < len(cust.purchases)):
                print("neverni nomer.")
                continue
            p, q, tot = cust.purchases[pj]
            if market.cash >= tot:
                cust.purchases.pop(pj)
                market.cash -= tot
                cust.money += tot
                p.quantity += q
                print("vozvrat vipolnen.")
            else:
                print("v kase nedostatochno deneg dlya vozvrata.")

        else:
            continue


def shop_with_customer(cust: Customer, market: Supermarket):
    while True:
        print(f"\n--- pokupki ({cust.name}) ---")
        print("1. prosmotret tovari i kupit/dobavit v korzinu")
        print("2. posmotret korzinu")
        print("3. oplatit korzinu")
        print("4. vernut pokipki")
        print("0. nazad")
        choice = input("vash vibor: ").strip()
        if choice == "0":
            break
        if choice == "1":
            market.show_products()
            sel = input("viberite nomer tovara ili 0 dlya vozvrata: ").strip()
            if sel == "0":
                continue
            try:
                idx = int(sel) - 1
            except ValueError:
                print("neverni vvod.")
                continue
            product = market.get_product(idx)
            if not product:
                print("neverni nomer tovara.")
                continue
            try:
                qty = int(input(f"skolko kg {product.name}? ").strip())
            except ValueError:
                print("neverni vvod kolichestvo.")
                continue
            if qty <= 0:
                print("kolichestvo dolzhhno bit bolshe 0.")
                continue
            if qty > product.quantity:
                print("net stolko tovara.")
                continue
            total = qty * product.price
            print(f"{qty}kg = {total}$")
            print("1. kupit seichas")
            print("2. dobavit v korzinu")
            print("3. otmena")
            sub = input("vash vibor: ").strip()
            if sub == "1":
                if cust.money >= total:
                    cust.money -= total
                    product.quantity -= qty
                    market.cash += total
                    cust.purchases.append((product, qty, total))
                    print("pokupka vipolnena.")
                else:
                    print("nedostatocho deneg u klienta.")
            elif sub == "2":
                cust.add_to_cart(product, qty)
                print("dobavleno v korzinu.")
            else:
                continue

        elif choice == "2":
            cust.view_cart()

        elif choice == "3":
            cust.checkout(market)

        elif choice == "4":
            if not cust.purchases:
                print("u klienta net pokupok dlya vozvrata.")
                continue
            for j, (p, q, tot) in enumerate(cust.purchases, start=1):
                print(f"{j}. {p.name} x{q}kg = {tot}$")
            try:
                pj = int(input("kakyu pokupku vernut (nomer): ").strip()) - 1
            except ValueError:
                print("neverni vvod.")
                continue
            if not (0 <= pj < len(cust.purchases)):
                print("neverni nomer.")
                continue
            p, q, tot = cust.purchases[pj]
            if market.cash >= tot:
                cust.purchases.pop(pj)
                market.cash -= tot
                cust.money += tot
                p.quantity += q
                print("vozvrat vipolnen.")
            else:
                print("v kasse nedostatocho deneg dlya vozvrata.")
        else:
            print("neverni vvod.")


def admin_menu(market: Supermarket,  admins: list):
    while True:
        print("\n--- admin ---")
        print("1. spisok adminov")
        print("2. dobavit admina")
        print("3. ismenit admina")
        print("4. udalit admina")
        print("5. posmotret kassu")
        print("6. dobavit tovar v supermarket")
        print("7. izmenit tovar")
        print("8. udalit tovar")
        print("9. nazad")
        choice = input("vash vibor: ").strip()
        if choice == "9":
            break
        if choice == "1":
            if not admins:
                print("adminov net.")
            for i, a in enumerate(admins, start=1):
                print(f"{i}. {a}")
        elif choice == "2":
            name = input("imya admina: ").strip()
            number = input("nomer admina: ").strip()
            admins.append(Admin(name, number))
            print("admin dobavlen.")
        elif choice == "3":
            if not admins:
                print("adminov net.")
                continue
            for i, a in enumerate(admins, start=1):
                print(f"{i}. {a}")
            try:
                idx = int(input("nomer admina dlya izmenenie: ").strip()) - 1
            except ValueError:
                print("neverni vvod.")
                continue
            if not (0 <= idx < len(admins)):
                print("neverni nomer.")
                continue
            admins[idx].name = input("novoe imya: ").strip()
            admins[idx].number = input("novi nomer: ").strip()
            print("izmeneno.")
        elif choice == "4":
            if not admins:
                print("adminov net.")
                continue
            for i, a in enumerate(admins, start=1):
                print(f"{i}. {a}")
            try:
                idx = int(input("nomer admina dlya udalenie: ").strip()) - 1
            except ValueError:
                print("neverni vvod.")
                continue
            if 0 <= idx < len(admins):
                admins.pop(idx)
                print("udaleno.")
            else:
                print("neverni nomer.")
        elif choice == "5":
            print(f"kassa supermarketa: {market.cash}$")
        elif choice == "6":
            name = input("nazvanie tovara: ").strip()
            try:
                price = float(input("chena: ").strip())
                qty = int(input("kolichestvo kg: ").strip())
            except ValueError:
                print("neverni vvod cheni ili kolichestvo.")
                continue
            market.add_product(name, price, qty)
            print("tovar dobavlen.")
        elif choice == "7":
            market.show_products()
            if not market.products:
                continue
            try:
                idx = int(input("nomer tovara dlya izmenenie: ").strip()) - 1
            except ValueError:
                print("neverni vvod.")
                continue
            if not (0 <= idx < len(market.products)):
                print("neverni nomer tovara.")
                continue
            p = market.products[idx]
            try:
                new_price = float(input(f"novaya chena dlya {p.name} (seichas {p.price}$): ").strip())
                new_qty = int(input(f"novoe kolichestvo dlya {p.name} (seichas {p.quantity}kg): ").strip())
            except ValueError:
                print("neverni vvod.")
                continue
            p.price = new_price
            p.quantity = new_qty
            print("izmeneno.")
        elif choice == "8":
            market.show_products()
            try:
                idx = int(input("nomer tovara dlya udalenie: ").strip()) - 1
            except ValueError:
                print("neverni vvod.")
                continue
            if 0 <= idx < len(market.products):
                removed = market.products.pop(idx)
                print(f"tovar {removed.name} udalen.")
            else:
                print("neverni nomer.")
        else:
            print("neverni vibor.")


def customer_menu(market: Supermarket, customers: list):
    while True:
        print("\n--- klienti ---")
        print("1. spisok klientov")
        print("2. dobavit klientov")
        print("3. izmenit klientov")
        print("4. zaiti v magazin ot imeni klienta")
        print("5. udalenie klienta")
        print("6. nazad")
        choice = input("Ваш выбор: ").strip()
        if choice == "6":
            break
        if choice == "1":
            if not customers:
                print("klientov net.")
            for i, c in enumerate(customers, start=1):
                print(f"{i}. {c}")
        elif choice == "2":
            name = input("imya klienta: ").strip()
            try:
                money = float(input("balanc klienta: ").strip())
            except ValueError:
                print("neverni vvod balanca.")
                continue
            customers.append(Customer(name, money))
            print("klienti dobavleni.")
        elif choice == "3":
            if not customers:
                print("klientov net.")
                continue
            for i, c in enumerate(customers, start=1):
                print(f"{i}. {c}")
            try:
                idx = int(input("nomer klienta dlya izmenenie: ").strip()) - 1
            except ValueError:
                print("neverni vvod.")
                continue
            if not (0 <= idx < len(customers)):
                print("neverni nomer.")
                continue
            customers[idx].name = input("novoe imya: ").strip()
            try:
                customers[idx].money = float(input("novi balanc: ").strip())
            except ValueError:
                print("neverni vvod balanca.")
                continue
            print("izmeneno.")
        elif choice == "4":
            if not customers:
                print("klientov net.")
                continue
            for i, c in enumerate(customers, start=1):
                print(f"{i}. {c}")
            try:
                idx = int(input("zaiti ot imeni (nomer klienta): ").strip()) - 1
            except ValueError:
                print("neverni vvod.")
                continue
            if not (0 <= idx < len(customers)):
                print("neverni nomer.")
                continue
            shop_with_customer(customers[idx], market)
        elif choice == "5":
            if not customers:
                print("klientov net.")
                continue
            for i, c in enumerate(customers, start=1):
                print(f"{i}. {c}")
            try:
                idx = int(input("nomer klienta dlya udalenie: ").strip()) - 1
            except ValueError:
                print("neverni vvod.")
                continue
            if 0 <= idx < len(customers):
                customers.pop(idx)
                print("klient udalen.")
            else:
                print("neverni nomer.")
        else:
            print("neverni vibor.")


def main():
    market = Supermarket()
    admins = []
    customers = []

    market.add_product("apple", 11, 30)
    market.add_product("banan", 7, 50)
    admins.append(Admin("admin", "001"))
    customers.append(Customer("abu", 500))
    while True:
        print("\n==== glavnoe menu ====")
        print("1. supermarket")
        print("2. admins")
        print("3. klienti")
        print("4. vihod")
        choice = input("vash vibor: ").strip()
        if choice == "1":
            supermarket_menu(market, customers)
        elif choice == "2":
            admin_menu(market, admins)
        elif choice == "3":
            customer_menu(market, customers)
        elif choice == "4":
            print("do svidanie!")
            break
        else:
            print("neverni vibor.")
