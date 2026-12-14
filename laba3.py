 Лаба 3. Міні магазин в консолі


class Product:
    # інкапсуляція: дані товару приховані, доступ через property
    def __init__(self, name, price, qty):
        self.__name = name
        self.__price = price  # ціна в копійках
        self.__qty = qty

    @property
    def name(self): return self.__name

    @property
    def price(self): return self.__price

    @property
    def qty(self): return self.__qty

    @qty.setter
    def qty(self, value):
        if value < 0:
            raise ValueError("Залишок не може бути менше 0")
        self.__qty = value


class User:
    # батьківський клас (абстракція)
    def __init__(self, name):
        self.name = name

    def get_menu(self):
        return ""


class Customer(User):
    # наслідування + поліморфізм: своє меню
    def get_menu(self):
        return "\n1 Каталог  2 Додати  3 Видалити  4 Кошик\n5 Купити  6 Адмін  0 Вихід"


class Admin(User):
    PASSWORD = "admin123"

    def get_menu(self):
        return "\n--- Адмін ---\n1 Залишки  0 Вийти з адмінки"

    def check(self, password):
        return password == Admin.PASSWORD


class Store:
    def __init__(self):
        self.products = {
            1: Product("Хліб", 3290, 12),
            2: Product("Молоко", 4590, 8),
            3: Product("Кава", 18990, 6),
            4: Product("Шоколад", 6990, 10),
            5: Product("Чай", 12450, 5)}
        self.cart = {}
        # лямбди
        self.price = lambda c: f"{c // 100:03d}.{c % 100:02d}грн"
        self.total = lambda: sum(map(lambda x: self.products[x[0]].price * x[1], self.cart.items()))

    def show_catalog(self):
        for i, p in sorted(self.products.items(), key=lambda x: x[0]):
            print(f"{i}. {p.name} — {self.price(p.price)}")

    def add(self):
        i, q = int(input("Номер: ")), int(input("Кількість: "))
        if i not in self.products or q < 1 or self.cart.get(i, 0) + q > self.products[i].qty:
            print("Немає товару або недостатньо залишку.")
        else:
            self.cart[i] = self.cart.get(i, 0) + q
            print("Додано.")

    def remove(self):
        i = int(input("Номер: "))
        if self.cart.pop(i, None):
            print("Видалено.")
        else:
            print("Немає в кошику.")

    def show_cart(self):
        if not self.cart:
            print("Кошик порожній.")
            return
        for i, q in self.cart.items():
            print(f"{self.products[i].name} × {q} — {self.price(self.products[i].price * q)}")
        print("Разом:", self.price(self.total()))

    def buy(self):
        if not self.cart:
            print("Кошик порожній.")
            return
        for i, q in self.cart.items():
            self.products[i].qty -= q
        print("Куплено на суму", self.price(self.total()))
        self.cart = {}

    def admin_mode(self):
        admin = Admin("admin")
        if not admin.check(input("Пароль: ")):
            print("Невірний пароль.")
            return
        while True:
            print(admin.get_menu())
            choice = input("Ваш вибір: ").strip()
            if choice == "1":
                for i, p in self.products.items():
                    print(f"{i}. {p.name} — залишок {p.qty}")
            elif choice == "0":
                break
            else:
                print("Немає такого пункту.")

    def run(self):
        user = Customer("client")
        while True:
            print(user.get_menu())
            choice = input("Ваш вибір: ").strip()
            try:
                if choice == "1": self.show_catalog()
                elif choice == "2": self.add()
                elif choice == "3": self.remove()
                elif choice == "4": self.show_cart()
                elif choice == "5": self.buy()
                elif choice == "6": self.admin_mode()
                elif choice == "0":
                    print("До побачення.")
                    break
                else:
                    print("Немає такого пункту.")
            except ValueError:
                print("Помилка: введіть число.")


if __name__ == "__main__":
    Store().run()
