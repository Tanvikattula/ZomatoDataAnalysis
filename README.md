# Zomato Data Analysis Using Python

## 📌 Project Overview
This project analyzes a dataset of restaurants listed on **Zomato** to uncover meaningful
insights about customer preferences and restaurant trends. Understanding these patterns
helps make informed business decisions in the food industry.

The analysis answers three key business questions:
1. **Do more restaurants provide online delivery compared to offline services?**
2. **Which types of restaurants are most favored by the general public?**
3. **What price range do couples prefer for dining out?**

## 📂 Project Structure
```
ZomatoDataAnalysis/
├── data/
│   └── Zomato-data.csv       # Raw dataset
├── output/                   # Generated charts (created after running the script)
├── zomato_analysis.py        # Main analysis script
├── requirements.txt          # Python dependencies
├── .gitignore
└── README.md
```

## 📊 Dataset
The dataset (`data/Zomato-data.csv`) contains the following columns:

| Column                        | Description                                   |
|--------------------------------|------------------------------------------------|
| `name`                         | Name of the restaurant                        |
| `online_order`                 | Whether online ordering is available (Yes/No) |
| `book_table`                   | Whether table booking is available (Yes/No)   |
| `rate`                         | Restaurant rating (e.g., `4.1/5`)             |
| `votes`                        | Number of votes/reviews received              |
| `approx_cost(for two people)`  | Approximate cost for two people (INR)         |
| `listed_in(type)`              | Restaurant category (Buffet, Cafes, Dining...)|

## 🛠️ Steps Performed
1. **Import Libraries** – `pandas`, `numpy`, `matplotlib`, `seaborn`
2. **Create the DataFrame** – Load the CSV file into pandas
3. **Data Cleaning & Preparation**
   - Convert `rate` column (e.g., `4.1/5`) into a clean float value
   - Inspect data types and structure (`.info()`)
   - Check for missing/null values
4. **Explore Restaurant Types** – Count and visualize restaurant categories
5. **Identify the Most Voted Restaurant**
6. **Online Order Availability** – Visual comparison of Yes/No counts
7. **Analyze Ratings** – Distribution of ratings across restaurants
8. **Approximate Cost for Couples** – Preferred price ranges
9. **Ratings Comparison – Online vs Offline Orders** – Box plot comparison

All generated charts are saved automatically into the `output/` folder when the script runs.

## ▶️ How to Run
1. **Clone the repository**
   ```bash
   git clone https://github.com/<your-username>/ZomatoDataAnalysis.git
   cd ZomatoDataAnalysis
   ```
2. **Create a virtual environment (optional but recommended)**
   ```bash
   python -m venv venv
   venv\Scripts\activate      # Windows
   source venv/bin/activate   # macOS/Linux
   ```
3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
4. **Run the analysis script**
   ```bash
   python zomato_analysis.py
   ```
5. Check the **`output/`** folder for the generated charts and review the console output
   for printed insights (missing values, most voted restaurant, pivot tables, etc.).

## 📈 Key Insights (Example)
- Most restaurants fall under the **Dining** category.
- Restaurants offering **online ordering** tend to receive **higher ratings** on average.
- The most common price range for two people is between **₹300 – ₹600**.

## 🧰 Tech Stack
- Python 3.x
- pandas
- numpy
- matplotlib
- seaborn

## 📄 License
This project is open-source and available for educational purposes.
