# 🏎️ Formula 1 Data Analysis – Who Is the Greatest Driver of All Time?

## 📌 Project Overview

This project analyzes historical Formula 1 data (1950–2023) to explore one central question:

> **Who is the greatest Formula 1 driver of all time?**

Using race results, lap times, qualifying data, and season statistics, we aim to compare drivers across different eras and evaluate dominance, consistency, and performance trends.

The project leverages publicly available datasets and official FIA data to provide a data-driven perspective on Formula 1 history.

---

## 🎯 Research Questions

### 1️⃣ Is Max Verstappen the most dominant driver ever?

Max Verstappen has recently dominated the championship season with an extraordinary points gap to his closest competitor.

But does that automatically make him the greatest of all time?

How does his dominance compare to drivers such as:

- Michael Schumacher
- Sebastian Vettel

Were they even more dominant in their prime?

We compare:

- Points gaps to teammates and competitors
- Win percentages
- Podium consistency
- Qualifying performance
- Championship margins

---

### 2️⃣ How can driver performance be measured objectively?

Evaluating a Formula 1 driver is complex because:

- Cars differ significantly between teams
- Regulations change frequently
- Only two drivers share identical machinery
- Strategies and weather affect outcomes

We investigate meaningful performance indicators such as:

- Teammate comparison (same car benchmark)
- Qualifying vs race delta
- Win-to-start ratio
- Points per race (normalized)
- Championship conversion rate
- Average finishing position
- Era-adjusted metrics

---

### 3️⃣ How has driver performance evolved over time?

Has Formula 1 become:

- Faster?
- More competitive?
- More predictable?
- More data-driven?

We analyze:

- Lap time evolution
- Win distribution per season
- Points spread across top drivers
- Performance gaps between teams
- Changes in race competitiveness

---

### 4️⃣ (Dropped Scope) Practice vs Race Representativeness

Initially, we planned to analyze whether free practice data can reliably predict race performance and tire degradation behavior.

However, this analysis was removed to keep the project focused and manageable.

---

## 📊 Data Sources

### 🗂 Kaggle – Formula 1 World Championship (1950–2023)

Dataset:

- [https://www.kaggle.com/datasets/rohanrao/formula-1-world-championship-1950-2020/data](https://www.kaggle.com/datasets/rohanrao/formula-1-world-championship-1950-2020/data)

Contents:

- 14 CSV files
- 120+ columns
- Covers all seasons from 1950 to 2023
- Includes:
  - Drivers
  - Constructors
  - Races
  - Results
  - Qualifying
  - Lap times
  - Pit stops
  - Circuits

---

### 🏁 FIA Official Data

- Race lap analysis reports
- Official timing sheets
- Historical archives

Examples:

- [https://www.fia.com/f1-archives](https://www.fia.com/f1-archives)
- Official race lap analysis PDFs

---

### 🔌 APIs

- FastF1 (Python API)
- F1 telemetry APIs
- Public F1 API endpoints

---

## 📦 Data Collection

To download the Kaggle dataset:

1. Install the Kaggle CLI:

```bash
pip install kaggle
```

2. Create a `kaggle.json` API credential file:
   [https://github.com/Kaggle/kaggle-api#api-credentials](https://github.com/Kaggle/kaggle-api#api-credentials)

3. Place the file in:

```
~/.kaggle/kaggle.json
```

4. Run:

```bash
python fetch_data.py
```

Data will be stored in:

```
data/raw
```

---

## 📁 Data Structure Overview

### Example: `races.csv`

| Column      | Type         | Description            |
| ----------- | ------------ | ---------------------- |
| raceId      | Integer (PK) | Unique race identifier |
| year        | Integer      | Season year            |
| round       | Integer      | Round number in season |
| circuitId   | Integer (FK) | Circuit reference      |
| name        | String       | Grand Prix name        |
| date        | Date         | Race date              |
| time        | Time         | Race start time        |
| fp1_date    | Date         | Free Practice 1 date   |
| quali_date  | Date         | Qualifying date        |
| sprint_date | Date         | Sprint race date       |

Other tables include:

- `drivers.csv`
- `constructors.csv`
- `results.csv`
- `lap_times.csv`
- `pit_stops.csv`
- `qualifying.csv`

The dataset contains:

- Integer IDs (primary & foreign keys)
- Strings
- Floats
- Date & Time fields

---

## 🔧 Preprocessing

The dataset is already well structured.

Our approach:

- Keep separate DataFrames instead of building one massive merged table
- Merge only when necessary
- Normalize metrics for cross-era comparison
- Handle regulation-based scoring changes (e.g., points systems)

Minimal cleaning was required.

---

## 📈 Methodology Overview

To evaluate greatness across eras, we:

1. Normalize season points (account for scoring changes)
2. Compare drivers against teammates (same machinery benchmark)
3. Adjust for number of races per season
4. Compute dominance indices
5. Analyze performance consistency metrics
6. Investigate long-term trends in competitiveness

---

## ⚖️ Challenges

- Rule changes across decades
- Different points systems
- Reliability differences (DNFs)
- Varying number of races per season
- Hybrid era vs V10/V8 eras
- Safety evolution
- Car development gaps

Direct comparisons require careful normalization.

---

## 📜 License

This project uses publicly available datasets.
Please refer to the respective dataset licenses on Kaggle and FIA before redistribution.

**Team**
Riccardo Landolfo
Joel Meier
