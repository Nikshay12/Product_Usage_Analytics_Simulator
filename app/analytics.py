import pandas as pd

def compute_metrics(df):
    metrics = df.groupby('feature').agg(
        total_usage=pd.NamedAgg(column='usage_count', aggfunc='sum'),
        avg_daily_usage=pd.NamedAgg(column='usage_count', aggfunc='mean'),
        unique_users=pd.NamedAgg(column='user_id', aggfunc=lambda x: x.nunique())
    ).reset_index()
    return metrics
