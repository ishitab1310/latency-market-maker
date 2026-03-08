from exchange.order import Order

order = Order(
    order_id=1,
    trader_id="agent1",
    side="buy",
    price=100,
    quantity=0.5
)

print(order)