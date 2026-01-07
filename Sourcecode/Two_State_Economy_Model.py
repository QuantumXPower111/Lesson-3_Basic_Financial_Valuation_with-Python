# Two-State Economy Model

import numpy as np

class TwoStateEconomy:
    def __init__(self, current_price, up_state_price, down_state_price, up_probability):
        """
        Model a two-state economy for a financial asset
        """
        self.S0 = current_price
        self.Su = up_state_price
        self.Sd = down_state_price
        self.p = up_probability  # Probability of up state
        
    def expected_return(self):
        """Calculate expected return"""
        up_return = (self.Su - self.S0) / self.S0
        down_return = (self.Sd - self.S0) / self.S0
        return self.p * up_return + (1 - self.p) * down_return
    
    def volatility(self):
        """Calculate volatility (standard deviation of returns)"""
        up_return = (self.Su - self.S0) / self.S0
        down_return = (self.Sd - self.S0) / self.S0
        expected = self.expected_return()
        
        variance = self.p * (up_return - expected)**2 + (1 - self.p) * (down_return - expected)**2
        return np.sqrt(variance)
    
    def present_value(self, future_cash_flow, risk_free_rate):
        """Calculate present value of uncertain future cash flow"""
        expected_cf = self.p * future_cash_flow[0] + (1 - self.p) * future_cash_flow[1]
        discount_factor = 1 / (1 + risk_free_rate)
        return expected_cf * discount_factor

# Example: Modeling a stock
stock = TwoStateEconomy(
    current_price=100,
    up_state_price=150,  # Good state
    down_state_price=80, # Bad state
    up_probability=0.6   # 60% chance of good state
)

print(f"Expected Return: {stock.expected_return()*100:.2f}%")
print(f"Volatility: {stock.volatility()*100:.2f}%")