# Finance Data Analyst Project 💰📊

> Analyze and visualize your personal or simulated finance transactions with Python!

This project is a **Finance Data Analytics System** built using **Python**. It generates a **synthetic transaction dataset**, performs **spending analysis**, **fraud detection**, and produces **interactive graphs and reports**.

---

## Features ✨

* ✅ Generate realistic **synthetic transactions**
* ✅ Analyze **monthly spending trends**
* ✅ Summarize **category-wise** and **merchant-wise** spending
* ✅ Detect **suspicious/fraudulent transactions** automatically
* ✅ Save **graphs and CSV reports** in the output folder
* ✅ Fully **terminal-based** or can be enhanced with **interactive dashboards**
* ✅ Modular design for easy **extension to real-time data**

---

## Project Structure 📂

```
finance_project/
├── scripts/               # Python scripts
│   ├── generate_dataset.py # Generate synthetic dataset
│   └── analyze.py          # Analyze spending & detect fraud
├── data/                   # CSV dataset
│   └── transactions.csv
├── output/                 # Generated graphs & fraud CSV
├── README.md               # Project overview
```

---

## How It Works ⚡

1. **Generate Dataset**

   ```bash
   python3 scripts/generate_dataset.py
   ```

   * Creates `transactions.csv` in `data/`
   * Contains 300+ transactions with categories, merchants, payment modes

2. **Run Analysis**

   ```bash
   python3 scripts/analyze.py
   ```

   * Prints **monthly, category, and merchant spending** in Terminal
   * Detects **fraudulent transactions**
   * Saves **graphs** and **fraud CSV** in `output/`

3. **View Graphs**

   * On Mac:

     ```bash
     open output/monthly_spend.png
     open output/category_spend.png
     ```
   * On Linux:

     ```bash
     xdg-open output/monthly_spend.png
     xdg-open output/category_spend.png
     ```

---

## Optional Enhancements 🎨

* **Real-time updates**: Add new transactions continuously and update analysis automatically
* **Interactive Dashboard**: Use **Streamlit** or **Plotly Dash** for animated charts
* **Color-coded graphs**: Visualize spending per category with vibrant colors
* **Alerts**: Detect unusual spending and send notifications

---

## Screenshots / Sample Graphs 📸

| Monthly Spending                     | Category Spending                      |
| ------------------------------------ | -------------------------------------- |
| ![Monthly]<img width="640" height="480" alt="monthly_spend" src="https://github.com/user-attachments/assets/31a7755c-b7b5-4033-b34c-1a8673902d1e" />
 | ![Category](<img width="640" height="480" alt="category_spend" src="https://github.com/user-attachments/assets/2f4db934-1b27-4e8a-87e4-1846c2993419" />



---

## Requirements 🛠️

* Python 3.8+
* Libraries:

  ```bash
  pip install pandas numpy matplotlib scikit-learn
  ```

---

## License

**MIT License**.

---

---

> Build your financial analytics skills with Python and make your own **personal finance dashboard** today! 
