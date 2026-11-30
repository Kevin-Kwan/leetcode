class Cashier(object):

    def __init__(self, n, discount, products, prices):
        """
        :type n: int
        :type discount: int
        :type products: List[int]
        :type prices: List[int]
        """
        self.n = n
        self.discount = discount
        self.priceMap = dict(zip(products, prices))
        self.customerCount = 0

    def getBill(self, product, amount):
        """
        :type product: List[int]
        :type amount: List[int]
        :rtype: float
        """
        self.customerCount+=1
        bill = sum(self.priceMap[p]*a for p, a in zip(product, amount))
        if self.customerCount%self.n==0:
            bill*=((100.0 - self.discount) / 100.0)
        return float(bill)

        


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)
