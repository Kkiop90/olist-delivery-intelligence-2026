<<<<<<< HEAD
from src.data_loader import load_data


DATASETS = (
    "olist_customers_dataset.csv",
    "olist_geolocation_dataset.csv",
    "olist_order_items_dataset.csv",
    "olist_order_payments_dataset.csv",
    "olist_order_reviews_dataset.csv",
    "olist_orders_dataset.csv",
    "olist_products_dataset.csv",
    "olist_sellers_dataset.csv",
    "product_category_name_translation.csv",
)


def main():
    for filename in DATASETS:
        frame = load_data(filename)
        print(f"\n{filename}")
        print(f"Shape: {frame.shape}")
        print(f"Columns: {', '.join(frame.columns)}")


if __name__ == "__main__":
    main()
=======
import pandas as pd
from pathlib import Path as path  
BASE_DIR = path(__file__).resolve().parent.parent

# Locate raw data
DATA_PATH = BASE_DIR / "data" / "raw"

datapath = path("data/raw")


files =["olist_customers_dataset.csv",
        "olist_geolocation_dataset.csv",
        "olist_order_items_dataset.csv",
        "olist_order_payments_dataset.csv",
        "olist_order_reviews_dataset.csv",
        "olist_orders_dataset.csv",
        "olist_products_dataset.csv",
        "olist_sellers_dataset.csv",
        "product_category_name_translation.csv"
        ]
data = {}
for filename in files:
    data[filename]= pd.read_csv(datapath/filename)
    print("n/"+"="*50)# making partiction between datasets
    print(f"\ndataset:{filename}")
    print("shape:",data[filename].shape)
    print("columns:",data[filename].columns.tolist())
    print(data[filename].head())
>>>>>>> c8dd04a57de76fd75d0af54c3aab67be3c0fb330
