import pandas as pd
from sklearn.cluster import KMeans
import numpy as np

# Simulated valid users dataset
def authenticate_user(user_id):
    try:
        df = pd.read_csv("valid_users.csv")
        return user_id in df["user_id"].values
    except Exception:
        return False

def analyze_crime_data(df):
    result = pd.DataFrame()

    # check if dataset has coordinates
    if ('Latitude' in df.columns and 'Longitude' in df.columns) or ('X' in df.columns and 'Y' in df.columns):
        if 'Latitude' in df.columns and 'Longitude' in df.columns:
            coords = df[['Latitude', 'Longitude']].dropna()
        else:
            coords = df[['X', 'Y']].dropna()
            coords = coords.rename(columns={"X": "Latitude", "Y": "Longitude"})  # standardize

        if not coords.empty:
            kmeans = KMeans(n_clusters=3, random_state=42)
            coords['Cluster'] = kmeans.fit_predict(coords[['Latitude', 'Longitude']])
            result = coords
        else:
            result = pd.DataFrame({"Error": ["No coordinate data found for clustering."]})
    else:
        result = pd.DataFrame({"Error": ["Latitude/Longitude or X/Y columns required for clustering."]})

    return result
