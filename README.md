# Lamoda Kazakhstan: Prices, Discounts and Ratings in the Outlet

Team project (6 students): web scraping and exploratory analysis of the women's clothing outlet on [lamoda.kz](https://www.lamoda.kz).

**Question:** how deep are the discounts in the outlet, which brands and categories discount the most, and does a higher price mean a higher rating?

## Key Results

| | Value |
|---|---|
| Products collected | **10,020** rows (9,266 unique after removing 754 duplicates) |
| Brands / product categories | 478 brands, 73 categories |
| Median discount | **49%** |
| Products with at least one rating | 4,091 (44% of unique products) |
| Correlation between price and rating | **−0.09** (practically none) |
| Correlation between number of reviews and rating | 0.10 (weak) |

- **A higher price does not mean a better rating.** The most expensive down jackets (up to ₸385,490) have ratings of 3.7–4.1, below the category average of 4.5.
- **Mass-market brands discount more than sports brands.** Tom Tailor (61% on average) and Zarina (58%) vs adidas (40%) and PUMA (36%).
- **Bras, sundresses and T-shirts have the deepest discounts** (52–58% on average); jackets and windbreakers the smallest (42–45%).
- **Zarina dominates the outlet** with 1,258 products, about 14% of all unique items.

*All figures computed from `lamoda.csv`, after removing exact duplicate rows.*

## How the Data Was Collected

1. **Selenium** opened 166 catalog pages of the outlet in a headless Chrome browser (the page is dynamic, so plain `requests` does not see the products).
2. From every product card we saved: category, brand, discount, three price levels (original, intermediate and final), rating and number of reviews.
3. Prices arrived as text with spaces and currency signs, so they were cleaned into numbers. For "premium" items with no printed discount, the discount was calculated from the original and final prices.

## Dataset

- **File:** `lamoda.csv`, 10,020 rows and 8 columns
- **Columns:** `Name` (category), `Brand`, `Percent` (discount, %), `Old Price`, `Second Price`, `New Price` (₸), `Rating` (0 = no rating), `Reviews`
- Collected in late 2025; prices and stock on the site change daily.

## Analysis

- Average discount by brand and by category
- Rating across discount ranges (10% bins) with a smoothed trend line
- Price drop from the original to the intermediate to the final price, by brand *(my part)*
- Brand share of the outlet *(my part)*
- Categories that are the most overpriced relative to their rating
- Relationship between the number of reviews and the rating

## Files

| File | Description |
|---|---|
| `lamoda_scraping_analysis.ipynb` | Full notebook: scraping, cleaning, analysis, charts |
| `lamoda_scraping_analysis.py` | The same code exported as a Python script |
| `lamoda.csv` | Collected dataset |

## How to Run

The analysis part runs locally with the CSV:

```bash
pip install pandas numpy matplotlib seaborn
jupyter notebook lamoda_scraping_analysis.ipynb
```

The scraping part was written for Google Colab (it installs Chrome inside Colab) and needs `selenium` and `webdriver-manager`.

## Limitations

- **Snapshot:** one moment in time; discounts change every day.
- **Duplicates:** the same product could appear on several pages; 754 exact duplicates are removed in the figures above.
- **Ratings:** 56% of products have no rating yet, so rating results describe only rated products.
- The data was collected for educational purposes only.

## Team

Course team project, 6 students. My contribution: the price-drop analysis between the three price levels and the brand share analysis.
