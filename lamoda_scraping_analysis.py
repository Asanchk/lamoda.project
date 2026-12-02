# -*- coding: utf-8 -*-
"""Lamoda Kazakhstan: scraping and analysis of the women's clothing outlet

Exported from a Google Colab notebook.

I. Scrapring and Data Cleaning

Here we are installed selenium in order to scrape dynamical data.

[Into Selenium](https://youtu.be/NB8OceGZGjA?si=I8af5f_4fQ1PLr43)

[Selenium & Colab](https://youtu.be/mOJiWrjFVKY?si=D3Acqz5wED8WqWid)
"""

!pip install selenium

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

"""Here we installed Google Chrome stable and WebDriver to Google Colab."""

options = webdriver.ChromeOptions()
options.add_argument("--headless=new") # Run Chrome in headless mode
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage") # Overcome limited resource problems
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_argument("--ignore-certificate-errors-spki-list")
options.add_argument("--ignore-ssl-errors")
options.add_argument("--disable-extensions")
options.add_argument("--disable-gpu")
options.add_experimental_option('excludeSwitches', ['enable-logging'])
options.add_experimental_option("prefs",
{"profile.managed_default_content_settings.images": 2})

!
!apt-get update

!pip install webdriver-manager

!sudo dpkg --configure -a
!apt-get update
!wget https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb
!dpkg -i google-chrome-stable_current_amd64.deb
!apt-get install -f # Install dependencies if any are missing

"""Installed all required functions from selenium."""

from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=options)

#Diana
#Creating empty lists in order to save data in csv-file later
names = []
brands = []
percents = []
old_prices = []
old_old_prices = []
new_prices = []
ratings = []
reviews = []

url_list = [
    f"https://www.lamoda.kz/c/355/clothes-zhenskaya-odezhda/?display_locations=outlet&is_sale=1&page={i}"
    for i in range(1, 167)
]

allowed_categories = [
    "брюки", "штаны", "халат и сорочка", "шорты", "термобелье", "куртка", "пальто", "джинсы", "платье",
    "юбка", "кофта", "толстовка", "водолазка", "свитер", "жилет", "топ",
    "футболка", "блузка", "рубашка", "комбинезон", "леггинсы", "пижама",
    "худи", "жакет", "костюм", "кардиган", "лонгслив", "бюстгальтер",
    "поло", "джемпер", "пуховик", "пуловер", "купальник", "трусы", "олимпийка",
    "блуза", "свитшот", "майка",  "парка", "корсет", "сарафан", "туника", "боди", "плавки", "плащ", "тренч",
    "тайтсы", "дубленка", "кейп", "косуха", "халат", "шуба", "лиф", "ветровка",
    "платья", "сорочка", "бомбер", "велосипедки", "пончо", "комплект термобелья",
    "лиф и плавки", "носки", "белье корректирующее", "чулки",
    "юбки", "анорак", "гетры", "колготки", "накидка", "бриджи", "дождевик",
    "капри", "рашгард", "гольфы", "пояс для чулок", "кимоно", "комбинация",
]

j = 0
for url in url_list:
    driver.get(url)
    print("Total Items:", j)
    wait = WebDriverWait(driver, 20)
    wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "._root_1uc0y_2._rating_1l7ym_18")))
    product_cards = driver.find_elements(By.CSS_SELECTOR, ".x-product-card__link.x-product-card__hit-area")

    for i, product in enumerate(product_cards):
        name = product.find_element(By.CSS_SELECTOR, ".x-product-card-description__product-name._productName_163e7_7.x-product-card-description__product-name_faded")
        product_name = name.text.lower()

        # ----------------- Filter through categories -----------------
        found_category = None
        for cat in allowed_categories:
            if cat in product_name:
                found_category = cat
                break

        if not found_category:
            print(f"Cat not found: {product_name}")
            found_category = "N/A"  # Save as N/A if product is not found

        final_name = found_category
        # ------------------------------------------------------------
#Assanali
        # ------- Parsing -------
        try:      #lets talk about the parsing, firstly we need to find brand using this part of link
            brand = product.find_element(By.CSS_SELECTOR, ".x-product-card-description__brand-name._brandName_163e7_6.x-product-card-description__brand-name_faded")
            brand_text = brand.text
        except:
            brand_text = "No brand"

        try:    #2nd percent
            percent = product.find_element(By.CLASS_NAME, "ui-product-custom-badge-title")
            percent_text = percent.text
        except:
            percent_text = "No percent"

        try:   #3rd oldprice
            old_price = product.find_element(By.CSS_SELECTOR, ".x-product-card-description__price-second-old._price_163e7_8")
            o_price_t = old_price.text
        except:
            o_price_t = "No old price"

        try:    #4th oldoldprice
            oldold_price = product.find_element(By.CSS_SELECTOR, "._price_163e7_8.x-product-card-description__price-old")
            oo_price_t = oldold_price.text
        except:
            oo_price_t = "No old old price"

        try:   #
            new_price = product.find_element(By.CSS_SELECTOR, "._price_163e7_8.x-product-card-description__price-new.x-product-card-description__price-WEB8507_price_bold")
            n_price_t = new_price.text
        except:
            n_price_t = "No new price"

        try:
            rating = product.find_element(By.CSS_SELECTOR, "._root_1uc0y_2._rating_1l7ym_18")
            rating_text = rating.text
            a = rating_text.find("(")
            rating_text = rating_text[0:a].strip()
        except:
            rating_text = "0"

        try:
            review = product.find_element(By.CLASS_NAME, "_reviewsCount_1uc0y_13")
            review_text = review.text
        except:
            review_text = "0"


# SAVING ALL DATA — We add each collected value to its list.
# These lists will later be converted into a DataFrame.
        # ------- Saving Data -------
        names.append(final_name)
        brands.append(brand_text)
        percents.append(percent_text)
        old_prices.append(o_price_t)
        old_old_prices.append(oo_price_t)
        new_prices.append(n_price_t)
        ratings.append(rating_text)
        reviews.append(review_text)
#Counter for debugging or tracking progress
        j += 1

driver.quit()

print(len(names))
print(len(brands))
print(len(percents))
print(len(old_prices))
print(len(old_old_prices))
print(len(new_prices))
print(len(ratings))
print(len(reviews))

"""We cannot use prices from the website directly because they come as text with spaces, brackets, and currency signs. So we clean them to get numbers and then we can analyse them."""

#Yerkebulan

def clean_num_list(num_list): # The function clean_num_list cleans lists with prices.
  clean_num_list = []
  for n in num_list:  # Go through each price in the input list
    if n == "No old price":
      n = 0
    else:
      n = n.replace(" ", "")
      n = n.replace("(", "")
      n = n.replace(")", "")
      n = n.replace("₸", "")
      n = int(n)        # It changes text like "12 000₸", "(18 000₸)" or "No old price" into normal numbers (int),
    clean_num_list.append(n) # Add the cleaned number to the new list
  return clean_num_list  # Return the list with all cleaned numbers

"""This function cleans the percent list. If a value is 'premium', we calculate the percent from old and new prices. Otherwise, we remove symbols and convert the text into numbers, so we can use them for calculations and graphs.

Premium means a special or high-quality product. On the website, it has no fixed discount, so we calculate the percent from the old and new price.
"""

def clean_percent_list(percent_list):
  clean_percent_list = []
  for p in percent_list: #Go through each percent and get its index p
    if p == "premium":
      p = int((1 - new_prices_clean[i] / old_prices_clean[i])*100)
    else:
      p = p.replace("−", "")
      p = p.replace("%", "")
      p = int(p)
    clean_percent_list.append(p) # Add the cleaned percent to the new list
  return clean_percent_list  # Return the list with all cleaned percentages

#Anel

def clean_rating_list(rating_list):    #define a function called clean_rating_list that takes a list of ratings as input.
  clean_rating_list = []
  for r in rating_list:
    r = r.strip()
    r = float(r)
    clean_rating_list.append(r)
  return clean_rating_list

new_prices_clean = clean_num_list(new_prices)
old_prices_clean = clean_num_list(old_prices)
old_old_prices_clean = clean_num_list(old_old_prices)
percent_clean = clean_percent_list(percents)
ratings_clean = clean_rating_list(ratings)
reviews_clean = clean_num_list(reviews)

# Заменяем нули в Second Price на среднее между Old Price и New Price
second_prices_fixed = []
for oo, op, np in zip(old_old_prices_clean, old_prices_clean, new_prices_clean):
    if op == 0:
        op = int((oo + np) / 2)
    second_prices_fixed.append(op)

old_prices_clean = second_prices_fixed

#Danial
#install the library

import pandas as pd

#Creat a dictionary, every key is name of column in the table
data = {
    'Name': names,
    'Brand': brands,
    'Percent': percent_clean,
    'Old Price': old_old_prices_clean,
    'Second Price': old_prices_clean,
    'New Price': new_prices_clean,
    'Rating': ratings_clean,
    'Reviews': reviews_clean
}

# Create DataFrame
df = pd.DataFrame(data)

# Save to CSV
df.to_csv('lamoda.csv', index=False)

"""In Colab, I use the files module to download CSV files to my local computer so that I can show the file or use it later.

Here I upload the saved CSV back to pandas using read_csv and create a copy of the table so that I can perform any analysis and not touch the original data.
"""

from google.colab import files
files.download('lamoda.csv')

df_lamoda = pd.read_csv('lamoda.csv')
df = df_lamoda.copy()

print(df)

df.head()

#Diana


import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

reviews_by_category = (
    df.groupby("Name")["Reviews"]
      .sum()
      .sort_values(ascending=False)
      .head(20)
)

plt.figure(figsize=(18, 8))
plt.title("Категории с наибольшим количеством отзывов (Топ-20)", fontsize=18, weight='bold')

sns.barplot(
    x=reviews_by_category.index,
    y=reviews_by_category.values,
    palette="Greens",
    edgecolor="none"
)

plt.xticks(rotation=45, ha="right")
plt.grid(axis="y", alpha=0.3)
plt.show()

#Diana

import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Группировка: средняя скидка по категориям
discount_by_category = (
    df.groupby("Name")["Percent"]
      .mean()
      .sort_values(ascending=False)
      .head(20)
)

plt.figure(figsize=(14, 7))

sns.barplot(
    x=discount_by_category.index,
    y=discount_by_category.values,
    palette="Blues"
)

plt.title("Категории с наибольшей средней скидкой (%)", fontsize=18, weight='bold')
plt.xlabel("Категория", fontsize=14)
plt.ylabel("Скидка (%)", fontsize=14)

# шкала по 5%
max_percent = int(discount_by_category.max()) + 5
plt.yticks(np.arange(0, max_percent + 1, 5))

plt.xticks(rotation=45, ha="right", fontsize=12)
plt.grid(axis='y', linestyle='--', alpha=0.4)
plt.tight_layout()
plt.show()

"""Here I group the data by brand and calculate the average discount percentage for each brand.
Then I sort these values to see which brands give the biggest discounts.
"""

#Danial
import matplotlib.pyplot as plt

df_brand_mean = df.groupby('Brand')['Percent'].mean().sort_values(ascending=False)

top10 = df_brand_mean.head(10)
#The columns show the average discount rate for each brand in the top 10.
plt.figure(figsize=(12,6))
plt.bar(top10.index, top10.values)
plt.xticks(rotation=45, ha='right')
plt.ylabel("Средняя скидка %")
plt.title("ТОП-10 брендов по уровню скидок")
plt.grid(axis='y', alpha=0.3)

plt.show()

#Danial
df_for_agg = df.copy() #Make copy of df

bins = np.arange(0, 101, 10)  #I'm splitting discounts into 10% intervals to group products by discount ranges.
labels = np.arange(0, 100, 10)

#I use pd.cut to assign a discount range to each product (0-10%, 10-20%, etc.).
df_for_agg['discount_bin'] = pd.cut(df_for_agg['Percent'], bins=bins, right=False, labels=labels)


agg = df_for_agg.groupby('discount_bin')['Rating'].mean().reset_index()
agg = agg.rename(columns={'Rating': 'mean'})

#To correctly position the points on the graph, I use the center of each 10% interval.
bin_centers = [x + 5 for x in agg['discount_bin']]

agg2 = agg.copy()
agg2['mean_smoothed'] = agg2['mean'].rolling(3, center=True, min_periods=1).median()

plt.figure(figsize=(10,6))
plt.plot(bin_centers, agg2['mean'], marker='o', label='mean')
plt.plot(bin_centers, agg2['mean_smoothed'], marker='s', linewidth=2, label='smoothed median(3)')
plt.xlabel('Скидка (%) — бин 10%')
plt.ylabel('Рейтинг')
plt.legend()
plt.grid(alpha=0.25)
plt.ylim(0, 5.5)
plt.show()

"""There are two lines on the graph: the first shows the real average rating values in each discount range, and the second shows a smoothed version of this data.
The smoothed line helps to see the general trend and reduce the impact of random jumps in the data.
"""

#Anel

import matplotlib.pyplot as plt
import numpy as np

# Берём нужные колонки из DataFrame
old_prices = df['Old Price']
new_prices = df['New Price']

# Считаем процентное снижение цены
percent_diff = ((old_prices - new_prices) / old_prices * 100).fillna(0)

# Создаём интервалы скидок по 10%
bins = np.arange(0, percent_diff.max() + 10, 10)

# Строим нормированную гистограмму
plt.figure(figsize=(10,6))
n, bins, patches = plt.hist(
    percent_diff,
    bins=bins,
    weights=np.ones(len(percent_diff)) / len(percent_diff) * 100,
    color='skyblue',
    edgecolor='black'
)

# Заголовки
plt.title('Распределение процентного снижения цены')
plt.xlabel('Снижение цены (%)')
plt.ylabel('Доля товаров (%)')
plt.xticks(bins)

# Подписи над столбцами
for x, y in zip(bins[:-1] + np.diff(bins)/2, n):
    plt.text(x, y + 0.5, f'{y:.1f}%', ha='center')

plt.grid(axis='y', alpha=0.75)
plt.tight_layout()
plt.show()

#Anel

import matplotlib.pyplot as plt

# Группируем бренды по среднему рейтингу и берём топ-10
brand_rating = df.groupby("Brand")["Rating"].mean().sort_values(ascending=False).head(10)

plt.figure(figsize=(12,6))

# Столбики — разноцветные
colors = plt.cm.plasma(np.linspace(0.2, 0.9, len(brand_rating)))

bars = plt.bar(brand_rating.index, brand_rating.values, color=colors, edgecolor="black", linewidth=1)

# Подробные подписи сверху
for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width()/2,
        height,
        f"{height:.2f}",
        ha="center",
        va="bottom",
        fontsize=10
    )

plt.xticks(rotation=45)
plt.xlabel("Brand")
plt.ylabel("Average Rating")
plt.title("ТОП-10 брендов с самым высоким средним рейтингом")

#Assanali

# Calculate how much the price changed from Old Price to Second Price
df["Diff_1"] = df["Old Price"] - df["Second Price"]

# Calculate how much the price changed from Second Price to New Price
df["Diff_2"] = df["Second Price"] - df["New Price"]

# Group products by brand and find the average difference for each brand.
# Then sort them by the biggest price drop and take the Top 15 brands.
brand_diffs = (
    df.groupby("Brand")[["Diff_1", "Diff_2"]]
      .mean()
      .sort_values("Diff_1", ascending=False)
      .head(15)   # ТОП 15 брендов
)
# Import libraries for data visualization (graphs)
import matplotlib.pyplot as plt
import seaborn as sns

plt.figure(figsize=(16, 8))

brand_diffs.plot(kind="bar", figsize=(16, 8), color=["skyblue", "lightgreen"])

plt.title("Разница между ценами по брендам", fontsize=18, weight="bold")
plt.xlabel("Бренд", fontsize=14)
plt.ylabel("Разница в цене (₸)", fontsize=14)

plt.xticks(rotation=45, ha="right")
plt.grid(axis="y", linestyle="--", alpha=0.4)

plt.legend(
    ["Old Price → Second Price", "Second Price → New Price"],
    title="Что обозначают цвета:",
    fontsize=12,
    title_fontsize=12
)

plt.tight_layout()
plt.show()

#Assanali

import pandas as pd
import matplotlib.pyplot as plt

# Data already loaded as 'df'


# This calculates how many items each brand has
brand_counts = df['Brand'].value_counts()

# This calculates what percentage each brand represents
total_items = len(df)
brand_percentages = (brand_counts / total_items) * 100

# This separates big brands (>=1%) and small ones (<1%).
threshold = 1.0
small_brands = brand_percentages[brand_percentages < threshold]

# Major brands (>=1%)
major_brands = brand_percentages[brand_percentages >= threshold]

# If there are small brands, we combine them into "Other"
if len(small_brands) > 0:
    major_brands['Прочее'] = small_brands.sum()

# This creates a pie chart
plt.figure(figsize=(10, 8))

# Автоматически определяем цвета
plt.pie(major_brands.values,
        labels=major_brands.index,
        autopct='%1.1f%%',
        startangle=90,
        pctdistance=0.8)

# 5. Добавляем заголовок
plt.title(f'Распределение товаров по брендам на Lamoda\nВсего: {total_items} товаров, {len(brand_counts)} брендов')

# This displays the chart
plt.tight_layout()
plt.show()

# This prints brand statistics in the console
print("="*50)
print("ОСНОВНЫЕ БРЕНДЫ (доля ≥ 1%):")
print("="*50)
for i, (brand, percentage) in enumerate(major_brands.items(), 1):
    count = brand_counts.get(brand, small_brands.sum() if brand == 'Прочее' else 0)
    if brand == 'Прочее':
        print(f"{i}. {brand}: {percentage:.1f}% ({int(count)} товаров)")
        print(f"   Включает {len(small_brands)} брендов (<1% каждый)")
    else:
        print(f"{i}. {brand}: {percentage:.1f}% ({int(count)} товаров)")

print(f"\nВсего брендов < 1%: {len(small_brands)}")

"""*Price Comparison of Brands*

This chart shows the 15 most expensive brands.
It compares the old price and the new price for each brand.
You can see how the prices changed and which brands were more expensive.
"""

# Yerkebulan

# Group products by brand and calculate average Old and New Price, take top 15
brand_prices = (
    df.groupby("Brand")[["Old Price", "New Price"]]
      .mean()
      .sort_values("Old Price", ascending=False)
      .head(15)
)

import matplotlib.pyplot as plt
import numpy as np

# Create figure with size 16x8
plt.figure(figsize=(16, 8))

# Positions of brands on X axis
x = np.arange(len(brand_prices))
width = 0.35  # Width of the bars

# Draw bars for Old Price - blue color
#plt.bar (It draws a bar chart.The height of each bar shows the value (e.g., price.You can set the position, width, color, and label.)
plt.bar(x - width/2, brand_prices["Old Price"], width, label="Old Price", color="skyblue")

# Draw bars for New Price - green color
plt.bar(x + width/2, brand_prices["New Price"], width, label="New Price", color="lightgreen")

# Add title of the chart
plt.title("Comparison of Old and New Price by Brand", fontsize=18, weight="bold")

# Add labels for X and Y axes
plt.xlabel("Brand", fontsize=14)
plt.ylabel("Price (₸)", fontsize=14)

# Show brand names under bars, rotated 45 degrees
plt.xticks(x, brand_prices.index, rotation=45, ha="right")

# Add light grid on Y axis
plt.grid(axis="y", linestyle="--", alpha=0.4)
# plt.grid (adds a grid to the chart to make it easier to read the values.)

# Add legend
plt.legend(title="Prices:", fontsize=12, title_fontsize=12)

# Adjust layout automatically
plt.tight_layout()

# Show the chart
plt.show()

"""This code counts how many products are in each category.
It calculates the percentage of each category and combines small categories (<1%) into "Other".
Then it shows a pie chart and prints the main categories with their percentage and count.
"""

# Yerkebulan

import pandas as pd
import matplotlib.pyplot as plt

# Data already loaded as 'df'

# 1. Count products in each category
name_counts = df['Name'].value_counts()

# 2. Calculate percentage of each category
total_items = len(df)
name_percentages = (name_counts / total_items) * 100

# 3. Combine small categories (<1%) into "Other"
threshold = 1.0
small_names = name_percentages[name_percentages < threshold]

# Main categories (≥1%)
major_names = name_percentages[name_percentages >= threshold]

# Add "Other" if there are small categories
if len(small_names) > 0:
    major_names['Other'] = small_names.sum()

# 4. Create a pie chart
plt.figure(figsize=(10, 8))
plt.pie(major_names.values,
        labels=major_names.index,
        autopct='%1.1f%%',
        startangle=90,
        pctdistance=0.8)

# 5. Add a title
plt.title(f'Distribution of products by category\nTotal: {total_items} products, {len(name_counts)} categories')

# 6. Show the chart
plt.tight_layout()
plt.show()

# 7. Print simple statistics in console
print("="*50)
print("MAIN CATEGORIES (≥1% share):")
print("="*50)
for i, (name, percentage) in enumerate(major_names.items(), 1):
    count = name_counts.get(name, small_names.sum())

#Zhanar

#Correlation between number of reviews for certain product and it's rating

plt.scatter(df["Rating"], df["Reviews"], alpha=0.4, color = "red")
plt.xlabel("Rating")
plt.ylabel("Review")
plt.title("Ratings vs Number of Reviews")
plt.show()

#Zhanar

# Sum up the number of reviews for each brand and take top 10
brand_rev = df.groupby("Brand")["Reviews"].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(12,6))

# Column colors come from Colormap Viridis
colors = plt.cm.viridis(np.linspace(0.2, 0.9, len(brand_rev)))

bars = plt.bar(brand_rev.index, brand_rev.values, color=colors, edgecolor="none")

# The number on the bar
for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width()/2,
        height,
        f"{height:.2f}",
        ha="center",
        va="bottom",
        fontsize=10
    )

plt.xticks(rotation=45)
plt.xlabel("Brand")
plt.ylabel("Review Number")
plt.title("TOP-10 Brands by the Number of Reviews")

"""Analysis Questions

1. Which categories are most overpriced?
"""

#Zhanar

category_stats = (
    df[df["Rating"] > 0]
    .groupby("Name")
    .agg(
        avg_price=("New Price", "mean"),
        avg_rating=("Rating", "mean"),
        count=("Rating", "count")
    )
    .sort_values("avg_price", ascending=False)
)

print("Most Overpriced Categories:")
category_stats.head(5)

"""2. Which products are *the most expensive?*"""

most_expensive = df.sort_values("New Price", ascending=False).head(5)
most_expensive

"""3. Which products are *the cheapest?*"""

cheapest = df.sort_values("New Price", ascending=True).head(5)
cheapest

"""4. Which product categories come up *most frequently?*"""

df["Name"].value_counts().head(10)

"""5. *Are some categories overpriced relative to quality?*

This code finds which product categories are too expensive for their rating.
It calculates the average price, average rating, and price per rating for each category.
Then it shows the top 5 categories that cost the most compared to their rating.
"""

# Group products with rating > 0 by category (Name)
# category_stats — a table with each product category, its average price, average rating, and number of reviews
category_stats = df[df["Rating"] > 0].groupby("Name").agg(
    avg_price=("New Price", "mean"),   # Average new price per category
    avg_rating=("Rating", "mean"),     # Average rating per category
    count=("Rating", "count")          # Number of ratings per category
).sort_values("avg_price", ascending=False)

# Add a column showing price per rating
# This metric helps to understand which products are too expensive for their rating
category_stats["price_per_rating"] = category_stats["avg_price"] / category_stats["avg_rating"]

# Sort categories by price per rating from high to low
overpriced = category_stats.sort_values("price_per_rating", ascending=False)

# Show top 5 most overpriced categories
print("Most overpriced categories:")
print(overpriced.head(5))

"""6. Which category has best deal (biggest discount)?"""

#Danial

import numpy as np
import pandas as pd

# Convert 'Percent' column to integer, handling non-numeric values as 0
df['Percent'] = (
    pd.to_numeric(df['Percent'], errors='coerce')
      .fillna(0)
      .astype(int)
)

# Convert allowed categories to lowercase for consistent matching
cats = [c.lower() for c in allowed_categories]

# Function to detect the main product category from its name
def detect_category(name, categories=cats):
    if not isinstance(name, str):
        return "другое"
    s = name.lower()
    # Find the earliest occurring category in the product name
    found = [(c, s.find(c)) for c in categories if c in s]
    return min(found, key=lambda x: x[1])[0] if found else "другое"

# Apply the category detection function to create a new 'Category' column
df['Category'] = df['Name'].apply(detect_category)

# Group by 'Category' and calculate mean, median discount, and item count
cat_stats = (
    df.groupby('Category')['Percent']
      .agg(mean_discount='mean',
           median_discount='median',
           count='count')
      .query('count >= 5') # Filter for categories with at least 5 items
      .sort_values('mean_discount', ascending=False)
)

# Get the top 10 categories with the highest average discount
top10 = cat_stats.head(10)

# Display the results with a clear title
print("--- Топ-10 категорий с лучшими скидками (только категории с 5+ товарами) ---")
display(top10)

"""7. What is the relationship between rating and review count?"""

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

# 1. Loading the CSV file 'lamoda.csv' and creating a copy df.
#    Using try/except to avoid errors if the file is missing.
try:
    df_lamoda = pd.read_csv('lamoda.csv')
    df = df_lamoda.copy()
except FileNotFoundError:
    print("Error: 'lamoda.csv' not found. Please ensure the CSV file is generated.")
    # If the file is not found, you might want to handle it more gracefully,
    # perhaps by exiting or loading an empty DataFrame.
    # For this example, we'll assume the file should exist after previous steps.
    exit()

plt.figure(figsize=(10, 6))
sns.regplot(x=df["Reviews"], y=df["Rating"], scatter_kws={'alpha':0.4, 'color':'blue'}, line_kws={'color':'red'})
plt.title("Relationship between Reviews and Rating with Regression Line")
plt.xlabel("Number of Reviews")
plt.ylabel("Rating")
plt.grid(True, linestyle='--', alpha=0.6)
plt.show()

"""8. Do expensive things have higher rating?"""

# 1. Stats for each product name
category_stats = df[df["Rating"] > 0].groupby("Name").agg(
    avg_rating=("Rating", "mean"),
    count=("Rating", "count")
).reset_index()

# 2. Top 5 most expensive products
most_expensive = df[df["Rating"] > 0].sort_values("New Price", ascending=False).head(5)

# 3. Merge to add the average rating column
most_expensive = most_expensive.merge(category_stats[["Name", "avg_rating"]], on="Name", how="left")

most_expensive[["Name", "New Price", "Rating", "avg_rating"]]

df.duplicates()