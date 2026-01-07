
# Performance & Growth Formulas
import numpy as np

class InvestmentPerformance:
    @staticmethod
    def total_return(beginning_value, ending_value, income=0):
        """Total Return: (Ending Value - Beginning Value + Income) / Beginning Value"""
        return ((ending_value - beginning_value + income) / beginning_value) * 100
    
    @staticmethod
    def rule_of_72(annual_return):
        """Rule of 72: Years to double = 72 / Annual Return Rate"""
        return 72 / annual_return if annual_return > 0 else float('inf')
    
    @staticmethod
    def cagr(beginning_value, ending_value, years):
        """Compound Annual Growth Rate"""
        return ((ending_value / beginning_value) ** (1/years) - 1) * 100
    
    @staticmethod
    def future_value(present_value, rate, periods):
        """Future Value with Compound Interest"""
        return present_value * (1 + rate/100) ** periods

# Example: Portfolio Analysis
portfolio_data = {
    'SHLD': {'beginning': 10000, 'ending': 14000, 'dividends': 500},
    'XLK': {'beginning': 7500, 'ending': 9000, 'dividends': 300},
    'BLOK': {'beginning': 3750, 'ending': 4500, 'dividends': 150}
}

for stock, data in portfolio_data.items():
    tr = InvestmentPerformance.total_return(
        data['beginning'], 
        data['ending'], 
        data['dividends']
    )
    print(f"{stock} Total Return: {tr:.2f}%")