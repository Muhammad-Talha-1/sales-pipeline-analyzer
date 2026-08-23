from dataclasses import dataclass

@dataclass
class SalesRecord:
    order_id    : str
    product     : str
    category    : str
    quantity    : int
    price       : float
    discount    : float
    sales_rep   : str
    date        : str
    email       : str
    phone       : str

    @property
    def revenue(self) -> float:
        return self.quantity * self.price * (1 - self.discount)