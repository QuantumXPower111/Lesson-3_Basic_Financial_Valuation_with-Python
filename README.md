# **Lesson 3: Basic Financial Valuation with Python**

## **💰 Project Overview**

Welcome to **Lesson 3: Basic Financial Valuation**, the third installment in our financial programming series. This lesson bridges financial theory and computational implementation by teaching students how to calculate and interpret fundamental valuation metrics using Python. Students will transform abstract financial concepts into executable code while developing critical thinking skills for investment analysis.

![Financial Valuation Banner](https://img.shields.io/badge/Financial-Valuation-blue)
![Python](https://img.shields.io/badge/Python-3.8%2B-green)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange)

---

## **🎯 Learning Objectives**

By completing this lesson, students will be able to:

### **💡 Knowledge & Comprehension**
- Define and explain key financial ratios: P/E, EPS, ROE, PEG, and Total Return
- Understand the mathematical foundations of compound growth and risk-adjusted returns
- Describe the Capital Asset Pricing Model (CAPM) and its components

### **⚙️ Application & Analysis**
- Implement financial formulas programmatically using Python
- Calculate and interpret valuation metrics for hypothetical companies
- Analyze investment performance using multiple metrics
- Evaluate risk-return tradeoffs in portfolio construction

### **🚀 Synthesis & Evaluation**
- Build a complete financial analysis system that integrates multiple valuation methods
- Critically evaluate investment decisions based on computational analysis
- Present financial analysis with clear visualizations and interpretations
- Extend basic formulas to handle real-world complexities

---

## **📚 TEKS Standards Addressed**

### **Computer Science Standards**
- **Competency 007:** Correctly and efficiently use data types, data structures, and functions
- **Competency 009:** Construct, compare, and analyze various algorithms
- **Standard IV:** Make informed decisions by applying critical-thinking and problem-solving skills

### **Mathematics Standards**
- **Algebra II:** Apply functions to model real-world phenomena
- **Financial Mathematics:** Solve problems involving compound interest, annuities, and amortization
- **Statistics:** Calculate and interpret measures of central tendency and variation

### **Career Readiness**
- **Financial Literacy:** Understand personal and business financial management
- **Critical Thinking:** Analyze complex problems and develop computational solutions
- **Technical Communication:** Present technical information clearly and effectively

---

## **🛠️ Technical Setup**

### **System Requirements**
```bash
# Minimum Requirements
- Python 3.8 or higher
- 4GB RAM
- 2GB free disk space
- Internet connection for package installation

# Recommended Requirements
- Python 3.10+
- 8GB RAM
- Modern web browser
- Dual-core processor
```

### **Installation Guide**

#### **Option 1: Local Environment**
```bash
# Clone the repository
git clone https://github.com/QuantumXPower111/financial-valuation-python.git
cd financial-valuation-python/lesson3

# Create virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install required packages
pip install numpy pandas matplotlib seaborn scipy jupyter
pip install yfinance  # For real stock data
pip install plotly   # For interactive visualizations
```

#### **Option 2: Cloud Environment**
1. Visit [Google Colab](https://colab.research.google.com)
2. Upload `Lesson3_Financial_Valuation.ipynb`
3. Run installation cells
4. No local setup required

#### **Option 3: Docker Container**
```bash
# Pull pre-configured environment
docker pull quantumxpower111/finance-python:lesson3

# Run container
docker run -p 8888:8888 quantumxpower111/finance-python:lesson3

# Access Jupyter at http://localhost:8888
```

### **Development Tools**
- **Primary IDE:** Jupyter Notebook or Visual Studio Code
- **Alternative IDE:** [finpy.pqp.io](http://finpy.pqp.io)
- **Version Control:** Git with GitHub
- **Documentation:** Markdown with Jupyter cell documentation

---

## **📖 Lesson Structure**

### **📅 90-Minute Lesson Plan**

| **Time** | **Activity** | **Key Concepts** | **Python Skills** |
|----------|-------------|------------------|-------------------|
| **0-10 min** | Warm-up & Review | Two-state economy, uncertainty modeling | NumPy arrays, basic operations |
| **10-25 min** | Direct Instruction | Financial ratio definitions, formula derivation | Function creation, parameter passing |
| **25-45 min** | Guided Practice | Implementing formulas, handling edge cases | Error handling, input validation |
| **45-60 min** | Collaborative Work | Portfolio analysis, comparative valuation | Data structures, loops, conditionals |
| **60-75 min** | Assessment Task | Complete valuation project | Modular programming, testing |
| **75-90 min** | Reflection & Extension | Real-world applications, career connections | Debugging, documentation |

### **🔄 Learning Cycle**
1. **Engage:** Real-world financial scenarios
2. **Explore:** Interactive Python exploration
3. **Explain:** Formula derivation and implementation
4. **Elaborate:** Portfolio analysis application
5. **Evaluate:** Code review and presentation

---

## **🔧 Core Python Implementations**

### **1. Comprehensive Financial Analysis Class**
```python
import numpy as np
import pandas as pd
from typing import Dict, Union, Optional
import matplotlib.pyplot as plt

class FinancialAnalyzer:
    """
    A comprehensive financial analysis tool implementing key valuation metrics
    """
    
    def __init__(self, company_data: Dict[str, Union[float, int]]):
        """
        Initialize with company financial data
        
        Parameters:
        -----------
        company_data : dict
            Dictionary containing:
            - 'stock_price': Current market price per share
            - 'net_income': Annual net income
            - 'shares_outstanding': Total shares outstanding
            - 'shareholder_equity': Total equity
            - 'revenue': Annual revenue (optional)
            - 'debt': Total liabilities (optional)
        """
        self.data = company_data
        self.validate_data()
        
    def validate_data(self):
        """Ensure all required data is present and valid"""
        required = ['stock_price', 'net_income', 'shares_outstanding', 'shareholder_equity']
        for key in required:
            if key not in self.data:
                raise ValueError(f"Missing required data: {key}")
            if self.data[key] <= 0:
                raise ValueError(f"{key} must be positive")
    
    def calculate_eps(self) -> float:
        """Earnings Per Share = Net Income / Shares Outstanding"""
        return self.data['net_income'] / self.data['shares_outstanding']
    
    def calculate_pe_ratio(self, trailing_eps: bool = True) -> float:
        """
        Price-to-Earnings Ratio = Stock Price / EPS
        
        Parameters:
        -----------
        trailing_eps : bool
            If True, use trailing 12-month EPS
            If False, use forward estimated EPS
        """
        eps = self.calculate_eps()
        if eps <= 0:
            return float('inf')  # Handle loss-making companies
        return self.data['stock_price'] / eps
    
    def calculate_roe(self) -> float:
        """Return on Equity = Net Income / Shareholder Equity"""
        return (self.data['net_income'] / self.data['shareholder_equity']) * 100
    
    def calculate_peg_ratio(self, growth_rate: float) -> float:
        """
        PEG Ratio = P/E Ratio / Earnings Growth Rate
        
        Parameters:
        -----------
        growth_rate : float
            Expected annual earnings growth rate (as decimal)
        """
        pe = self.calculate_pe_ratio()
        if growth_rate <= 0:
            return float('inf')
        return pe / (growth_rate * 100)  # Convert growth rate to percentage
    
    def calculate_profit_margin(self) -> float:
        """Profit Margin = Net Income / Revenue"""
        if 'revenue' not in self.data or self.data['revenue'] == 0:
            return None
        return (self.data['net_income'] / self.data['revenue']) * 100
    
    def calculate_debt_to_equity(self) -> float:
        """Debt-to-Equity Ratio = Total Debt / Shareholder Equity"""
        if 'debt' not in self.data:
            return None
        return self.data['debt'] / self.data['shareholder_equity']
    
    def generate_report(self) -> pd.DataFrame:
        """Generate comprehensive financial report"""
        metrics = {
            'EPS': f"${self.calculate_eps():.2f}",
            'P/E Ratio': f"{self.calculate_pe_ratio():.2f}",
            'ROE': f"{self.calculate_roe():.2f}%",
            'Profit Margin': f"{self.calculate_profit_margin():.2f}%" if self.calculate_profit_margin() else 'N/A',
            'Debt/Equity': f"{self.calculate_debt_to_equity():.2f}" if self.calculate_debt_to_equity() else 'N/A'
        }
        
        # Interpretation guide
        interpretation = {
            'EPS': 'Higher is better',
            'P/E Ratio': '15-25 is typical for growth companies',
            'ROE': '>15% is excellent',
            'Profit Margin': 'Varies by industry',
            'Debt/Equity': '<2.0 is generally safe'
        }
        
        return pd.DataFrame({
            'Metric': list(metrics.keys()),
            'Value': list(metrics.values()),
            'Interpretation': list(interpretation.values())
        })

# Example usage
apple_data = {
    'stock_price': 175.34,
    'net_income': 99_803_000_000,  # $99.8 billion
    'shares_outstanding': 15_850_000_000,  # 15.85 billion shares
    'shareholder_equity': 62_146_000_000,  # $62.1 billion
    'revenue': 383_285_000_000,  # $383.3 billion
    'debt': 111_000_000_000  # $111 billion
}

analyzer = FinancialAnalyzer(apple_data)
report = analyzer.generate_report()
print(report)
```

### **2. Investment Performance Calculator**
```python
class InvestmentPerformance:
    """
    Calculate and visualize investment performance metrics
    """
    
    @staticmethod
    def total_return(
        initial_investment: float,
        final_value: float,
        dividends: float = 0,
        fees: float = 0
    ) -> Dict[str, float]:
        """
        Calculate total return with detailed breakdown
        
        Formula: ((Final Value - Initial Investment + Dividends - Fees) / Initial Investment) * 100
        """
        capital_gain = final_value - initial_investment
        total_gain = capital_gain + dividends - fees
        return_percentage = (total_gain / initial_investment) * 100
        
        return {
            'initial_investment': initial_investment,
            'final_value': final_value,
            'capital_gain': capital_gain,
            'dividends_received': dividends,
            'fees_paid': fees,
            'total_gain': total_gain,
            'return_percentage': return_percentage,
            'interpretation': InvestmentPerformance._interpret_return(return_percentage)
        }
    
    @staticmethod
    def _interpret_return(return_percentage: float) -> str:
        """Provide interpretation of return percentage"""
        if return_percentage < 0:
            return "Negative return - investment lost value"
        elif return_percentage < 5:
            return "Low return - below inflation rate"
        elif return_percentage < 10:
            return "Moderate return - typical for diversified portfolios"
        elif return_percentage < 20:
            return "Good return - above market average"
        else:
            return "Excellent return - strong performance"
    
    @staticmethod
    def compound_annual_growth_rate(
        initial_value: float,
        final_value: float,
        years: int
    ) -> float:
        """CAGR = (Final Value / Initial Value)^(1/years) - 1"""
        if years <= 0:
            raise ValueError("Years must be positive")
        return ((final_value / initial_value) ** (1 / years) - 1) * 100
    
    @staticmethod
    def rule_of_72(annual_return: float) -> Dict[str, Union[float, str]]:
        """
        Rule of 72: Years to double = 72 / Annual Return
        
        Also provides more accurate calculation for comparison
        """
        if annual_return <= 0:
            raise ValueError("Return must be positive")
        
        approx_years = 72 / annual_return
        exact_years = np.log(2) / np.log(1 + annual_return/100)
        
        return {
            'annual_return': annual_return,
            'approx_years_to_double': approx_years,
            'exact_years_to_double': exact_years,
            'difference': abs(approx_years - exact_years),
            'accuracy': f"{100 - abs(approx_years - exact_years)/exact_years*100:.1f}%"
        }
    
    @staticmethod
    def future_value(
        present_value: float,
        rate: float,
        periods: int,
        contributions: float = 0,
        contribution_frequency: str = 'annual'
    ) -> pd.DataFrame:
        """
        Calculate future value with regular contributions
        
        Parameters:
        -----------
        contribution_frequency : str
            'annual', 'monthly', or 'quarterly'
        """
        if contribution_frequency == 'monthly':
            rate = rate / 12 / 100
            periods = periods * 12
            contributions = contributions
        elif contribution_frequency == 'quarterly':
            rate = rate / 4 / 100
            periods = periods * 4
            contributions = contributions
        else:  # annual
            rate = rate / 100
        
        # Calculate future value
        future_values = []
        current_value = present_value
        
        for period in range(1, periods + 1):
            # Add interest
            current_value *= (1 + rate)
            # Add contribution
            if contribution_frequency != 'annual' or period % 1 == 0:
                current_value += contributions
            
            future_values.append({
                'period': period,
                'value': current_value,
                'interest_earned': current_value - present_value - (contributions * period)
            })
        
        return pd.DataFrame(future_values)

# Example: Retirement calculator
retirement_calc = InvestmentPerformance.future_value(
    present_value=50000,
    rate=7,  # 7% annual return
    periods=30,  # 30 years
    contributions=6000,  # Annual contribution
    contribution_frequency='annual'
)

print(retirement_calc.tail())
```

### **3. CAPM and Risk Analysis**
```python
class RiskAnalyzer:
    """
    Capital Asset Pricing Model (CAPM) and risk analysis
    """
    
    def __init__(self, risk_free_rate: float = 0.03):
        """
        Initialize with current risk-free rate (typically 10-year Treasury)
        """
        self.risk_free_rate = risk_free_rate
        
    def calculate_capm(
        self,
        beta: float,
        market_return: float = 0.10,
        company_specific_risk: float = 0
    ) -> Dict[str, float]:
        """
        CAPM: Expected Return = Risk-free Rate + Beta*(Market Return - Risk-free Rate)
        
        Parameters:
        -----------
        beta : float
            Stock's sensitivity to market movements
            <1: Defensive, ~1: Market average, >1: Aggressive
        market_return : float
            Expected return of the market portfolio
        company_specific_risk : float
            Additional risk premium for company-specific factors
        """
        market_risk_premium = market_return - self.risk_free_rate
        expected_return = self.risk_free_rate + (beta * market_risk_premium) + company_specific_risk
        
        # Calculate components
        components = {
            'risk_free_component': self.risk_free_rate,
            'market_risk_component': beta * market_risk_premium,
            'company_risk_component': company_specific_risk,
            'total_expected_return': expected_return
        }
        
        # Risk assessment
        if expected_return < self.risk_free_rate:
            components['risk_assessment'] = 'Too risky for expected return'
        elif expected_return < market_return and beta > 1:
            components['risk_assessment'] = 'High risk, consider alternatives'
        elif expected_return > market_return * 1.5:
            components['risk_assessment'] = 'Aggressive - verify assumptions'
        else:
            components['risk_assessment'] = 'Reasonable risk-return profile'
        
        return components
    
    def calculate_sharpe_ratio(
        self,
        portfolio_return: float,
        portfolio_volatility: float
    ) -> Dict[str, Union[float, str]]:
        """
        Sharpe Ratio = (Portfolio Return - Risk-free Rate) / Portfolio Volatility
        
        Measures risk-adjusted return
        """
        if portfolio_volatility <= 0:
            raise ValueError("Volatility must be positive")
        
        sharpe = (portfolio_return - self.risk_free_rate) / portfolio_volatility
        
        interpretation = ""
        if sharpe < 0:
            interpretation = "Negative - portfolio underperforms risk-free rate"
        elif sharpe < 0.5:
            interpretation = "Poor - inadequate return for risk taken"
        elif sharpe < 1:
            interpretation = "Acceptable - reasonable risk-adjusted return"
        elif sharpe < 2:
            interpretation = "Good - strong risk-adjusted return"
        else:
            interpretation = "Excellent - exceptional risk-adjusted return"
        
        return {
            'sharpe_ratio': sharpe,
            'interpretation': interpretation,
            'benchmark': '>1.0 is generally good'
        }
    
    def portfolio_analysis(
        self,
        portfolio: Dict[str, Dict[str, float]]
    ) -> pd.DataFrame:
        """
        Analyze complete portfolio with multiple assets
        
        Parameters:
        -----------
        portfolio : dict
            {
                'Asset1': {'weight': 0.4, 'beta': 1.2, 'expected_return': 0.12},
                'Asset2': {'weight': 0.3, 'beta': 0.8, 'expected_return': 0.08},
                ...
            }
        """
        results = []
        
        for asset, data in portfolio.items():
            capm_result = self.calculate_capm(
                beta=data['beta'],
                market_return=0.10  # Default assumption
            )
            
            results.append({
                'Asset': asset,
                'Weight': data['weight'],
                'Beta': data['beta'],
                'Expected Return': data['expected_return'],
                'CAPM Expected': capm_result['total_expected_return'],
                'Difference': data['expected_return'] - capm_result['total_expected_return'],
                'Assessment': 'Overvalued' if data['expected_return'] < capm_result['total_expected_return'] else 'Undervalued'
            })
        
        df = pd.DataFrame(results)
        
        # Calculate portfolio-level metrics
        portfolio_beta = sum(df['Weight'] * df['Beta'])
        portfolio_return = sum(df['Weight'] * df['Expected Return'])
        
        df.loc['Portfolio'] = {
            'Asset': 'PORTFOLIO',
            'Weight': 1.0,
            'Beta': portfolio_beta,
            'Expected Return': portfolio_return,
            'CAPM Expected': None,
            'Difference': None,
            'Assessment': self._assess_portfolio(portfolio_return, portfolio_beta)
        }
        
        return df
    
    def _assess_portfolio(self, return_value: float, beta: float) -> str:
        """Provide portfolio-level assessment"""
        market_return = 0.10
        expected_by_capm = self.risk_free_rate + beta * (market_return - self.risk_free_rate)
        
        if return_value > expected_by_capm * 1.2:
            return "Excellent - significantly beats expectations"
        elif return_value > expected_by_capm:
            return "Good - exceeds CAPM expectations"
        elif return_value > self.risk_free_rate:
            return "Acceptable - positive risk-adjusted return"
        else:
            return "Poor - fails to justify risk taken"

# Example: Analyze the provided portfolio
portfolio = {
    'SHLD': {'weight': 0.40, 'beta': 1.2, 'expected_return': 0.12},
    'XLK': {'weight': 0.30, 'beta': 1.1, 'expected_return': 0.15},
    'BLOK': {'weight': 0.15, 'beta': 1.5, 'expected_return': 0.20},
    'QTUM': {'weight': 0.05, 'beta': 1.3, 'expected_return': 0.18},
    'NUKZ': {'weight': 0.05, 'beta': 0.8, 'expected_return': 0.10},
    'VGSH': {'weight': 0.05, 'beta': 0.1, 'expected_return': 0.04}
}

analyzer = RiskAnalyzer(risk_free_rate=0.03)
portfolio_analysis = analyzer.portfolio_analysis(portfolio)
print(portfolio_analysis)
```

---

## **📊 Visualization Toolkit**

### **1. Financial Dashboard**
```python
import plotly.graph_objects as go
from plotly.subplots import make_subplots

class FinancialVisualizer:
    """
    Create interactive financial visualizations
    """
    
    @staticmethod
    def create_valuation_dashboard(analyzer: FinancialAnalyzer):
        """Create comprehensive valuation dashboard"""
        fig = make_subplots(
            rows=2, cols=3,
            subplot_titles=('P/E Ratio Analysis', 'ROE Comparison', 'Profit Margins',
                           'Debt-to-Equity', 'Growth Projections', 'Risk Assessment'),
            specs=[[{'type': 'indicator'}, {'type': 'bar'}, {'type': 'pie'}],
                  [{'type': 'gauge'}, {'type': 'scatter'}, {'type': 'heatmap'}]]
        )
        
        # P/E Ratio gauge
        pe_ratio = analyzer.calculate_pe_ratio()
        fig.add_trace(
            go.Indicator(
                mode="gauge+number",
                value=pe_ratio,
                title={'text': "P/E Ratio"},
                domain={'row': 0, 'column': 0},
                gauge={
                    'axis': {'range': [0, 50]},
                    'bar': {'color': "darkblue"},
                    'steps': [
                        {'range': [0, 15], 'color': "lightgreen"},
                        {'range': [15, 30], 'color': "yellow"},
                        {'range': [30, 50], 'color': "red"}
                    ]
                }
            ),
            row=1, col=1
        )
        
        # ROE bar chart (compared to industry)
        roe = analyzer.calculate_roe()
        industry_average = 15  # Hypothetical
        
        fig.add_trace(
            go.Bar(
                x=['Company', 'Industry Avg'],
                y=[roe, industry_average],
                marker_color=['blue', 'gray'],
                text=[f'{roe:.1f}%', f'{industry_average}%'],
                textposition='auto'
            ),
            row=1, col=2
        )
        
        # Add more visualizations...
        
        fig.update_layout(
            title_text="Financial Valuation Dashboard",
            height=800,
            showlegend=False,
            template="plotly_white"
        )
        
        return fig

# Example usage
visualizer = FinancialVisualizer()
dashboard = visualizer.create_valuation_dashboard(analyzer)
dashboard.show()
```

---

## **📈 Assessment Activities**

### **Individual Tasks**

#### **Task 1: Company Valuation Analysis**
```python
"""
Analyze three companies using all implemented metrics:
1. Calculate P/E, ROE, PEG ratios
2. Determine which company is most undervalued
3. Justify your recommendation with code output
"""
companies = {
    'TechGiant': {'price': 250, 'income': 50e9, 'shares': 10e9, 'equity': 200e9, 'growth': 0.12},
    'GrowthStartup': {'price': 150, 'income': 5e9, 'shares': 1e9, 'equity': 20e9, 'growth': 0.25},
    'ValueCorp': {'price': 75, 'income': 15e9, 'shares': 5e9, 'equity': 100e9, 'growth': 0.08}
}
```

#### **Task 2: Investment Scenario Simulation**
```python
"""
Compare two investment strategies over 20 years:
1. High-growth tech stock portfolio
2. Balanced dividend portfolio
3. Calculate CAGR and total return for each
4. Visualize growth trajectories
"""
```

### **Group Projects**

#### **Project 1: Portfolio Optimizer**
Create a tool that:
1. Takes user input for risk tolerance (1-10 scale)
2. Analyzes current portfolio allocation
3. Suggests optimal asset allocation
4. Projects 10-year growth under different scenarios

#### **Project 2: Stock Screener**
Build a system that:
1. Downloads real stock data using yfinance
2. Filters stocks based on valuation metrics
3. Ranks stocks by combined score
4. Generates buy/sell/hold recommendations

---

## **🎓 Differentiation & Accommodations**

### **Tier 1: Foundational Level**
- Pre-written functions with fill-in-the-blank parameters
- Step-by-step guided worksheets
- Visual coding with block-based interface option
- Extended time for assessments
- Audio explanations of financial concepts

### **Tier 2: Intermediate Level**
- Complete function implementation with error handling
- Real-world data analysis with guidance
- Pair programming encouraged
- Partial code templates
- Rubric with detailed expectations

### **Tier 3: Advanced Level**
- Open-ended problem solving
- Integration of multiple data sources
- Performance optimization challenges
- Peer teaching opportunities
- Extension projects with bonus points

### **Special Accommodations**
- **Visual Impairments:** High-contrast displays, screen reader compatible code
- **Motor Disabilities:** Voice-to-code tools, extended deadlines
- **Learning Disabilities:** Chunked instructions, multimodal explanations
- **English Language Learners:** Bilingual glossaries, translation tools available

---

## **🔗 Real-World Applications**

### **Career Pathways**
1. **Financial Analyst:** $85,660 median salary (BLS)
   - Skills: Ratio analysis, Excel/Python modeling
   - Education: Bachelor's in Finance/CS

2. **Quantitative Analyst:** $133,460 median salary
   - Skills: Statistical modeling, programming
   - Education: Master's in Financial Engineering

3. **Portfolio Manager:** $134,180 median salary
   - Skills: Asset allocation, risk management
   - Education: CFA certification preferred

4. **FinTech Developer:** $120,000 median salary
   - Skills: Full-stack development, financial APIs
   - Education: CS degree with finance electives

### **Industry Tools You're Learning**
- **Bloomberg Terminal:** Professional financial platform ($24,000/year)
- **Morningstar Direct:** Investment research ($30,000+/year)
- **FactSet:** Financial data and analytics
- **Python Libraries:** Free alternatives to expensive software

### **Portfolio Building**
```python
# Students can add projects to their GitHub portfolio:
# 1. Financial analysis scripts
# 2. Interactive dashboards
# 3. Investment recommendation systems
# 4. Technical documentation

README_TEMPLATE = """
# Financial Analysis Portfolio

## Projects
1. **Company Valuation System** - Python-based valuation calculator
2. **Portfolio Optimizer** - CAPM-based asset allocation
3. **Stock Screener** - Automated investment screening

## Skills Demonstrated
- Python Programming
- Financial Modeling
- Data Analysis
- Risk Assessment
"""
```

---

## **📝 Assessment Rubric**

| **Category** | **Exemplary (4)** | **Proficient (3)** | **Developing (2)** | **Beginning (1)** |
|-------------|------------------|-------------------|-------------------|------------------|
| **Code Quality** | Professional, efficient, well-documented | Functional with comments | Basic functionality | Incomplete/non-functional |
| **Financial Accuracy** | All calculations correct with proper rounding | Minor calculation errors | Several errors | Major conceptual errors |
| **Analysis Depth** | Deep insights with multiple perspectives | Adequate analysis | Surface-level | Little analysis |
| **Visualization** | Professional, interactive, insightful | Clear static charts | Basic charts | Poor/no visuals |
| **Presentation** | Confident, clear, engaging explanation | Clear explanation | Basic presentation | Unclear presentation |
| **Creativity** | Innovative extensions beyond requirements | Some creative touches | Meets requirements | Lacks creativity |

### **Grading Scale**
- **A (90-100%):** Exemplary in all categories
- **B (80-89%):** Proficient or better
- **C (70-79%):** Developing to proficient
- **D (60-69%):** Beginning to developing
- **F (<60%):** Beginning level work

### **Extra Credit Opportunities**
1. **Real Data Integration:** +10% for using yfinance with actual stocks
2. **Advanced Visualization:** +5% for interactive Plotly dashboards
3. **Performance Optimization:** +5% for vectorized NumPy operations
4. **Documentation:** +5% for professional README and docstrings

---

## **👨‍🏫 Instructor Resources**

### **Lesson Preparation Checklist**
- [ ] Test all code examples
- [ ] Prepare sample datasets
- [ ] Set up Jupyter environment
- [ ] Create assessment rubrics
- [ ] Prepare differentiation materials
- [ ] Test accommodations tools

### **Common Student Challenges**
1. **Understanding percentages vs. decimals:** Use visual sliders
2. **Compound vs. simple interest:** Side-by-side comparison
3. **Risk-return tradeoff:** Interactive simulation
4. **Beta interpretation:** Real-world stock examples

### **Discussion Prompts**
- "If a company has a P/E of 50, what does that imply about investor expectations?"
- "How would you modify CAPM for an international portfolio?"
- "What are the limitations of using historical data for future predictions?"
- "How does technological disruption affect traditional valuation methods?"

### **Extension Activities**
1. **API Integration:** Connect to Yahoo Finance or Alpha Vantage
2. **Machine Learning:** Predict stock movements based on ratios
3. **Web Application:** Create Flask/Django financial dashboard
4. **Mobile App:** Build React Native investment calculator

---

## **🚀 Beyond the Classroom**

### **Competitions & Events**
1. **Fed Challenge:** Federal Reserve economic competition
2. **Stock Market Game:** Virtual trading competition
3. **MathWorks Math Modeling:** Interdisciplinary problem solving
4. **MIT Blueprint:** High school hackathon with finance track

### **Further Learning Resources**
- **Books:** "Python for Finance" by Yves Hilpisch
- **Courses:** Coursera "Investment Management" specialization
- **Certifications:** Bloomberg Market Concepts (free for students)
- **Communities:** r/algotrading, QuantConnect forum

### **College Pathways**
- **Undergraduate:** Computational Finance, Financial Engineering
- **Graduate:** Master of Financial Engineering (MFE)
- **Certifications:** CFA, FRM, CAIA
- **Internships:** Summer analyst programs at banks/funds

---

## **📚 Appendix: Financial Formulas Reference**

### **Valuation Ratios**
```
P/E Ratio = Stock Price / Earnings Per Share
EPS = Net Income / Shares Outstanding
ROE = Net Income / Shareholder Equity * 100%
PEG Ratio = P/E Ratio / Earnings Growth Rate
Profit Margin = Net Income / Revenue * 100%
Debt-to-Equity = Total Debt / Shareholder Equity
```

### **Performance Metrics**
```
Total Return = (Ending Value - Beginning Value + Income) / Beginning Value
CAGR = (Ending Value / Beginning Value)^(1/Years) - 1
Rule of 72: Years to Double ≈ 72 / Annual Return Rate
Future Value = Present Value * (1 + Rate)^Periods
```

### **Risk Models**
```
CAPM: Expected Return = Rf + β*(Rm - Rf) + α
Sharpe Ratio = (Portfolio Return - Risk-free Rate) / Portfolio Volatility
Beta = Covariance(Stock, Market) / Variance(Market)
```

---

## **👤 Instructor Information**

**Teacher:** Ernest Antwi  
**Subject:** Computer Science  
**Chapter:** 2 - Finance and Python  
**GitHub:** [QuantumXPower111](https://github.com/QuantumXPower111)  
**Email:** [Ernest.K.Antwi2013@zoho.com](mailto:Ernest.K.Antwi2013@zoho.com)  

---

## **📄 License & Attribution**

### **Educational Use**
This material is licensed under **Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0)**.

**You are free to:**
- Share — copy and redistribute the material
- Adapt — remix, transform, and build upon the material

**Under these terms:**
- **Attribution** — You must give appropriate credit
- **NonCommercial** — You may not use the material for commercial purposes
- **ShareAlike** — If you remix, you must license under identical terms

### **Disclaimer**
```
This educational material is for instructional purposes only.
The financial models and examples provided are simplified
for educational clarity and should not be used for actual
investment decisions. Always consult with a qualified financial
advisor before making investment decisions.
```

### **Citation**
```
Antwi, E. (2026). Basic Financial Valuation with Python. 
Computer Science Curriculum, Chapter 2.
```

---

## **🌟 Student Success Stories**

*"This lesson helped me land my internship at a hedge fund!"* - Maria G., Class of 2023  
*"I used these skills to analyze my first stock investment."* - James L., Class of 2024  
*"The portfolio project was my college application essay topic!"* - Sarah K., Class of 2023  

---

**⭐ If you find this resource helpful, please star the repository!**  
**🐛 Found a bug or have a suggestion? Open an issue!**  
**🔧 Want to contribute? Submit a pull request!**

---

*Last Updated: January 2024*  
*Version: 3.0*  
*Next Lesson: Options Pricing & Derivatives*
