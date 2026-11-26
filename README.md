# Games Analysis

An analytical project focused on exploring the factors associated with the popularity of video games and player engagement on **Steam**.

> **Academic project:** developed as a coursework project for the *Programming Languages for Data Analysis* course.

## About the project

The goal of this project is to investigate how video game characteristics are associated with popularity and audience activity. The analysis uses publicly available data from **SteamSpy**, collected through its public API.

The research focuses on the following questions:

- How unevenly is concurrent player activity distributed across games?
- How is a game's price category associated with its concurrent players and positive review ratio?
- How do single-player, multiplayer, and hybrid games differ?
- Which user tags and developers are represented in the dataset?
- Which numerical metrics have the strongest relationship with current concurrent players?

## Project structure

The repository brings together the components of the analytical workflow:

- **Parser** — collects data from the SteamSpy API.
- **`data/raw/`** — raw CSV files obtained during data collection.
- **`data/processed/`** — cleaned and processed data used for further analysis and visualization.
- **`analysis.ipynb`** — Jupyter Notebook containing data exploration, cleaning, processing, statistical analysis, and charts.
- **Dashboard** — an interactive analytical dashboard created with Tableau Public.

The exact names of individual files and subdirectories may vary depending on the repository's current structure.

## Dataset

The data was collected on **November 4, 2026**, through the public SteamSpy API. The parser processed 10 response pages, retrieving the first 10,000 entries in the catalogue.

The raw dataset consists of three related tables:

| Table | Description |
|---|---|
| `games.csv` | Basic information about games |
| `metrics.csv` | Current concurrent players, positive and negative reviews, estimated owner ranges, and data collection timestamp |
| `tags.csv` | User-assigned game tags and their vote counts |

After cleaning, feature engineering, and joining the tables, the final analytical dataset contains **9,956 unique games and 19 features**.

## Tools and technologies

- **Python** — primary programming language.
- **Pandas** — data loading, cleaning, transformation, joining, and analysis.
- **NumPy** — numerical operations.
- **Matplotlib** and **Seaborn** — data visualization.
- **Jupyter Notebook** — interactive analysis environment.
- **Tableau Public** — interactive dashboard development.

## Analysis workflow

1. Collect data from the SteamSpy API.
2. Explore the structure of the tables and assess data quality.
3. Remove duplicates and handle missing values.
4. Create additional analytical features:
   - `total_reviews` — total number of reviews;
   - `positive_ratio` — percentage of positive reviews;
   - `owners_mid` — midpoint of the estimated owner range;
   - `price_category` — game price category;
   - `game_mode` — game mode;
   - `primary_tag` — game's primary user tag;
   - `tags_count` — number of tags assigned to a game.
5. Join related tables using the `appid` key.
6. Perform descriptive statistics, grouping, aggregation, and ranking.
7. Conduct Spearman rank correlation analysis.
8. Build visualizations and an interactive dashboard.

## Key findings

- Audience distribution is highly uneven: the average current concurrent player count in the sample is **566.93**, while the median is only **5 players**.
- A free-to-play model alone does not guarantee high popularity or positive ratings.
- Games in the **Mid-tier** and **Standard** price categories have the highest average user ratings in the sample.
- Games with the hybrid **Single + Multi** mode show higher typical concurrent player counts than single-player-only games.
- Current concurrent player counts are more strongly associated with the number of reviews than with the percentage of positive reviews.

These findings describe relationships within the analyzed sample and do not establish causal effects.

## Dashboard

An interactive **Tableau Public** dashboard was created to explore the results. It includes key performance indicators, comparisons across price categories and game modes, charts by tags and developers, and interactive filters.

**Dashboard link:** *add the URL of the published Tableau Public visualization.*

## Reproducing the analysis

1. Clone the repository.
2. Make sure the dataset files are located in the corresponding project directories.
3. Install the required Python libraries: `pandas`, `numpy`, `matplotlib`, `seaborn`, and Jupyter.
4. Open `analysis.ipynb` in Jupyter Notebook or JupyterLab.
5. Run the notebook cells in order.

The notebook loads the source tables from `data/raw/`. To reproduce the analysis, make sure this relative directory structure is preserved.

## Research limitations

- The sample contains the first 10,000 entries returned by SteamSpy, not the entire Steam catalogue.
- The data represents a snapshot collected on **November 4, 2026**. Changes in popularity over time were not analyzed.
- SteamSpy owner estimates are provided as ranges and should be treated as approximate.
- Current concurrent player counts depend on the time of measurement and other external factors.
- Correlation does not imply causation.

Data source: [SteamSpy API](https://steamspy.com/api.php).
