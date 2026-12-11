# Steam Game Finder

Steam Game Finder helps players find games by genre and budget. It ranks matching games by positive review percentage and lets users compare two games side by side. A game needs at least 100 reviews to appear in the ranking.

## How to run

Open a terminal in the project folder and run:

```bash
python -m pip install streamlit pandas
python -m streamlit run streamlit_app.py
```

## Data source

The app uses `steam.csv` from [Steam Store Games](https://www.kaggle.com/datasets/nikdavis/steam-store-games) by Nik Davis, licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The data was collected in 2019. Prices are shown in British pounds.