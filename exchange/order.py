from dataclasses import dataclass
import time

@dataclass
class Order:
    order_id: int
    trader_id: str
    side: str  # "buy" or "sell"
    price: float
    quantity: float
    timestamp: float = time.time()