# COVID-19 Data Scraping and Visualization Project
# -----------------------------------------------
# Libraries required:
# pip install requests beautifulsoup4 lxml pandas matplotlib

import requests
from bs4 import BeautifulSoup
import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Target website
url = "https://www.worldometers.info/coronavirus/"

# Step 2: Fetch HTML content
response = requests.get(url)
response.raise_for_status()  # ensures no connection error
html_content = response.text

# Step 3: Parse HTML using BeautifulSoup
soup = BeautifulSoup(html_content, "lxml")

# Step 4: Locate the main table that contains country-wise data
table = soup.find("table", id="main_table_countries_today")

# Step 5: Extract table headers
headers = [th.text.strip() for th in table.find_all("th")]

# Step 6: Extract table rows (each country's data)
rows = []
for tr in table.find_all("tr")[1:]:
    cells = [td.text.strip() for td in tr.find_all("td")]
    if len(cells) > 1:
        rows.append(cells)

# Step 7: Create DataFrame
df = pd.DataFrame(rows, columns=headers)

# Step 8: Select required columns
df = df[["Country,Other", "TotalCases", "TotalDeaths", "TotalRecovered", "ActiveCases"]]

# Step 9: Clean numeric data (remove commas, plus signs, etc.)
for col in ["TotalCases", "TotalDeaths", "TotalRecovered", "ActiveCases"]:
    df[col] = df[col].str.replace(",", "").str.replace("+", "")
    df[col] = pd.to_numeric(df[col], errors="coerce")  # convert invalid to NaN

# Step 10: Drop empty rows
df.dropna(subset=["TotalCases"], inplace=True)

# Step 11: Sort by highest total cases
df = df.sort_values(by="TotalCases", ascending=False)

# Step 12: Get top 10 countries
top10 = df.head(10)

# Step 13: Save to CSV (optional)
top10.to_csv("covid_data_top10.csv", index=False)
print("✅ Data saved to 'covid_data_top10.csv'")

# Step 14: Visualization
plt.figure(figsize=(10, 6))
plt.bar(top10["Country,Other"], top10["TotalCases"], color="orange")
plt.xlabel("Country", fontsize=12)
plt.ylabel("Total Cases", fontsize=12)
plt.title("Top 10 Countries with Highest COVID-19 Cases", fontsize=14, fontweight="bold")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()