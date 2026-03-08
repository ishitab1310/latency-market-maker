from exchange.order_book import OrderBook
from exchange.order import Order

book = OrderBook()

book.add_order(Order(1,"t1","buy",100,1))
book.add_order(Order(2,"t2","sell",101,1))

print("Best bid:", book.best_bid())
print("Best ask:", book.best_ask())