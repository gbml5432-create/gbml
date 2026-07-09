import pandas as pd


def load_clean() -> pd.DataFrame:
    df = pd.read_csv("data/seoul_bike.csv", encoding="utf-8")

    print(f"원본 행 수: {len(df)}")
    print(f"중복 행 수: {df.duplicated().sum()}")
    print(f"결측치:\n{df.isnull().sum()}")

    df = df.drop_duplicates()

    df["Date"] = pd.to_datetime(df["Date"], format="%d/%m/%Y")

    df = df[df["Functioning Day"] == "Yes"].copy()

    print(f"정제 후 행 수: {len(df)}")
    return df


if __name__ == "__main__":
    df = load_clean()
    print(df.head())
    print(df.dtypes)