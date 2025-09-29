import time
import random

# Sample algorithm for a moving average crossover strategy on Ethereum
# This is a mock implementation and does not interact with the real blockchain.

class MockWallet:
    def __init__(self, balance):
        self.balance = balance

    def buy(self, token, amount):
        print(f"Buying {amount} of {token}")
        self.balance -= amount * random.uniform(0.8, 1.2)  # Simulate price fluctuation

    def sell(self, token, amount):
        print(f"Selling {amount} of {token}")
        self.balance += amount * random.uniform(0.8, 1.2)  # Simulate price fluctuation

    def get_balance(self):
        return self.balance

# Function to calculate simple moving average
def moving_average(prices, window):
    return sum(prices[-window:]) / window if len(prices) >= window else None

# Main trading strategy
class TradingStrategy:
    def __init__(self, wallet, token, short_window, long_window):
        self.wallet = wallet
        self.token = token
        self.short_window = short_window
        self.long_window = long_window
        self.prices = []
        self.position = 0  # 1 for holding, -1 for short, 0 for none

    def update_price(self, price):
        self.prices.append(price)
        if len(self.prices) > self.long_window:
            self.prices.pop(0)

    def check_trade_signal(self):
        short_ma = moving_average(self.prices, self.short_window)
        long_ma = moving_average(self.prices, self.long_window)
        
        if short_ma and long_ma:
            if short_ma > long_ma and self.position <= 0:
                self.buy()
            elif short_ma < long_ma and self.position >= 0:
                self.sell()

    def buy(self):
        amount = 1  # Define the amount to buy
        print("Signal: Buy")
        self.wallet.buy(self.token, amount)
        self.position = 1  # Now holding the token

    def sell(self):
        amount = 1  # Define the amount to sell
        print("Signal: Sell")
        self.wallet.sell(self.token, amount)
        self.position = 0  # No longer holding the token

# Example usage
if __name__ == '__main__':
    wallet = MockWallet(balance=1000)  # Starting balance
    strategy = TradingStrategy(wallet, 'ERC20', short_window=5, long_window=10)

    # Simulate price updates
    for _ in range(20):
        new_price = random.uniform(1, 10)  # Mock price
        strategy.update_price(new_price)
        strategy.check_trade_signal()
        print(f"Current Balance: {wallet.get_balance()}")
        time.sleep(1)  # Simulate time delay between price updates