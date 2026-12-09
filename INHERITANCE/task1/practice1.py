class Shop:
    __revenue = 0
    def __init__(self, name, price_one, amount):
        self.name = name
        if price_one <= 0:
            raise ValueError("Цена за штуку должен быть больше 0")
        self.__price_one = price_one
        if amount < 0 or not isinstance(amount, int):
            raise ValueError("Количество на складе должен быть целое число от 0 и больше")
        self.__amount = amount
    @property
    def revenue(self):
        return Shop.__revenue
    @property
    def price_one(self):
        return self.__price_one

    @property
    def amount(self):
        return self.__amount

    @property
    def name(self):
        return self._name
    @name.setter
    def name(self, new_name):
        if len(new_name.strip()) == 0:
            raise ValueError("Название товара должен быть не пустым")
        self._name = new_name
    def final_price(self):
        return self.__price_one
    def _take_from_stock(self, amount_sell):
        if self.__amount < amount_sell:
            print("Не хватает товара на складе")
            return False
        self.__amount -= amount_sell
        return True

    def sell(self, amount_sell):
        if amount_sell <= 0 or not isinstance(amount_sell, int):
            print("Принимаем количество только целое число от 1")
            return 0
        if not self._take_from_stock(amount_sell):
            return 0
        revenue = round(self.final_price() * amount_sell, 2)
        Shop.__revenue += revenue
        return revenue
    def add_stock(self, amount_stock):
        if amount_stock <= 0 or not isinstance(amount_stock, int):
            print("Принимаем количество только целое число от 1")
            return
        self.__amount += amount_stock
    def _stock_text(self):
        return f"на складе: {self.__amount}"
    def info(self):
        return f"{self._name} | {self.final_price()} тг | {self._stock_text()}"
class Product(Shop):
    def __init__(self, name, price_one, amount, days):
        super().__init__(name, price_one, amount)
        if days < 0 or not isinstance(days, int):
            raise ValueError("Срок годности должен быть целое число от 0 и больше")
        self.days = days
    def final_price(self):
        if self.days <= 2:
            return super().final_price() * 0.5
        return super().final_price()
    def sell(self, amount_sell):
        if self.days == 0:
            print(f"Мы не можем продать этого товара, срок годности: {self.days} дней")
            return 0
        return super().sell(amount_sell)
    def pass_day(self):
        if self.days > 0:
            self.days -= 1
    def info(self):
        return f"{super().info()} | {self.days} дней до конца срока"

class Electronics(Shop):
    def __init__(self, name, price_one, amount, garantee):
        super().__init__(name, price_one, amount)
        if garantee not in (0, 12, 24, 36) or not isinstance(garantee, int):
            raise ValueError("Гарантия может быть только челое число и 0, 12, 24, 36")
        self.garantee = garantee
    def final_price(self):
        procent = {0: 0, 12: 5, 24: 10, 36: 15}
        return super().final_price() + (super().final_price() * (procent[self.garantee]/100))
    def info(self):
        return f"{super().info()} | {self.garantee} гарантия в месяцах"

class Digital(Shop):
    def __init__(self, name, price_one, size_file):
        super().__init__(name, price_one, 0)
        if size_file <= 0:
            raise ValueError("Размер файла должен быть больше 0")
        self.size_file = size_file
    def _take_from_stock(self, amount_sell):
        return True                             
    def add_stock(self, amount_stock):
        print("Цифровому товару пополнение склада не нужно")

    def _stock_text(self):
        return "без ограничений"

    def info(self):
        return f"{super().info()} | {self.size_file} МБ"
pen = Shop("Ручка", 100, 50)
milk = Product("Молоко", 600, 10, 5)
headphone = Electronics("Наушники", 10_000, 5, 24)
course = Digital("Курс Python", 15_000, 2048)
list_product = [pen, milk, headphone, course]
for product in list_product:
    print(product.info())
print(pen.sell(3))
print(milk.sell(2))
print(headphone.sell(1))
print(course.sell(1000))
milk.pass_day()
milk.pass_day()
milk.pass_day()
print(milk.sell(2))
milk.pass_day()
milk.pass_day()
print(milk.sell(2))
print(pen.revenue)
pc = Electronics("Монитор", 10_000, 10, 18)
pen1 = Shop("Ручка", 100, 47)
print(pen.sell(100))
course.add_stock(1000)
Shop.revenue = 1000
pen.price_one = 10