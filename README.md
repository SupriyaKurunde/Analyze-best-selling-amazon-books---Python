# Analyze Best-Selling Amazon Books

A Python script that uses pandas to explore Amazon's bestselling books from 2009 to 2022.

## What it analyzes
- Authors with the most bestselling titles
- Books that appeared on the list in the most years
- Most reviewed and highest rated books
- Fiction vs. Non Fiction comparison
- Yearly trends in ratings, reviews and prices
- Correlation between rating, reviews and price

## Dataset
`bestsellers_with_categories_2022_03_27.csv` has 700 rows with these columns: Name, Author, User Rating, Reviews, Price, Year, Genre.

## How to run
```bash
python -m pip install pandas
python analyze_bestsellers.py bestsellers_with_categories_2022_03_27.csv
```

## Key findings
- Jeff Kinney has the most bestselling titles (14).
- *Where the Crawdads Sing* has the most reviews.
- Non Fiction takes more list spots than Fiction (388 vs. 312).
