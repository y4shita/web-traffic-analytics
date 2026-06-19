import os
import random
import numpy as np
import pandas as pd
from datetime import datetime, timedelta

def generate_clickstream():
    # 1. Force Python to find the absolute directory of this script
    script_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(script_dir, 'data')
    os.makedirs(data_dir, exist_ok=True)
    
    np.random.seed(101)
    random.seed(101)
    
    pages = ['/home', '/features', '/pricing', '/checkout', '/confirmation']
    sources = ['Google', 'LinkedIn', 'Direct', 'Newsletter']
    data = []
    
    start_time = datetime(2026, 6, 1, 10, 0, 0)
    
    for i in range(150):
        session_id = f"SESS_{5000 + i}"
        user_id = f"USR_{2000 + random.randint(1, 80)}"
        source = random.choice(sources)
        
        behavior_type = np.random.choice(['bounce', 'browse', 'purchase'], p=[0.3, 0.5, 0.2])
        
        if behavior_type == 'bounce':
            session_pages = ['/home']
        elif behavior_type == 'browse':
            session_pages = ['/home', '/features', '/pricing']
        else:
            session_pages = ['/home', '/features', '/pricing', '/checkout', '/confirmation']
            
        current_time = start_time + timedelta(minutes=random.randint(1, 1440))
        
        for page in session_pages:
            time_spent = random.randint(10, 180) if page != '/confirmation' else 0
            data.append([session_id, user_id, current_time.strftime('%Y-%m-%d %H:%M:%S'), page, source, time_spent])
            current_time += timedelta(seconds=time_spent + random.randint(2, 5))
            
    df = pd.DataFrame(data, columns=['session_id', 'user_id', 'timestamp', 'page', 'traffic_source', 'time_spent_seconds'])
    
    # Save using absolute path
    target_path = os.path.join(data_dir, 'raw_web_traffic.csv')
    df.to_csv(target_path, index=False)
    print(f"✅ Web traffic clickstream data successfully created at:\n   👉 {target_path}")

if __name__ == "__main__":
    generate_clickstream()