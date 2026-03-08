from exchange.matching_engine import MatchingEngine
from exchange.order import Order

engine = MatchingEngine()

engine.process_order(Order(1,"t1","buy",100,1))
engine.process_order(Order(2,"t2","sell",99,1))

print("Trades:", engine.trades)