import os
import pandas as pd

def analyze_web_traffic():
    # 1. Force Python to find the absolute directory of this script
    script_dir = os.path.dirname(os.path.abspath(__file__))
    raw_path = os.path.join(script_dir, 'data', 'raw_web_traffic.csv')
    processed_path = os.path.join(script_dir, 'data', 'processed_user_journeys.csv')
    
    if not os.path.exists(raw_path):
        raise FileNotFoundError(f"Missing raw data file! Please run generate_traffic_data.py first. Checked: {raw_path}")
        
    # 2. Load Data
    df = pd.read_csv(raw_path)
    
    print("\n🌐 --- WEB TRAFFIC & BEHAVIORAL ANALYTICS REPORT --- 🌐\n")
    
    # 3. High-Level Metrics
    total_pageviews = len(df)
    total_sessions = df['session_id'].nunique()
    total_users = df['user_id'].nunique()
    
    print(f"🔹 Total Unique Visitors: {total_users}")
    print(f"🔹 Total Sessions Recorded: {total_sessions}")
    print(f"🔹 Total Pageviews: {total_pageviews}")
    
    session_durations = df.groupby('session_id')['time_spent_seconds'].sum()
    avg_duration_minutes = (session_durations.mean()) / 60
    print(f"🔹 Avg. Session Duration: {avg_duration_minutes:.2f} minutes\n")
    
    print("-------------------------------------------------")
    print("🗺️ USER JOURNEY & FUNNEL DROP-OFF POINTS")
    print("-------------------------------------------------")
    
    # 4. Funnel Analysis
    funnel = df.groupby('page')['session_id'].nunique().reindex([
        '/home', '/features', '/pricing', '/checkout', '/confirmation'
    ])
    
    print("\nPage Path Navigation Funnel:")
    for page, sessions in funnel.items():
        percentage = (sessions / total_sessions) * 100
        print(f"  📍 {page:<15} -> {sessions} active sessions ({percentage:.1f}%)")
        
    session_page_counts = df.groupby('session_id')['page'].count()
    bounced_sessions = (session_page_counts == 1).sum()
    bounce_rate = (bounced_sessions / total_sessions) * 100
    print(f"\n🚨 Website Bounce Rate: {bounce_rate:.2f}%")

    print("\n-------------------------------------------------")
    print("🚦 ACQUISITION CHANNELS")
    print("-------------------------------------------------")
    source_distribution = df.drop_duplicates('session_id')['traffic_source'].value_counts()
    for source, count in source_distribution.items():
        print(f"  • {source:<12}: {count} sessions")

    # 5. Export Mapped User Paths
    user_journeys = df.sort_values(['session_id', 'timestamp']).groupby('session_id')['page'].apply(lambda x: ' -> '.join(x)).reset_index()
    user_journeys.columns = ['session_id', 'full_user_path']
    
    user_journeys.to_csv(processed_path, index=False)
    print(f"\n💾 User paths mapped and saved to:\n   👉 {processed_path}")

if __name__ == "__main__":
    analyze_web_traffic()