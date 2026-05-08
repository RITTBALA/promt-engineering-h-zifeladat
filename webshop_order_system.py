"""
Webáruház Rendeléskezelő Rendszer
Egy kisebb e-commerce backend logikát szimuláló modul,
amely alkalmas a CodeDocuGen Gem tesztelésére.
"""

from datetime import datetime
from enum import Enum


# --- Enumerációk ---

class OrderStatus(Enum):
    PENDING   = "pending"
    CONFIRMED = "confirmed"
    SHIPPED   = "shipped"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"


class UserRole(Enum):
    CUSTOMER = "customer"
    ADMIN    = "admin"


# --- Kivételek ---

class InsufficientStockError(Exception):
    pass

class InvalidDiscountError(Exception):
    pass

class UnauthorizedActionError(Exception):
    pass


# --- Termék ---

class Product:
    def __init__(self, product_id: str, name: str, price: float, stock: int):
        if price < 0:
            raise ValueError(f"Az ár nem lehet negatív: {price}")
        if stock < 0:
            raise ValueError(f"A készlet nem lehet negatív: {stock}")
        self.product_id = product_id
        self.name       = name
        self.price      = price
        self.stock      = stock

    def reduce_stock(self, quantity: int) -> None:
        if quantity <= 0:
            raise ValueError("A mennyiségnek pozitívnak kell lennie.")
        if quantity > self.stock:
            raise InsufficientStockError(
                f"Nincs elegendő készlet '{self.name}' termékből. "
                f"Igényelt: {quantity}, elérhető: {self.stock}."
            )
        self.stock -= quantity

    def restock(self, quantity: int) -> None:
        if quantity <= 0:
            raise ValueError("A feltöltési mennyiségnek pozitívnak kell lennie.")
        self.stock += quantity

    def apply_discount(self, percent: float) -> float:
        if not (0 < percent <= 100):
            raise InvalidDiscountError(
                f"A kedvezmény mértéke 0 és 100 közé kell essen, kapott: {percent}."
            )
        return round(self.price * (1 - percent / 100), 2)

    def __repr__(self) -> str:
        return f"Product({self.product_id!r}, {self.name!r}, {self.price}, stock={self.stock})"


# --- Rendelési tétel ---

class OrderItem:
    def __init__(self, product: Product, quantity: int, unit_price: float):
        if quantity <= 0:
            raise ValueError("A mennyiség legalább 1 kell legyen.")
        self.product    = product
        self.quantity   = quantity
        self.unit_price = unit_price

    @property
    def subtotal(self) -> float:
        return round(self.unit_price * self.quantity, 2)

    def __repr__(self) -> str:
        return (
            f"OrderItem(product={self.product.name!r}, "
            f"qty={self.quantity}, unit_price={self.unit_price})"
        )


# --- Rendelés ---

class Order:
    def __init__(self, order_id: str, customer_name: str):
        self.order_id      = order_id
        self.customer_name = customer_name
        self.items         : list[OrderItem] = []
        self.status        = OrderStatus.PENDING
        self.created_at    = datetime.now()
        self.updated_at    = datetime.now()

    def add_item(self, product: Product, quantity: int,
                 discount_percent: float = 0.0) -> None:
        if self.status != OrderStatus.PENDING:
            raise ValueError(
                f"Lezárt rendeléshez ({self.status.value}) nem adható hozzá tétel."
            )
        unit_price = (
            product.apply_discount(discount_percent)
            if discount_percent > 0
            else product.price
        )
        product.reduce_stock(quantity)
        self.items.append(OrderItem(product, quantity, unit_price))
        self.updated_at = datetime.now()

    def remove_item(self, product_id: str) -> None:
        for item in self.items:
            if item.product.product_id == product_id:
                item.product.restock(item.quantity)
                self.items.remove(item)
                self.updated_at = datetime.now()
                return
        raise ValueError(f"Nem található termék ezzel az azonosítóval: {product_id}")

    def get_total(self) -> float:
        return round(sum(item.subtotal for item in self.items), 2)

    def get_item_count(self) -> int:
        return sum(item.quantity for item in self.items)

    def advance_status(self) -> OrderStatus:
        transitions = {
            OrderStatus.PENDING:   OrderStatus.CONFIRMED,
            OrderStatus.CONFIRMED: OrderStatus.SHIPPED,
            OrderStatus.SHIPPED:   OrderStatus.DELIVERED,
        }
        if self.status not in transitions:
            raise ValueError(
                f"A(z) '{self.status.value}' státuszból nem lehet továbblépni."
            )
        self.status     = transitions[self.status]
        self.updated_at = datetime.now()
        return self.status

    def cancel(self) -> None:
        if self.status in (OrderStatus.DELIVERED, OrderStatus.CANCELLED):
            raise ValueError(
                f"A(z) '{self.status.value}' státuszú rendelés nem mondható le."
            )
        for item in self.items:
            item.product.restock(item.quantity)
        self.status     = OrderStatus.CANCELLED
        self.updated_at = datetime.now()

    def summary(self) -> dict:
        return {
            "order_id":      self.order_id,
            "customer":      self.customer_name,
            "status":        self.status.value,
            "item_count":    self.get_item_count(),
            "total":         self.get_total(),
            "created_at":    self.created_at.isoformat(),
        }

    def __repr__(self) -> str:
        return (
            f"Order({self.order_id!r}, customer={self.customer_name!r}, "
            f"status={self.status.value!r}, total={self.get_total()})"
        )


# --- Rendeléskezelő (service réteg) ---

class OrderManager:
    def __init__(self):
        self._orders  : dict[str, Order]   = {}
        self._products: dict[str, Product] = {}

    def register_product(self, product: Product) -> None:
        if product.product_id in self._products:
            raise ValueError(
                f"Termék már regisztrálva van: {product.product_id}"
            )
        self._products[product.product_id] = product

    def create_order(self, order_id: str, customer_name: str) -> Order:
        if order_id in self._orders:
            raise ValueError(f"Rendelésszám már foglalt: {order_id}")
        order = Order(order_id, customer_name)
        self._orders[order_id] = order
        return order

    def get_order(self, order_id: str) -> Order:
        if order_id not in self._orders:
            raise KeyError(f"Nem található rendelés: {order_id}")
        return self._orders[order_id]

    def get_product(self, product_id: str) -> Product:
        if product_id not in self._products:
            raise KeyError(f"Nem található termék: {product_id}")
        return self._products[product_id]

    def list_orders_by_status(self, status: OrderStatus) -> list[Order]:
        return [o for o in self._orders.values() if o.status == status]

    def cancel_order(self, order_id: str, requesting_user_role: UserRole) -> None:
        if requesting_user_role != UserRole.ADMIN:
            raise UnauthorizedActionError(
                "Rendelés törlése csak adminisztrátor jogosultsággal lehetséges."
            )
        order = self.get_order(order_id)
        order.cancel()

    def get_revenue_report(self) -> dict:
        delivered = self.list_orders_by_status(OrderStatus.DELIVERED)
        total_revenue = sum(o.get_total() for o in delivered)
        return {
            "delivered_orders": len(delivered),
            "total_revenue":    round(total_revenue, 2),
            "average_order":    round(total_revenue / len(delivered), 2) if delivered else 0.0,
        }


# --- Főprogram (demo futtatáshoz) ---

if __name__ == "__main__":
    manager = OrderManager()

    # Termékek regisztrálása
    manager.register_product(Product("P001", "Mechanical Keyboard",  35990.0, 15))
    manager.register_product(Product("P002", "Wireless Mouse",       12490.0, 40))
    manager.register_product(Product("P003", "4K Monitor",          189990.0,  5))

    # Rendelés létrehozása
    order = manager.create_order("ORD-001", "Kovács Péter")
    kb  = manager.get_product("P001")
    mou = manager.get_product("P002")

    order.add_item(kb,  quantity=1)
    order.add_item(mou, quantity=2, discount_percent=10)

    print("Rendelés összesítő:", order.summary())
    print("Rendelés státusz előléptetése:", order.advance_status())

    # Admin törlés teszt
    try:
        manager.cancel_order("ORD-001", requesting_user_role=UserRole.CUSTOMER)
    except UnauthorizedActionError as e:
        print(f"Jogosultsági hiba: {e}")

    # Bevételi riport (üres, mert nincs DELIVERED rendelés még)
    print("Riport:", manager.get_revenue_report())
