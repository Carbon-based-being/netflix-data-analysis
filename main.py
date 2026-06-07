"""
Netflix Data Analysis
Analyzes a Netflix titles dataset using pandas and matplotlib.
Explores content types, genres, ratings, and release trends.
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
from collections import Counter
import os

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

DATA_FILE = "netflix_titles.csv"


# ---------------------------------------------------------------------------
# Load Data
# ---------------------------------------------------------------------------

def load_data() -> pd.DataFrame | None:
    """Load and clean the Netflix dataset."""
    if not os.path.exists(DATA_FILE):
        print(f"\n  [!] '{DATA_FILE}' not found. Make sure it's in the same folder.")
        return None

    df = pd.DataFrame()
    try:
        df = pd.read_csv(DATA_FILE)
    except Exception as e:
        print(f"\n  [!] Failed to read CSV: {e}")
        return None

    # Clean up
    df.dropna(subset=["type", "listed_in", "rating"], inplace=True)
    df["date_added"] = pd.to_datetime(df["date_added"], errors="coerce")
    df["year_added"] = df["date_added"].dt.year

    print(f"\n  ✔ Loaded {len(df):,} titles from '{DATA_FILE}'")
    return df


# ---------------------------------------------------------------------------
# Analysis Functions
# ---------------------------------------------------------------------------

def show_overview(df: pd.DataFrame) -> None:
    """Print a quick summary of the dataset."""
    print("\n  📋 Dataset Overview")
    print("  " + "=" * 40)
    print(f"  Total titles   : {len(df):,}")
    print(f"  Movies         : {len(df[df['type'] == 'Movie']):,}")
    print(f"  TV Shows       : {len(df[df['type'] == 'TV Show']):,}")
    print(f"  Unique ratings : {df['rating'].nunique()}")
    print(f"  Year range     : {int(df['release_year'].min())} – {int(df['release_year'].max())}")
    if df["year_added"].notna().any():
        print(f"  Added range    : {int(df['year_added'].min())} – {int(df['year_added'].max())}")
    print(f"  Columns        : {', '.join(df.columns.tolist())}")


def show_top_genres(df: pd.DataFrame, top_n: int = 10) -> None:
    """Print top genres by count."""
    all_genres = []
    for entry in df["listed_in"].dropna():
        all_genres.extend([g.strip() for g in entry.split(",")])

    counter = Counter(all_genres)
    top = counter.most_common(top_n)

    print(f"\n  🎬 Top {top_n} Genres")
    print("  " + "=" * 35)
    for genre, count in top:
        bar = "█" * (count // 10)
        print(f"  {genre:<28} {count:>4}  {bar}")


def show_rating_breakdown(df: pd.DataFrame) -> None:
    """Print count of titles per rating."""
    counts = df["rating"].value_counts()
    print("\n  ⭐ Content by Rating")
    print("  " + "=" * 35)
    for rating, count in counts.items():
        pct = count / len(df) * 100
        print(f"  {rating:<10} {count:>5}  ({pct:.1f}%)")


def show_type_split(df: pd.DataFrame) -> None:
    """Print Movies vs TV Shows split."""
    counts = df["type"].value_counts()
    total  = len(df)
    print("\n  🎥 Movies vs TV Shows")
    print("  " + "=" * 35)
    for t, count in counts.items():
        pct = count / total * 100
        print(f"  {t:<12} {count:>5}  ({pct:.1f}%)")


# ---------------------------------------------------------------------------
# Chart Functions
# ---------------------------------------------------------------------------

def plot_type_pie(df: pd.DataFrame) -> None:
    """Pie chart — Movies vs TV Shows."""
    counts = df["type"].value_counts()
    colors = ["#4FC3F7", "#81C784"]

    fig, ax = plt.subplots(figsize=(6, 6))
    ax.pie(counts, labels=counts.index, autopct="%1.1f%%",
           colors=colors, startangle=90, pctdistance=0.82)
    ax.set_title("Movies vs TV Shows", fontsize=14, fontweight="bold", pad=15)

    plt.tight_layout()
    plt.savefig("type_split.png", dpi=150)
    plt.show()
    print("  ✔ Chart saved → type_split.png")


def plot_top_genres(df: pd.DataFrame, top_n: int = 10) -> None:
    """Horizontal bar chart — top genres."""
    all_genres = []
    for entry in df["listed_in"].dropna():
        all_genres.extend([g.strip() for g in entry.split(",")])

    counter = Counter(all_genres)
    top     = counter.most_common(top_n)
    genres  = [t[0] for t in top]
    counts  = [t[1] for t in top]

    fig, ax = plt.subplots(figsize=(10, 5))
    bars = ax.barh(genres[::-1], counts[::-1], color="#4FC3F7", zorder=3)
    ax.bar_label(bars, padding=4, fontsize=9)

    ax.set_title(f"Top {top_n} Genres on Netflix", fontsize=13, fontweight="bold", pad=10)
    ax.set_xlabel("Number of Titles")
    ax.grid(axis="x", linestyle="--", alpha=0.5, zorder=0)
    ax.spines[["top", "right"]].set_visible(False)

    plt.tight_layout()
    plt.savefig("top_genres.png", dpi=150)
    plt.show()
    print("  ✔ Chart saved → top_genres.png")


def plot_content_over_time(df: pd.DataFrame) -> None:
    """Line chart — content added per year."""
    yearly = df.groupby(["year_added", "type"]).size().unstack(fill_value=0)

    if yearly.empty:
        print("\n  [!] No date_added data available for this chart.")
        return

    fig, ax = plt.subplots(figsize=(11, 5))
    for col, color in zip(yearly.columns, ["#4FC3F7", "#81C784"]):
        ax.plot(yearly.index, yearly[col], marker="o", label=col,
                color=color, linewidth=2)

    ax.set_title("Content Added to Netflix Over Time", fontsize=13, fontweight="bold", pad=10)
    ax.set_xlabel("Year")
    ax.set_ylabel("Number of Titles")
    ax.legend()
    ax.xaxis.set_major_locator(ticker.MaxNLocator(integer=True))
    ax.grid(linestyle="--", alpha=0.4)
    ax.spines[["top", "right"]].set_visible(False)

    plt.tight_layout()
    plt.savefig("content_over_time.png", dpi=150)
    plt.show()
    print("  ✔ Chart saved → content_over_time.png")


def plot_rating_distribution(df: pd.DataFrame) -> None:
    """Bar chart — titles per content rating."""
    counts = df["rating"].value_counts()
    colors = ["#4FC3F7", "#81C784", "#FFB74D", "#F06292",
              "#CE93D8", "#80DEEA", "#FFCC80", "#EF9A9A",
              "#A5D6A7", "#FFF176"]

    fig, ax = plt.subplots(figsize=(10, 5))
    bars = ax.bar(counts.index, counts.values,
                  color=colors[:len(counts)], zorder=3)
    ax.bar_label(bars, padding=4, fontsize=9)

    ax.set_title("Content Rating Distribution", fontsize=13, fontweight="bold", pad=10)
    ax.set_ylabel("Number of Titles")
    ax.grid(axis="y", linestyle="--", alpha=0.5, zorder=0)
    ax.spines[["top", "right"]].set_visible(False)

    plt.tight_layout()
    plt.savefig("rating_distribution.png", dpi=150)
    plt.show()
    print("  ✔ Chart saved → rating_distribution.png")


def plot_top_countries(df: pd.DataFrame, top_n: int = 10) -> None:
    """Bar chart — top producing countries."""
    if "country" not in df.columns:
        print("\n  [!] No 'country' column in dataset.")
        return

    all_countries = []
    for entry in df["country"].dropna():
        all_countries.extend([c.strip() for c in entry.split(",")])

    counter = Counter(all_countries)
    top     = counter.most_common(top_n)
    countries = [t[0] for t in top]
    counts    = [t[1] for t in top]

    fig, ax = plt.subplots(figsize=(10, 5))
    bars = ax.barh(countries[::-1], counts[::-1], color="#CE93D8", zorder=3)
    ax.bar_label(bars, padding=4, fontsize=9)

    ax.set_title(f"Top {top_n} Content-Producing Countries", fontsize=13, fontweight="bold", pad=10)
    ax.set_xlabel("Number of Titles")
    ax.grid(axis="x", linestyle="--", alpha=0.5, zorder=0)
    ax.spines[["top", "right"]].set_visible(False)

    plt.tight_layout()
    plt.savefig("top_countries.png", dpi=150)
    plt.show()
    print("  ✔ Chart saved → top_countries.png")


# ---------------------------------------------------------------------------
# Menu
# ---------------------------------------------------------------------------

def main():
    print("\n" + "=" * 50)
    print("  🎬 Netflix Data Analysis")
    print("=" * 50)

    df = load_data()
    if df is None:
        return

    while True:
        print("\n  MENU")
        print("  1. Dataset overview")
        print("  2. Top genres (text)")
        print("  3. Rating breakdown (text)")
        print("  4. Movies vs TV Shows (text)")
        print("  5. Chart — Movies vs TV Shows (pie)")
        print("  6. Chart — Top genres (bar)")
        print("  7. Chart — Content added over time (line)")
        print("  8. Chart — Rating distribution (bar)")
        print("  9. Chart — Top producing countries (bar)")
        print("  0. Exit")

        choice = input("\n  Your choice: ").strip()

        if   choice == "1": show_overview(df)
        elif choice == "2": show_top_genres(df)
        elif choice == "3": show_rating_breakdown(df)
        elif choice == "4": show_type_split(df)
        elif choice == "5": plot_type_pie(df)
        elif choice == "6": plot_top_genres(df)
        elif choice == "7": plot_content_over_time(df)
        elif choice == "8": plot_rating_distribution(df)
        elif choice == "9": plot_top_countries(df)
        elif choice == "0":
            print("\n  Goodbye! 👋\n")
            break
        else:
            print("  [!] Invalid choice, try again.")


if __name__ == "__main__":
    main()