import pandas as pd

input_file = "../data/raw/python_app_usage.csv"
output_file = "../data/processed/python_daily_summary.csv"

df = pd.read_csv(input_file)

# Convert timestamp
df['Timestamp'] = pd.to_datetime(df['Timestamp'])
df['Date'] = df['Timestamp'].dt.date

# Count app usage frequency
summary = df.groupby(['Date', 'AppName']).size().reset_index(name='UsageCount')

# Pivot (apps as columns)
pivot_df = summary.pivot(index='Date', columns='AppName', values='UsageCount').fillna(0)

pivot_df.to_csv(output_file)

print("✅ Python data aggregated!")