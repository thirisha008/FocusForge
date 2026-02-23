import pandas as pd

python_data = "../data/processed/python_daily_summary.csv"
rescue_data = "../data/raw/rescuetime_daily.csv"
manual_data = "../manual_inputs/daily_habits.csv"

output_file = "../data/processed/merged_dataset.csv"

# Load datasets
df_python = pd.read_csv(python_data)
df_rescue = pd.read_csv(rescue_data)
df_manual = pd.read_csv(manual_data)

# Normalize column names
df_python.rename(columns={'Date': 'date'}, inplace=True)
df_rescue.rename(columns={'Date': 'date'}, inplace=True)
df_manual.rename(columns={'Date': 'date'}, inplace=True)

# Merge all
df = df_python.merge(df_rescue, on='date', how='outer')
df = df.merge(df_manual, on='date', how='outer')

df.fillna(0, inplace=True)

df.to_csv(output_file, index=False)

print("✅ Data merged successfully!")