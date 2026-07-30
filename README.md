# 📊 Customer Support Analytics Dashboard

## 📌 Project Overview

This project analyzes customer support ticket data to identify trends affecting customer service performance. The goal is to uncover SLA bottlenecks, evaluate agent performance, understand customer satisfaction, and provide actionable business insights through an interactive Streamlit dashboard.

The analysis is based on approximately 5,000 customer support tickets and includes data cleaning, exploratory data analysis (EDA), business-focused insights, and dashboard visualization.

---

## 🎯 Objectives

- Analyze customer support ticket data.
- Identify categories and regions with high SLA breach rates.
- Study the relationship between ticket priority and resolution time.
- Evaluate agent performance.
- Identify customers with frequent reopened tickets or low CSAT scores.
- Build an interactive dashboard for business users.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Data Analysis |
| Pandas | Data Cleaning & Manipulation |
| NumPy | Numerical Operations |
| Matplotlib | Data Visualization |
| Seaborn | Statistical Visualization |
| Plotly | Interactive Charts |
| Streamlit | Dashboard Development |

---

## 📂 Project Structure

```text
Customer-Support-Analytics/
│
├── data/
│   └── customer_tickets.csv
│
├── notebook/
│   └── analysis.ipynb
│
├── app.py
├── BUSINESS_ANSWERS.md
├── requirements.txt
├── README.md
└── screenshots/ (optional)
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/customer-support-analytics.git
```

### 2. Navigate to the project

```bash
cd customer-support-analytics
```

### 3. Install the required libraries

```bash
pip install -r requirements.txt
```

### 4. Run the dashboard

```bash
streamlit run app.py
```

---

## 📈 Dashboard Features

### 📌 KPI Cards

- Total Tickets
- Total Customers
- Total Agents
- Average CSAT Score
- SLA Breach Rate

### 🎛️ Interactive Filters

- Region
- Priority
- Support Channel

### 📊 Visualizations

- Ticket Status Distribution
- Support Channel Distribution
- Ticket Category Distribution
- Priority Distribution
- Average Resolution Time by Priority
- Average CSAT Score by Support Channel
- Region-wise Ticket Distribution
- SLA Breach Rate by Category
- SLA Breach Rate by Region
- Agent Performance Analysis
- Dataset Preview

---

## 🔍 Business Insights

The analysis identified several important findings:

- **Account Access** has the highest SLA breach rate among all ticket categories.
- The **South** region records the highest SLA breach rate.
- Higher-priority tickets are generally resolved faster than lower-priority tickets.
- **AGENT_07** shows the largest deviation in average resolution time compared to other agents.
- Some customers repeatedly reopen tickets and have lower CSAT scores, indicating recurring support issues.
- Tracking the **weekly SLA breach rate** can help identify operational problems before they significantly affect customer satisfaction.

---

## 🧹 Data Cleaning

The dataset was cleaned before analysis by:

- Removing duplicate records.
- Removing invalid records with negative resolution times.
- Converting date columns into datetime format.
- Preserving missing values for unresolved tickets because they represent valid business scenarios.

---

## 🚀 Future Improvements

- Add time-series analysis for weekly and monthly trends.
- Predict SLA breaches using machine learning models.
- Build a real-time dashboard connected to a live database.
- Add customer segmentation and agent-level drill-down analysis.
- Include automated alerts for increasing SLA breach rates.

---

## 📄 Deliverables

- ✅ Data Cleaning & Exploratory Data Analysis
- ✅ Business Answers (`BUSINESS_ANSWERS.md`)
- ✅ Interactive Streamlit Dashboard
- ✅ GitHub Repository
- ✅ Live Dashboard Deployment
- ✅ Screen Recording (Loom)

---


## 👩‍💻 Author

**Sharanya **

Bachelor of Engineering (Information Science and Engineering)

Aspiring Data Analyst | Python | SQL | Power BI | Data Visualization

Github: https://github.com/Sharanya0209

LinkedIn: https://www.linkedin.com/in/sharanya-devadiga-4baa9630b

## 🔗 Live Dashboard

## 🔗 Live Dashboard

[Customer Support Analytics Dashboard](https://customer-support-analytics-mxv6gzpuqetwswhypgawfu.streamlit.app/)
