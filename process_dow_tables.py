import pandas as pd
import re
from mapping_company_tickers import company_ticker_mapping  

def process_tables(dfs):
    names_tickers_dates = {}
    big_list_of_tickers = []

    for key, item in dfs.items():
        df = item['data']
        idx = df.index[df[0] == "Dropped from Average"].min()
        if pd.notna(idx):
            df = df.loc[:idx-1]

        tickers = [
            re.sub(r"[^A-Za-z0-9.\- ]", "", str(company)).strip() 
            for company in df.values.flatten().tolist()
        ]

        try:
            date_format = pd.to_datetime(item['heading']).date()
            names_tickers_dates[date_format] = tickers
        except:
            names_tickers_dates[item['heading']] = tickers

        big_list_of_tickers.extend(tickers)
        dfs[key]['data'] = df
        
    '''Using big_list_of_ticker we generate a dictionary mapping of the companies and tickers.
    This was done using Claude. I copied the printed list of the companies and asked Claude to create
    a Python dictionary mapping the companies and the mappings.
    '''

    # Map companies to tickers
    for date in names_tickers_dates.keys():
        names_tickers_dates[date] = [company_ticker_mapping.get(val) for val in names_tickers_dates[date]]

    return names_tickers_dates, big_list_of_tickers









# # remove dropped 
# names_tickers_dates = {}
# name_tickers_map = {}
# big_list_of_tickers = []

# for key in dfs.keys():
#     df = dfs[key]['data']
#     idx = df.index[df[0] == "Dropped from Average"].min()

#     # Keep only rows above it
#     if pd.notna(idx):  # check if "Dropped" exists
#         df = df.loc[:idx-1]
#     arr = []

#     tickers = df.values.flatten().tolist()
#     tickers = [
#     re.sub(r"[^A-Za-z0-9.\- ]", "", str(company)).strip() 
#     for company in tickers
#     ]

#     try:
#         date_format =  pd.to_datetime(dfs[key]['heading']).date()
#         names_tickers_dates[date_format] = tickers
#     except:
#         names_tickers_dates[dfs[key]['heading']] = tickers

#     big_list_of_tickers.extend(tickers)

#     dfs[key]['data'] = df

# '''Using big_list_of_ticker we generate a dictionary mapping of the companies and tickers.
#    This was done using Claude. I copied the printed list of the companies and asked Claude to create
#    a Python dictionary mapping the companies and the mappings.
# '''

# for date in names_tickers_dates.keys():
#     names_tickers_dates[date] = [company_ticker_mapping.get(val) for val in names_tickers_dates[date]]
#     print(f"-------------{date}---------------")
#     print(names_tickers_dates[date])


