import pandas as pd 
import matplotlib.pyplot as plt

def load_and_merge_all():
    try:
        merged = pd.read_csv("data/merged_ipl_data_2008_to_2023.csv", low_memory=False)
        if 'match_id' in merged.columns:
            return merged
    except:
        pass

    deliveries = pd.read_csv("data/deliveries.csv")
    matches = pd.read_csv("data/matches.csv")
    merged = deliveries.merge(matches[['id', 'season', 'date']], left_on='match_id', right_on='id', how='left')
    merged.drop(columns=['id'], inplace=True)
    return merged
