# FCFF DCF Model

A discounted cash flow (DCF) model in Python that estimates the intrinsic value of a company's stock using the FCFF (free cash flow to the firm) approach, following the methodology of Professor Aswath Damodaran (NYU Stern).

Type a ticker, write your five-year projections, run the notebook and get an implied share price, a margin of safety and a multiples check against the market. A second notebook shows what analysts expect for the same company.

## Features

- **Financial statements** pulled automatically from Yahoo Finance, cleaned and mapped to consistent field names
- **Risk-free rate** from the 10-year government bond minus the country default spread, or from the inflation differential for currencies without a reliable government bond
- **Equity risk premium** from Damodaran's monthly implied ERP and **country risk premium** from his country table
- **Bottom-up beta** from Damodaran's industry betas, corrected for cash and relevered for the company's debt
- **Cost of debt** from an actual rating, or a synthetic rating based on interest coverage, with fallbacks for companies with no debt or negative EBIT
- **Tax rate** pooled over the last three profitable years, with fallbacks
- **Terminal value** with reinvestment tied to growth through ROIC (Damodaran's consistent approach)
- **Equity bridge** with cash, debt, cross holdings, minority interests, preferred stock and unfunded pensions
- **Multiples check** comparing market, DCF and terminal EV/Sales, EV/EBITDA and EV/EBIT
- **Analyst consensus** in a separate notebook: revenue and EPS estimates, earnings surprises, EPS revisions, price targets and recommendations

## How it works

```
FCFF        = EBIT × (1 − t) + D&A − capex − ΔNCWC
WACC        = Ke × E/(D+E) + Kd × (1 − t) × D/(D+E)
Ke          = rf + β × ERP + CRP
TV          = NOPAT(n) × (1 + g) × (1 − g / ROIC) / (WACC − g)
EV          = Σ PV(FCFF) + PV(TV)
Equity      = EV + cash + cross holdings − debt − preferred − minority interest − unfunded pension
Share price = Equity / shares outstanding
```

## Project structure

```
code/
  dcf.ipynb            the DCF model
  analyst_data.ipynb   analyst estimates, price targets and recommendations
  variables.py         company ticker, field aliases, currency mappings, chart colors
utils/
  financials.py        safe_get: reads the first available column from a list of aliases
  formatting.py        format_value and calculate_scale: print numbers as 1.23B, 456.00M
data/                  Damodaran data files (not included, see below)
requirements.txt       Python packages
```

## Setup

1. Clone the repository and create a virtual environment:
   ```
   git clone https://github.com/miliczivojin/fcff-dcf-model.git
   cd fcff-dcf-model
   python -m venv .venv
   ```
2. Install the packages:
   ```
   pip install -r requirements.txt
   ```
3. Add the Damodaran data files to the `data/` folder:
   - `damodaran_companies.csv`: companies with their Damodaran industry
   - `damodaran_industry_betas.csv`: unlevered betas by industry

   These files are not included in the repository. They are built from Damodaran's public datasets (Data section of his website).
4. Open the notebooks with the project root on the Python path, so they can import `utils`. PyCharm does this automatically. With plain Jupyter, start it from the project root:
   ```
   # Windows (PowerShell)
   $env:PYTHONPATH = "$PWD"; jupyter notebook

   # macOS / Linux
   PYTHONPATH="$PWD" jupyter notebook
   ```
   The DCF notebook reads data from relative paths (`../data/`), so it must run from the `code/` folder, which Jupyter does by default.

## Usage

1. Set the company in `code/variables.py`, using the Yahoo Finance ticker:
   ```python
   COMPANY = yf.Ticker("META")
   ```
2. Write your projections in the projections cell of `dcf.ipynb` (`df_proj`): revenue growth, EBIT margin, D&A and capex as a share of revenue, for each of the five forecast years.
3. Run all cells in order (Restart & Run All).
4. Review the checks at the end: terminal value share, terminal ROIC and the multiples table.
5. Optionally run `analyst_data.ipynb` for the same company to compare your implied share price with analyst price targets.

Projections are the most important input. The model reads the numbers, but it does not understand the business: read the annual report (10-K) before writing them, including the notes on leases, debt and off-balance-sheet obligations.

## Data availability

Both notebooks depend on what Yahoo Finance publishes for a ticker. Coverage is best for US-listed companies. For some companies, mostly smaller or listed outside the US, parts of the data are missing: analyst estimates, earnings history, upgrades and downgrades, or some financial statement items. The affected cells print an error message instead of a chart or a number, and the rest of the notebook keeps running.

## Data sources

| Source | Used for |
|---|---|
| [Yahoo Finance](https://finance.yahoo.com/) via [yfinance](https://github.com/ranaroussi/yfinance) | financial statements, prices, shares outstanding, exchange rates, analyst estimates |
| [Aswath Damodaran, NYU Stern](https://pages.stern.nyu.edu/~adamodar/) | implied ERP, country risk premiums, rating spreads, industry betas |
| [FRED, Federal Reserve Bank of St. Louis](https://fred.stlouisfed.org/) | 10-year government bond yields |
| [IMF DataMapper](https://www.imf.org/external/datamapper) | inflation forecasts |

Yahoo Finance data is for personal and educational use only.

## Limitations

- Not suitable for banks and insurance companies, where debt is part of operations.
- Companies with negative EBIT or heavy investment need manual projections and, where available, an actual credit rating.
- Off-balance-sheet obligations, employee stock options and cross holdings at market value are not captured automatically.
- Analyst data is not available for every company (see Data availability).

## Disclaimer

This project is for educational purposes only and is not investment advice.

## Author

Živojin Milić
