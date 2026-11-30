class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n=n
        self.discount=discount
        self.item={products[i]:prices[i] for i in range(len(products))}
        self.count=0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.count+=1
        total=0
        for i in range(len(product)):
            p=self.item[product[i]]
            a=amount[i]
            total+=p*a
        if self.count%self.n==0:
            total=total*((100-self.discount)/100)
        return total

# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)