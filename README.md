<div align="center">
  <img src="images/banner.png" alt="Dashboard Banner" width="100%">
</div>

# 💸 Advanced Financial Intelligence System

<div align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white"/>
  <img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white"/>
  <img src="https://img.shields.io/badge/Plotly-239120?style=for-the-badge&logo=plotly&logoColor=white"/>
  <img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white"/>
</div>

---

A high-level, end-to-end Data Science project built to track, clean, analyze, and mathematically forecast expense behaviors. Demonstrating an enterprise-level ETL pipeline mapped to a dynamic Machine Learning UI, this project serves as a showcase of algorithmic anomaly detection, predictive forecasting, and interactive data visualization.

## 🚀 Overview
Unstructured financial logs are heavily prone to missing insights. This robust pipeline automatically transforms raw CSV arrays into a predictive engine. Built around highly mathematical integrations (using NumPy Linear Regressions and Z-Scores) rather than just simple sums, it addresses real-world FinTech challenges like:
- Algorithmic Outlier & Fraud Detection 
- Predictive Linear Budget Forecasting
- Deep Structural Composition tracking (Treemaps, Radar plots)

## ✨ Expert-Level Capabilities
- **Algorithmic Anomaly Detection**: Automatically scans transaction distributions and computes standard deviation `Z-Scores`. It mathematically isolates severe irregularities (σ > 2.0) dropping them into a security alert table to catch fraud or unrecognized overspending.
- **Predictive Trajectory AI**: Deploys `NumPy Poly1D Linear Regression` taking a 12-month historical lookback to train moving trends and automatically project exactly what the user is set to spend the immediate next month.
- **Dynamic ETL Data Engineering**: Built with `pandas` to organically type-cast text, aggressively purge dirty nulls, correct datetime formats, and engineer temporal variables.
- **Glassmorphism UI Engine**: A highly immersive `Streamlit` frontend operating on 3 distinct tabs (Core, Deep Analytics, AI & Security) utilizing animated cascading entrance frameworks, neon glowing metrics, and responsive sidebar budget dials.
- **Advanced Visualizations**:
   - `px.line_polar` & `px.treemap` deep dives into expenditure compositions.
   - Interactive `go.Gauge` monitoring target budgets vs active limits with live delta color tracking.

## 🏗️ Technical Architecture
```text
[ Data Synthesizer ] -----> [ Feature Engineering Pipeline ] --------> [ AI & Analytics Dashboard ]
generate_data.py            • Vector Date Casting                      app.py:
                            • Temporal Feature Injection               • Z-Score Anomaly Scan
                            • Null Aggression Targeting                • Numpy Linear Regression
```

## 📂 Repository Structure
```text
Expense-Tracker-App/
│
├── data/                  # Generates raw & cleaned pipeline `.csv` targets
├── images/                # Assets for README and banner graphics
├── notebooks/             # Exploratory Data Analysis (EDA) Jupyter notebooks
├── outputs/               # Future output storage for `.pkl` models/reports
├── src/                   # Core Python ETL Pipeline
│   ├── generate_data.py   # Synthetic data distribution engine
│   └── preprocess.py      # Pandas vector scripts
├── app.py                 # Streamlit frontend dashboard application
├── interview_preparation.md # Recruiter and AI tech-interview Q&A guide
├── README.md              # Project documentation
└── requirements.txt       # Version-locked dependencies
```

## 💻 Installation & Execution

**1. Clone the repository:**
```bash
git clone https://github.com/HarshalNavale45/Expense-Tracker-Data-Science.git
cd Expense-Tracker-Data-Science
```

**2. Setup Virtual Environment (Recommended):**
```bash
# For Windows
python -m venv venv
venv\Scripts\activate
```

**3. Install Dependencies:**
```bash
pip install -r requirements.txt
```

**4. Execute the Data Pipeline:**
```bash
python src/generate_data.py
python src/preprocess.py
```

**5. Launch the Intelligence Dashboard:**
```bash
streamlit run app.py
```

## 🤝 Project Roadmap
- [ ] **Live API Integration**: Migrate CSV architecture to a live Plaid or Bank API hook.
- [ ] **Deep Learning Models**: Upgrade the Linear Regression mapping into a Multivariate Time-Series `LSTM` model.
- [ ] **Automated Alerting**: Hook a twilio SMS push architecture to physical devices upon detection of a severe Z-Score mathematical anomaly.

---
<div align="center">
<i>Built and Maintained by HarshalNavale45 • Advanced Predictive Analytics</i>
</div>
