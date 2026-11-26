
class Product:
    store_name = "ITC Online Store"
    product_count = 0
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

        Product.product_count += 1
    def display_product(self):
        print("Product Name:", self.name)
        print("Price:", self.price)
        print("Quantity:", self.quantity)
        print("Total Value:", self.total_value())
        print("------------------------")
    # Instance method
    def total_value(self):
        return self.price * self.quantity
    @classmethod
    def get_product_count(cls):
        return cls.product_count

    # Static method
    @staticmethod
    def is_valid_price(price):
        return price > 0
product1 = Product("Laptop", 800, 5)
product2 = Product("Mouse", 15, 20)
product3 = Product("Keyboard", 30, 10)
print("Store Name:", Product.store_name)
print("========================")
product1.display_product()
product2.display_product()
product3.display_product()
total_inventory = (
    product1.total_value()
    + product2.total_value()
    + product3.total_value()
)
print("Total Products:", Product.get_product_count())
print("Total Inventory Value:", total_inventory)
print("Is price 800 valid?",
      Product.is_valid_price(800))
print("Is price -10 valid?",
      Product.is_valid_price(-10))
