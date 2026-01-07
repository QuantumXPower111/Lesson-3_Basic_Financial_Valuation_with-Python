# Basic Financial Metrics Calculator

class FinancialMetrics:
    def __init__(self, stock_price, net_income, shares_outstanding, equity):
        self.stock_price = stock_price
        self.net_income = net_income
        self.shares = shares_outstanding
        self.equity = equity
    
    def calculate_eps(self):
        """Earnings Per Share: Net Income / Outstanding Shares"""
        return self.net_income / self.shares
    
    def calculate_pe_ratio(self):
        """Price-to-Earnings Ratio: Stock Price / EPS"""
        eps = self.calculate_eps()
        return self.stock_price / eps if eps > 0 else float('inf')
    
    def calculate_roe(self):
        """Return on Equity: Net Income / Shareholder Equity"""
        return (self.net_income / self.equity) * 100 if self.equity > 0 else float('inf')
    
    def calculate_peg_ratio(self, growth_rate):
        """PEG Ratio: P/E Ratio / Earnings Growth Rate"""
        pe = self.calculate_pe_ratio()
        return pe / growth_rate if growth_rate > 0 else float('inf')

# Example usage
company = FinancialMetrics(
    stock_price=150,          # $150 per share
    net_income=10000000,      # $10 million
    shares_outstanding=5000000, # 5 million shares
    equity=80000000           # $80 million equity
)

print(f"EPS: ${company.calculate_eps():.2f}")
print(f"P/E Ratio: {company.calculate_pe_ratio():.2f}")
print(f"ROE: {company.calculate_roe():.2f}%")
print(f"PEG Ratio: {company.calculate_peg_ratio(15):.2f}")  # Assuming 15% growth