class StockSpanner:

    def __init__(self):
        self.prices = []

    def next(self, price: int) -> int:
        res = 0
        self.prices.append(price)
        for i in range(len(self.prices) - 1, -1, -1):
            if self.prices[i] <= price:
                res += 1
            else:
                return res
        return res

# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)