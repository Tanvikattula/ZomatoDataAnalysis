"""
Zomato Data Analysis Using Python
==================================
This script analyzes a Zomato restaurant dataset to answer:
1. Do more restaurants provide online delivery compared to offline services?
2. Which types of restaurants are most favored by the general public?
3. What price range do couples prefer for dining out?

Steps performed:
1. Import necessary libraries
2. Create the DataFrame
3. Data Cleaning & Preparation
4. Explore Restaurant Types
5. Identify the Most Voted Restaurant
6. Online Order Availability
7. Analyze Ratings
8. Approximate Cost for Couples
9. Ratings Comparison - Online vs Offline Orders
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

# ---------------------------------------------------------------------------
# Step 2: Creating the DataFrame
# ---------------------------------------------------------------------------
DATA_PATH = os.path.join(os.path.dirname(__file__), "data", "Zomato-data.csv")
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "output")
os.makedirs(OUTPUT_DIR, exist_ok=True)

dataframe = pd.read_csv(DATA_PATH)
print("First 5 rows of the dataset:")
print(dataframe.head())

# ---------------------------------------------------------------------------
# Step 3: Data Cleaning and Preparation
# ---------------------------------------------------------------------------

def handle_rate(value):
    """Convert a rate string like '4.1/5' into a float 4.1"""
    value = str(value).split('/')
    value = value[0]
    return float(value)


dataframe['rate'] = dataframe['rate'].apply(handle_rate)
print("\nRate column after cleaning:")
print(dataframe['rate'].head())

print("\nDataFrame Info:")
dataframe.info()

print("\nMissing values in each column:")
print(dataframe.isnull().sum())

# ---------------------------------------------------------------------------
# Step 4: Exploring Restaurant Types
# ---------------------------------------------------------------------------
print("\nRestaurant type counts:")
print(dataframe['listed_in(type)'].value_counts())

plt.figure(figsize=(8, 5))
sns.countplot(x=dataframe['listed_in(type)'])
plt.xlabel("Type of restaurant")
plt.title("Count of Restaurant Types")
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "restaurant_types_count.png"))
plt.close()

# Votes by Restaurant Type
grouped_data = dataframe.groupby('listed_in(type)')['votes'].sum()
result = pd.DataFrame({'votes': grouped_data})

plt.figure(figsize=(8, 5))
plt.plot(result.index, result['votes'], marker='o', c="green")
plt.xlabel("Type of restaurant", c="red", size=12)
plt.ylabel("Votes", c="red", size=12)
plt.title("Votes by Restaurant Type")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "votes_by_type.png"))
plt.close()

# ---------------------------------------------------------------------------
# Step 5: Identify the Most Voted Restaurant
# ---------------------------------------------------------------------------
max_votes = dataframe['votes'].max()
restaurant_with_max_votes = dataframe.loc[dataframe['votes'] == max_votes, 'name']
print("\nRestaurant(s) with the maximum votes:")
print(restaurant_with_max_votes)

# ---------------------------------------------------------------------------
# Step 6: Online Order Availability
# ---------------------------------------------------------------------------
plt.figure(figsize=(6, 4))
sns.countplot(x=dataframe['online_order'])
plt.title("Online Order Availability")
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "online_order_availability.png"))
plt.close()

# ---------------------------------------------------------------------------
# Step 7: Analyze Ratings
# ---------------------------------------------------------------------------
plt.figure(figsize=(6, 4))
plt.hist(dataframe['rate'], bins=5)
plt.title("Ratings Distribution")
plt.xlabel("Rating")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "ratings_distribution.png"))
plt.close()

# ---------------------------------------------------------------------------
# Step 8: Approximate Cost for Couples
# ---------------------------------------------------------------------------
couple_data = dataframe['approx_cost(for two people)']
plt.figure(figsize=(6, 4))
sns.countplot(x=couple_data)
plt.xlabel("Approximate Cost for two people")
plt.title("Approximate Cost for Couples")
plt.xticks(rotation=90)
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "approx_cost_for_couples.png"))
plt.close()

# ---------------------------------------------------------------------------
# Step 9: Ratings Comparison - Online vs Offline Orders
# ---------------------------------------------------------------------------
plt.figure(figsize=(6, 5))
sns.boxplot(x='online_order', y='rate', data=dataframe)
plt.title("Ratings Comparison - Online vs Offline Orders")
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "ratings_online_vs_offline.png"))
plt.close()

# Extra: Pivot table showing order type distribution across restaurant types
pivot_table = dataframe.pivot_table(
    index='listed_in(type)', columns='online_order', aggfunc='size', fill_value=0
)
print("\nOnline Order vs Restaurant Type Pivot Table:")
print(pivot_table)

pivot_table.plot(kind='bar', stacked=True, figsize=(8, 5))
plt.title("Online Order Availability by Restaurant Type")
plt.xlabel("Restaurant Type")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "online_order_by_type.png"))
plt.close()

print(f"\nAll charts saved to: {OUTPUT_DIR}")
print("Analysis complete!")
