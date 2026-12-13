import yfinance as yf
from datetime import datetime

COMPANY = yf.Ticker("META")
FINANCIAL_FIELD_ALIASES = {
    # Tekuća imovina i gotovina
    "current_assets": ["current_assets", "total_current_assets"],
    "cash_equivalents": ["cash_and_cash_equivalents"],
    "short_term_investments": [
        "other_short_term_investments",
        "short_term_investments",
        "marketable_securities",
    ],
    "cash_and_investments": [
        "cash_cash_equivalents_and_short_term_investments",
        "cash_and_short_term_investments",
    ],
    "restricted_cash": ["restricted_cash"],
    # Tekuće obaveze i kratkoročni dug
    "current_liabilities": ["current_liabilities", "total_current_liabilities"],
    "current_debt_and_leases": ["current_debt_and_capital_lease_obligation"],
    "current_debt": ["current_debt"],
    "current_lease": ["current_capital_lease_obligation"],
    # Bilans uspeha
    "total_revenue": ["total_revenue", "operating_revenue"],
    "ebit": ["total_operating_income_as_reported", "operating_income", "ebit"],
    "unusual_items": ["total_unusual_items"],
    "depreciation_and_amortization": [
        "depreciation_and_amortization",
        "depreciation_amortization_depletion",
        "reconciled_depreciation",
    ],
    "capital_expenditure": ["capital_expenditure", "purchase_of_ppe"],
    "tax_provision": ["tax_provision"],
    "pretax_income": ["pretax_income"],
    "interest_expense": ["interest_expense", "interest_expense_non_operating"],
    # Dug i prelaz sa EV na equity
    "equity_investments": ["long_term_equity_investment"],
    "pension_assets": ["defined_pension_benefit"],
    "preferred_stock": ["preferred_stock_equity"],
    "minority_interest": ["minority_interest"],
    "pension_liabilities": [
        "non_current_pension_and_other_postretirement_benefit_plans"
    ],
}

CURRENCY_RISK_FREE = {
    "EUR": ("Germany", "DE"),
    "USD": ("United States", "US"),
    "GBP": ("United Kingdom", "GB"),
    "JPY": ("Japan", "JP"),
    "CHF": ("Switzerland", "CH"),
    "CAD": ("Canada", "CA"),
    "AUD": ("Australia", "AU"),
    "SEK": ("Sweden", "SE"),
    "NOK": ("Norway", "NO"),
    "DKK": ("Denmark", "DK"),
    "PLN": ("Poland", "PL"),
    "CZK": ("Czech Republic", "CZ"),
    "HUF": ("Hungary", "HU"),
    "KRW": ("Korea", "KR"),
    "INR": ("India", "IN"),
    "MXN": ("Mexico", "MX"),
}

CURRENCY_IMF_CODE = {
    "USD": "USA",
    "EUR": "EURO",
    "GBP": "GBR",
    "JPY": "JPN",
    "CHF": "CHE",
    "CAD": "CAN",
    "AUD": "AUS",
    "SEK": "SWE",
    "NOK": "NOR",
    "DKK": "DNK",
    "PLN": "POL",
    "CZK": "CZE",
    "HUF": "HUN",
    "KRW": "KOR",
    "INR": "IND",
    "MXN": "MEX",
    "CNY": "CHN",
    "HKD": "HKG",
    "TWD": "TWN",
    "SGD": "SGP",
    "BRL": "BRA",
    "TRY": "TUR",
    "ZAR": "ZAF",
    "IDR": "IDN",
    "THB": "THA",
    "MYR": "MYS",
    "SAR": "SAU",
    "ILS": "ISR",
}

CURRENT_YEAR = datetime.now().year

PERIOD_LABELS = {
    "0q": "Current Quarter",
    "+1q": "Next Quarter",
    "0y": f"Current Year ({CURRENT_YEAR})",
    "+1y": f"Next Year ({CURRENT_YEAR + 1})",
}

COLORS = {
    "red": "#B22222",
    "blue": "#0070BB",
    "green": "#004525",
    "gray": "#9E9E9E",
}

COLOR_RATINGS = {
    "Strong Buy": "#004525",
    "Buy": "#03C03C",
    "Hold": "#E4D00A",
    "Underperform": "#CC5500",
    "Strong Sell": "#B22222",
}
