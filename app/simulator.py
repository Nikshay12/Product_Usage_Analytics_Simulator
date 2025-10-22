import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def simulate_usage(num_users=100, num_features=5, days=30):
    features = [f"Feature_{i+1}" for i in range(num_features)]
    users = [f"User_{i+1}" for i in range(num_users)]
    start_date = datetime.now() - timedelta(days=days)
    records = []
    for user in users:
        for day in range(days):
            date = start_date + timedelta(days=day)
            for feature in features:
                usage_count = np.random.poisson(lam=np.random.randint(0, 5))
                records.append([user, feature, date.date(), usage_count])
    df = pd.DataFrame(records, columns=['user_id','feature','date','usage_count'])
    return df
