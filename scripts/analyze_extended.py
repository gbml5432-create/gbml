import json
import pandas as pd
from scripts.clean import load_clean


def main():
    df = load_clean()

    df["Month"] = df["Date"].dt.month
    df["DayOfWeek"] = df["Date"].dt.dayofweek
    df["DayName"] = df["Date"].dt.day_name()

    hourly = df.groupby("Hour")["Rented Bike Count"].mean().round(1).to_dict()

    seasonal = df.groupby("Seasons")["Rented Bike Count"].mean().round(1).to_dict()

    holiday = df.groupby("Holiday")["Rented Bike Count"].mean().round(1).to_dict()

    monthly = df.groupby("Month")["Rented Bike Count"].mean().round(1).to_dict()

    dow = df.groupby("DayOfWeek")["Rented Bike Count"].mean().round(1).to_dict()
    dow_labels = ["월", "화", "수", "목", "금", "토", "일"]
    dow_data = {dow_labels[k]: v for k, v in dow.items()}

    temp_bins = pd.cut(df["Temperature(°C)"], bins=15)
    temp_avg = df.groupby(temp_bins, observed=True)["Rented Bike Count"].mean().round(1)
    temp_data = {str(k): v for k, v in temp_avg.items()}

    humidity_bins = pd.cut(df["Humidity(%)"], bins=10)
    humidity_avg = df.groupby(humidity_bins, observed=True)["Rented Bike Count"].mean().round(1)
    humidity_data = {str(k): v for k, v in humidity_avg.items()}

    rainfall_bins = pd.cut(df["Rainfall(mm)"], bins=[-0.1, 0, 1, 5, 10, 20, 50, 100])
    rainfall_avg = df.groupby(rainfall_bins, observed=True)["Rented Bike Count"].mean().round(1)
    rainfall_data = {str(k): v for k, v in rainfall_avg.items()}

    wind_bins = pd.cut(df["Wind speed (m/s)"], bins=10)
    wind_avg = df.groupby(wind_bins, observed=True)["Rented Bike Count"].mean().round(1)
    wind_data = {str(k): v for k, v in wind_avg.items()}

    season_hourly = df.groupby(["Seasons", "Hour"])["Rented Bike Count"].mean().round(1).unstack(fill_value=0)
    season_hourly_data = {season: season_hourly.loc[season].to_dict() for season in season_hourly.index}

    season_monthly = df.groupby(["Seasons", "Month"])["Rented Bike Count"].mean().round(1).unstack(fill_value=0)
    season_monthly_data = {season: season_monthly.loc[season].to_dict() for season in season_monthly.index}

    temp_scatter = df[["Temperature(°C)", "Rented Bike Count"]].sample(n=min(2000, len(df)), random_state=42)
    temp_scatter_data = {"x": temp_scatter["Temperature(°C)"].tolist(), "y": temp_scatter["Rented Bike Count"].tolist()}

    humidity_scatter = df[["Humidity(%)", "Rented Bike Count"]].sample(n=min(2000, len(df)), random_state=42)
    humidity_scatter_data = {"x": humidity_scatter["Humidity(%)"].tolist(), "y": humidity_scatter["Rented Bike Count"].tolist()}

    data = {
        "hourly": hourly,
        "seasonal": seasonal,
        "holiday": holiday,
        "monthly": monthly,
        "dayOfWeek": dow_data,
        "temperature": temp_data,
        "humidity": humidity_data,
        "rainfall": rainfall_data,
        "wind": wind_data,
        "seasonHourly": season_hourly_data,
        "seasonMonthly": season_monthly_data,
        "tempScatter": temp_scatter_data,
        "humidityScatter": humidity_scatter_data,
    }

    with open("docs/data.js", "w", encoding="utf-8") as f:
        f.write("window.DASH_DATA = ")
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write(";")

    print("docs/data.js 확장 생성 완료")


if __name__ == "__main__":
    main()