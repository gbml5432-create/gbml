import json
from scripts.clean import load_clean


def main():
    df = load_clean()

    hourly = df.groupby("Hour")["Rented Bike Count"].mean().round(1).to_dict()

    seasonal = df.groupby("Seasons")["Rented Bike Count"].mean().round(1).to_dict()

    holiday = df.groupby("Holiday")["Rented Bike Count"].mean().round(1).to_dict()

    temp_bins = pd.cut(df["Temperature(°C)"], bins=10)
    temp_avg = df.groupby(temp_bins, observed=True)["Rented Bike Count"].mean().round(1)
    temp_data = {str(k): v for k, v in temp_avg.items()}

    humidity_bins = pd.cut(df["Humidity(%)"], bins=10)
    humidity_avg = df.groupby(humidity_bins, observed=True)["Rented Bike Count"].mean().round(1)
    humidity_data = {str(k): v for k, v in humidity_avg.items()}

    rainfall_bins = pd.cut(df["Rainfall(mm)"], bins=[-0.1, 0, 1, 5, 10, 50, 100])
    rainfall_avg = df.groupby(rainfall_bins, observed=True)["Rented Bike Count"].mean().round(1)
    rainfall_data = {str(k): v for k, v in rainfall_avg.items()}

    wind_bins = pd.cut(df["Wind speed (m/s)"], bins=10)
    wind_avg = df.groupby(wind_bins, observed=True)["Rented Bike Count"].mean().round(1)
    wind_data = {str(k): v for k, v in wind_avg.items()}

    data = {
        "hourly": hourly,
        "seasonal": seasonal,
        "holiday": holiday,
        "temperature": temp_data,
        "humidity": humidity_data,
        "rainfall": rainfall_data,
        "wind": wind_data,
    }

    with open("docs/data.js", "w", encoding="utf-8") as f:
        f.write("window.DASH_DATA = ")
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write(";")

    print("docs/data.js 생성 완료")


if __name__ == "__main__":
    import pandas as pd
    main()