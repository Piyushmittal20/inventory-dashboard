# 📦 Inventory Intelligence Dashboard

A professional, interactive inventory management dashboard built with **Streamlit**, **Plotly**, and **TextBlob**. Track stock health, get reorder alerts, and analyze supplier/customer feedback sentiment — all in one local web app.

---

## 🧱 Project Structure

```
inventory-dashboard/
├── app.py                     # Main Streamlit application
├── generate_data.py            # Script to (re)generate synthetic sample data
├── requirements.txt             # Python dependencies
├── README.md                    # This file
├── data/
│   └── inventory_data.csv       # Sample inventory dataset (96 SKUs)
└── utils/
    ├── __init__.py
    └── sentiment_analysis.py    # TextBlob sentiment helper functions
```

---

## ✨ Features

- **Stock Overview** – stock quantity by category, inventory value treemap, stock status breakdown, top-selling products, price vs. stock bubble chart
- **Reorder Alerts** – automatically flags Low Stock / Out of Stock SKUs, current stock vs. reorder level chart, downloadable reorder CSV
- **Sentiment Analysis** – TextBlob-powered polarity/subjectivity scoring on supplier and customer feedback, sentiment by category & supplier, filterable feedback table
- **Raw Data Explorer** – full filterable dataset with CSV export
- **Sidebar filters** – category, supplier, stock status, and price range, all live-updating every chart and KPI

---

## ✅ Prerequisites

- Python 3.9–3.12 installed ([python.org](https://www.python.org/downloads/))
- VS Code installed ([code.visualstudio.com](https://code.visualstudio.com/))
- The **Python extension** for VS Code (search "Python" by Microsoft in the Extensions panel)

---

## 🚀 Step-by-Step: Run in VS Code

### 1. Unzip and open the project
- Extract `inventory-dashboard.zip` anywhere on your machine (e.g. `Desktop\inventory-dashboard`)
- Open VS Code → **File > Open Folder** → select the `inventory-dashboard` folder

### 2. Open a terminal in VS Code
- Menu: **Terminal > New Terminal** (or `` Ctrl+` ``)
- Confirm you're in the project folder — the prompt should show `inventory-dashboard>`

### 3. Create a virtual environment (recommended)
```bash
python -m venv venv
```

Activate it:
- **Windows (PowerShell)**:
  ```bash
  venv\Scripts\Activate.ps1
  ```
  > If you get an execution policy error, run PowerShell as Administrator once and execute:
  > `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`
- **Windows (cmd.exe)**:
  ```bash
  venv\Scripts\activate.bat
  ```
- **macOS/Linux**:
  ```bash
  source venv/bin/activate
  ```

You should now see `(venv)` at the start of your terminal prompt.

### 4. Install dependencies
```bash
pip install -r requirements.txt
```

### 5. Download TextBlob's language corpora (one-time setup)
TextBlob needs NLTK corpora for sentiment analysis:
```bash
python -m textblob.download_corpora
```

### 6. (Optional) Regenerate the sample dataset
A ready-to-use dataset is already included at `data/inventory_data.csv`. If you want fresh randomized data:
```bash
python generate_data.py
```

### 7. Run the Streamlit app
```bash
streamlit run app.py
```

### 8. View it in your browser
Streamlit will automatically open your default browser to:
```
http://localhost:8501
```
If it doesn't open automatically, copy that URL into your browser manually.

### 9. Stop the app
Go back to the VS Code terminal and press `Ctrl+C`.

---

## 🔄 Using Your Own Data

Replace `data/inventory_data.csv` with your own file, keeping these columns (rename/adjust `app.py` if your column names differ):

| Column | Description |
|---|---|
| Product ID | Unique SKU identifier |
| Product Name | Name of the product |
| Category | Product category |
| Supplier | Supplier name |
| Stock Quantity | Current stock on hand |
| Reorder Level | Threshold that triggers a reorder alert |
| Unit Price (INR) | Price per unit |
| Inventory Value (INR) | Stock Quantity × Unit Price |
| Sales Last 30 Days | Units sold in the last 30 days |
| Lead Time (Days) | Supplier lead time |
| Last Restocked Date | Date of last restock (YYYY-MM-DD) |
| Customer/Supplier Feedback | Free-text feedback used for sentiment analysis |

---

## 🌐 Deploying to Streamlit Community Cloud

1. Push this project to a GitHub repo (e.g. under `Piyushmittal20`)
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Click **New app**, select your repo, branch, and set the main file to `app.py`
4. Deploy — Streamlit Cloud will install from `requirements.txt` automatically

---

## 🛠️ Troubleshooting

| Issue | Fix |
|---|---|
| `streamlit: command not found` | Ensure your venv is activated, then re-run `pip install -r requirements.txt` |
| TextBlob sentiment errors / missing corpora | Re-run `python -m textblob.download_corpora` |
| Port 8501 already in use | Run `streamlit run app.py --server.port 8502` |
| Blank/broken charts | Confirm `plotly` installed correctly: `pip show plotly` |

---

Built with ❤️ using Streamlit, Plotly & TextBlob.
