from webscraping_dow_components import scrape_djia_tables
from process_dow_tables import process_tables


if __name__ == "__main__":
    dfs = scrape_djia_tables()
    names_tickers_dates, big_list_of_tickers = process_tables(dfs)

    for date, tickers in names_tickers_dates.items():
        print(f"-------------{date}---------------")
        print(tickers)
