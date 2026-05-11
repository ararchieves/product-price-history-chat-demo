import os
import pickle
from keepa import Keepa
from dotenv import load_dotenv

from .constants import ASIN_LIST

load_dotenv()


def main():
    access_key = os.getenv("KEEPA_ACCESS_KEY")
    if not access_key:
        raise ValueError("KEEPA_ACCESS_KEY is not set in the .env file")

    client = Keepa(accesskey=access_key)

    print(f"Fetching products data for {len(ASIN_LIST)} products...")
    products_data = client.query(
        items=ASIN_LIST, domain="GB", offers=20, only_live_offers=True
    )

    print(f"Products data fetched successfully for {len(products_data)} products...")

    file_path = os.path.join("tmp", "products_data.pkl")
    os.makedirs(os.path.dirname(file_path), exist_ok=True)

    with open(file_path, "wb") as f:
        pickle.dump(products_data, f)

    print(f"Products data saved to {file_path}")


if __name__ == "__main__":
    main()
