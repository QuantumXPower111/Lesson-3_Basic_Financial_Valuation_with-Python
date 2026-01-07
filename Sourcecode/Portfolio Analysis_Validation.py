# Portfolio Analysis & Validation
class PortfolioAnalyzer:
    def __init__(self, portfolio_weights, asset_data):
        """
        portfolio_weights: dict of {'ticker': weight}
        asset_data: dict of {'ticker': {'return': x, 'volatility': y, 'beta': z}}
        """
        self.weights = portfolio_weights
        self.data = asset_data
        
    def portfolio_return(self):
        """Calculate weighted average portfolio return"""
        total_return = 0
        for ticker, weight in self.weights.items():
            if ticker in self.data:
                total_return += weight * self.data[ticker]['return']
        return total_return
    
    def portfolio_volatility(self):
        """Calculate portfolio volatility (simplified)"""
        # For simplicity, assuming zero correlation
        variance = 0
        for ticker, weight in self.weights.items():
            if ticker in self.data:
                variance += (weight ** 2) * (self.data[ticker]['volatility'] ** 2)
        return np.sqrt(variance)
    
    def validate_portfolio(self, risk_free_rate=0.03, market_return=0.08):
        """
        Validate portfolio using Sharpe Ratio and CAPM
        """
        port_return = self.portfolio_return()
        port_vol = self.portfolio_volatility()
        
        # Sharpe Ratio: Risk-adjusted return
        sharpe_ratio = (port_return - risk_free_rate) / port_vol if port_vol > 0 else 0
        
        # Calculate portfolio beta (weighted average)
        port_beta = sum(
            self.weights[ticker] * self.data[ticker].get('beta', 1)
            for ticker in self.weights if ticker in self.data
        )
        
        # CAPM: Expected return = Risk-free + Beta*(Market - Risk-free)
        capm_return = risk_free_rate + port_beta * (market_return - risk_free_rate)
        
        return {
            'portfolio_return': port_return,
            'capm_expected_return': capm_return,
            'sharpe_ratio': sharpe_ratio,
            'portfolio_beta': port_beta,
            'validation': 'VALID' if port_return >= capm_return else 'NEEDS REVIEW'
        }

# Sample asset data (hypothetical)
asset_data = {
    'SHLD': {'return': 0.12, 'volatility': 0.20, 'beta': 1.2},
    'XLK': {'return': 0.15, 'volatility': 0.18, 'beta': 1.1},
    'BLOK': {'return': 0.20, 'volatility': 0.30, 'beta': 1.5},
    'QTUM': {'return': 0.18, 'volatility': 0.25, 'beta': 1.3},
    'NUKZ': {'return': 0.10, 'volatility': 0.15, 'beta': 0.8},
    'VGSH': {'return': 0.04, 'volatility': 0.05, 'beta': 0.1}
}

portfolio = PortfolioAnalyzer(portfolio_weights, asset_data)
results = portfolio.validate_portfolio()

print("Portfolio Analysis Results:")
for key, value in results.items():
    if isinstance(value, float):
        print(f"{key}: {value:.4f}")
    else:
        print(f"{key}: {value}")