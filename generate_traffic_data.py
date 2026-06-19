import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import os

np.random.seed(101)
random.seed(101)

def generate_clickstream(num_sessions=150):
    pages = ['/home', '/features', '/pricing', '/checkout', '/confirmation']
    sources = ['Google', 'LinkedIn', 'Direct', 'Newsletter']
    data = []
    
    start_time = datetime(2026, 6, 1, 10, 0, 0)
    
    for i in range(num_sessions):
        session_id = f"SESS_{5000 + i}"
        user_id = f"USR_{2000 + random.randint(1, 80)}"
        source = random.choice(sources)
        
        # Determine how deep the user goes into the funnel
        behavior_type = np.random.choice(['bounce', 'browse', 'purchase'], p=[0.3, 0.5, 0.2])
        
        if behavior_type == 'bounce':
            session_pages = ['/home']
        elif behavior_type == 'browse':
            session_pages = ['/home', '/features', '/pricing']
        else:
            session_pages = ['/home', '/features', '/pricing', '/checkout', '/confirmation']
            
        current_time = start_time + timedelta(minutes=random.randint(1, 1440))
        
        for page in session_pages:
            # Random time spent on each page (in seconds)
            time_spent = random.randint(10, 180) if page != '/confirmation' else 0
            data.append([session_id, user_id, current_time.strftime('%Y-%m-%d %H:%M:%S'), page, source, time_spent])
            current_time += timedelta(seconds=time_spent + random.randint(2, 5))
            
    df = pd.DataFrame(data, columns=['session_id', 'user_id', 'timestamp', 'page', 'traffic_source', 'time_spent_seconds'])
    
    os.makedirs('data', exist_ok=True)
    df.to_csv('data/raw_web_traffic.csv', index=False)
    print("✅ Web traffic clickstream data generated at 'data/raw_web_traffic.csv'")

if __name__ == "__main__":
    generate_clickstream()