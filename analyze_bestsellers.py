"""Analyze Amazon bestselling books.

Usage:  python analyze_bestsellers.py [path/to/bestsellers.csv]
Expected columns: Name, Author, User Rating, Reviews, Price, Year, Genre
"""
import sys

import pandas as pd

REQUIRED = ["Name", "Author", "User Rating", "Reviews", "Price", "Year", "Genre"]


def load_data(path):
    df = pd.read_csv(path)
    df.columns = df.columns.str.strip()
    missing = [c for c in REQUIRED if c not in df.columns]
    if missing:
        sys.exit(f"Missing columns: {missing}\nFound: {list(df.columns)}")
    return df


def clean_data(df):
    df = df.copy()
    for col in ["Name", "Author", "Genre"]:
        df[col] = df[col].str.strip()
    for col in ["User Rating", "Reviews", "Price", "Year"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    return df.drop_duplicates().dropna(subset=REQUIRED)


def section(title):
    print(f"\n=== {title} ===")


def analyze(df):
    # A book can appear in several years. Keep its latest row so that
    # reviews and ratings aren't counted more than once.
    books = df.sort_values("Year").drop_duplicates(["Name", "Author"], keep="last")

    section("Overview")
    print(f"Rows: {len(df)}  Unique books: {len(books)}  "
          f"Authors: {books['Author'].nunique()}")
    print(f"Years: {int(df['Year'].min())}-{int(df['Year'].max())}")
    print(df[["User Rating", "Reviews", "Price"]].describe().round(2))

    section("Top 10 authors by number of bestselling titles")
    print(books["Author"].value_counts().head(10))

    section("Books on the list in the most years")
    print(df.groupby(["Name", "Author"])["Year"].nunique()
            .sort_values(ascending=False).head(10))

    section("Most reviewed books")
    print(books.nlargest(10, "Reviews")[["Name", "Author", "Reviews"]]
               .to_string(index=False))

    section("Highest rated (ties broken by reviews)")
    print(books.sort_values(["User Rating", "Reviews"], ascending=False)
               .head(10)[["Name", "User Rating", "Reviews"]]
               .to_string(index=False))

    section("Genre comparison (unique books)")
    print(books.groupby("Genre")[["User Rating", "Reviews", "Price"]]
               .mean().round(2))

    section("Genre count per year")
    print(pd.crosstab(df["Year"], df["Genre"]))

    section("Yearly averages")
    print(df.groupby("Year")[["User Rating", "Reviews", "Price"]].mean().round(2))

    section("Correlations")
    print(books[["User Rating", "Reviews", "Price"]].corr().round(2))


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "bestsellers with categories.csv"
    try:
        df = load_data(path)
    except FileNotFoundError:
        sys.exit(f"File not found: {path}")
    analyze(clean_data(df))


if __name__ == "__main__":
    main()