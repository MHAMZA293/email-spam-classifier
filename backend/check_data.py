import pandas as pd

files = [
    "data/completeSpamAssassin.csv",
    "data/enronSpamSubset.csv",
    "data/lingSpam.csv"
]

for file in files:
    print("=" * 80)
    print(file)

    df = pd.read_csv(file)

    print(df.head())
    print("\nColumns:")
    print(df.columns.tolist())
    print("\nShape:")
    print(df.shape)
    print("\n")