# WIL Backtesting Demo (Python + vectorbt)

This repository is a **Work-Integrated Learning (WIL)** starter project for
**minute-level algorithmic trading research** using Python and backtesting.

⚠️ **Important**  
This project is for **education and research only**.

- No live trading
- No brokerage accounts
- No financial advice

All results are based on **historical backtesting** and may not reflect real-world execution.

---

## 1. Prerequisites

### Supported platforms

- macOS (Intel or Apple Silicon)
- Windows 10/11
- Linux (x86_64)

### Required software

- **Miniconda (Python 3.11)**  
  Do **not** use Python 3.12.

Download Miniconda from the official site:  
https://docs.conda.io/en/latest/miniconda.html

---

## 2. Clone the project

Open a terminal (or _Anaconda Prompt_ on Windows):

```bash
git clone <YOUR_GITHUB_REPO_URL>
cd backtest_demo
```

---

## 3. Set up the Conda environment

### 3.1 Create the environment

From the project root:

```bash
conda env create -f environment.yml
```

This command will:

- create an isolated Conda environment named **`wil-bt`**
- install Python 3.11
- install all required libraries (numpy, pandas, vectorbt, etc.)

⏳ The first setup may take several minutes.

---

### 3.2 Activate the environment

```bash
conda activate wil-bt
```

Verify:

```bash
python -V
```

Expected output:

```text
Python 3.11.x
```

---

## 4. Project structure (important)

```
backtest_demo/
├── src/                 # Python source code
├── configs/             # Experiment configurations
├── data/
│   ├── examples/        # Example dataset provided (tracked)
│   ├── raw/             # Student-collected raw data (NOT tracked)
│   ├── processed/       # Student-processed data (NOT tracked)
│   └── metadata/        # Dataset descriptions (tracked)
├── results/             # Output figures/tables (NOT tracked)
├── environment.yml
├── .gitignore
└── README.md
```

### Key rules

- The **example dataset is provided** and tracked under `data/examples/`
- Students **must not commit**:

  - `data/raw/`
  - `data/processed/`
  - `results/`

- All experiments must be reproducible from **code + parameters**

---

## 5. Example dataset (provided)

This project includes a **preloaded example dataset**:

```text
data/examples/DAT_MT_AUDUSD_M1_202601.csv
```

This file:

- contains **1-minute AUD/USD OHLC data**
- allows all students to run experiments **without downloading data**
- ensures consistent results across machines

### Required CSV format

```text
timestamp,open,high,low,close
```

The example file already follows this format.

---

## 6. Run the backtest (recommended workflow)

### 6.1 Run with default example data (recommended)

No arguments are required:

```bash
python -m src.backtest
```

The script will automatically load:

```text
data/examples/DAT_MT_AUDUSD_M1_202601.csv
```

This will:

- load the example dataset
- run the baseline trading strategy
- print performance statistics
- open an interactive result plot in the browser

---

### 6.2 Run with a different local dataset

If you want to test another dataset:

```bash
python -m src.backtest --csv data/processed/my_audusd_1m.csv
```

---

### 6.3 Modify strategy parameters

You can adjust parameters via the command line:

```bash
python -m src.backtest \
  --tp 0.001 \
  --sl 0.001 \
  --fees 0.0001
```

Where:

- `tp` = take-profit threshold (fraction, e.g. 0.001 = 0.1%)
- `sl` = stop-loss threshold
- `fees` = transaction cost (fraction)

---

## 7. Baseline strategy (intentionally simple)

The baseline strategy is **not designed to be profitable**.

It uses:

- **Signal**: short-term momentum (`return > 0`)
- **Position**: long-only
- **Exit**: take-profit / stop-loss
- **Costs**: proportional transaction fee

Its purpose is to:

- demonstrate backtesting mechanics
- serve as a baseline for improvement
- highlight the impact of costs and over-trading

---

## 8. Expected WIL extensions

Students may be asked to:

- add **short selling** (`short_entries`, `short_exits`)
- reduce over-trading frequency
- test asymmetric TP / SL thresholds
- introduce volatility or trend filters
- evaluate sensitivity to transaction costs
- compare long-only vs short-only vs long–short strategies

---

## 9. Troubleshooting

### Conda command not found

- Restart the terminal
- On macOS/Linux:

  ```bash
  conda init
  ```

### Environment already exists

```bash
conda env remove -n wil-bt
conda env create -f environment.yml
```

### Wrong Python version

Ensure:

```bash
conda activate wil-bt
python -V
```

---

## 10. Disclaimer

This repository is provided for **educational purposes only**.
It does **not** constitute financial or investment advice.
No guarantees are made regarding strategy performance.

---

## 11. Supervision and support

For questions regarding:

- project scope
- research direction
- assessment expectations

Please contact the WIL supervisor.
