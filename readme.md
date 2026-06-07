# 🎬 Netflix Data Analysis

A beginner-friendly Python data analysis project that explores a Netflix titles dataset using **pandas** and **matplotlib**. Uncovers trends in content types, genres, ratings, and release history.

---

## Features

- 📋 **Dataset overview** — total titles, movies vs shows, year range
- 🎬 **Top genres** — most common categories on Netflix
- ⭐ **Rating breakdown** — content split by age rating
- 📅 **Content over time** — how Netflix's library grew year by year
- 🌍 **Top countries** — biggest content-producing countries
- 🥧 **Pie, bar & line charts** — 5 visualizations total

---

## Project Structure

```
netflix-analysis/
├── main.py               # Analysis script
├── netflix_titles.csv    # Dataset
├── requirements.txt      # Dependencies
└── README.md
```

---

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/netflix-analysis.git
cd netflix-analysis
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the analysis

```bash
python main.py
```

---

## How to Use

| Option | Action |
|--------|--------|
| 1 | Dataset overview (totals, year range) |
| 2 | Top genres — text table |
| 3 | Rating breakdown — text table |
| 4 | Movies vs TV Shows — text split |
| 5 | 🥧 Pie chart — Movies vs TV Shows |
| 6 | 📊 Bar chart — Top genres |
| 7 | 📈 Line chart — Content added over time |
| 8 | 📊 Bar chart — Rating distribution |
| 9 | 📊 Bar chart — Top producing countries |
| 0 | Exit |

---

## Sample Output

```
  ✔ Loaded 954 titles from 'netflix_titles.csv'

  📋 Dataset Overview
  ========================================
  Total titles   : 954
  Movies         : 612
  TV Shows       : 342
  Unique ratings : 10
  Year range     : 2007 – 2021
  Added range    : 2010 – 2021
```

---

## Technologies Used

| Library | Purpose |
|---------|---------|
| `pandas` | Loading, cleaning, and analyzing the dataset |
| `matplotlib` | Generating all charts |
| `collections.Counter` | Counting genres, tags, and countries |

---

## Dataset

The dataset contains Netflix titles with the following columns: `show_id`, `type`, `title`, `director`, `country`, `date_added`, `release_year`, `rating`, `duration`, `listed_in`, `description`.

You can replace `netflix_titles.csv` with the full dataset from [Kaggle — Netflix Movies and TV Shows](https://www.kaggle.com/datasets/shivamb/netflix-shows) for even richer analysis.

---

## License

MIT — free to use and modify.