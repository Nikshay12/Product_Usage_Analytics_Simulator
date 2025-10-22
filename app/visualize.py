import matplotlib.pyplot as plt
import seaborn as sns

def plot_feature_trends(df):
    df_daily = df.groupby(['date','feature'])['usage_count'].sum().reset_index()
    plt.figure(figsize=(10,6))
    sns.lineplot(data=df_daily,x='date',y='usage_count',hue='feature',marker='o')
    plt.title('Daily Feature Usage Trends')
    plt.xlabel('Date')
    plt.ylabel('Total Usage')
    plt.xticks(rotation=45)
    plt.tight_layout()
    return plt
