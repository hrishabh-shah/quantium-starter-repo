import pandas as pd
import glob

# Step 1: Load all CSVs from data folder
files = glob.glob("data/*.csv")

dfs = []

for file in files:
    df = pd.read_csv(file)

    # Step 2: Keep only Pink Morsels
    df = df[df['product'] == 'pink morsel']

    # Step 3: Create new "sales" field (quantity × price)
    df['sales'] = df['quantity'] * df['price']

    # Step 4: Select final fields
    df = df[['sales', 'date', 'region']]

    dfs.append(df)

# Step 5: Combine all the cleaned data into one DataFrame
final_df = pd.concat(dfs, ignore_index=True)

# Step 6: Export to CSV
final_df.to_csv("output.csv", index=False)

print("Processing complete! File saved as output.csv")
