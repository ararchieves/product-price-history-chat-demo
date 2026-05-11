from datetime import datetime
import json
import os
import pickle


def keepa_time_minutes_to_utc_time(keepa_minutes):
    return datetime.fromtimestamp(((21564000 + keepa_minutes) * 60000) / 1000)


def main():
    data_path = os.path.join("tmp", "products_data.pkl")

    if not os.path.exists(data_path):
        raise FileNotFoundError(f"Data file not found at {data_path}")

    with open(data_path, "rb") as f:
        products_data = pickle.load(f)

    print(f"Loaded {len(products_data)} products data...")

    products_data_cleaned = {}
    for product_data in products_data:
        asin = product_data.get("asin")
        title = product_data.get("title")
        brand = product_data.get("brand")

        live_deals = product_data.get("deals", [])

        buybox_price_history = product_data["csv"][18]
        buybox_price_history_cleaned = []

        for i in range(0, len(buybox_price_history), 3):
            keepa_minutes = buybox_price_history[i]
            raw_price = buybox_price_history[i + 1]
            if raw_price < 0:
                continue
            time = keepa_time_minutes_to_utc_time(keepa_minutes).strftime(
                "%Y-%m-%dT%H:%M:%SZ"
            )
            price = float(raw_price) / 100.0
            buybox_price_history_cleaned.append([time, price])

        products_data_cleaned[asin] = {
            "buybox_price_history": buybox_price_history_cleaned,
            "live_deals": live_deals,
            "title": title,
            "brand": brand,
        }

    out_path = os.path.join("data", "products_data_cleaned.json")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(products_data_cleaned, f, indent=4)

    print(f"Wrote cleaned data to {out_path}")


if __name__ == "__main__":
    main()
