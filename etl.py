from os.path import exists

import pandas as pd
from sqlalchemy import create_engine
import os

username="root"
password="Mani%408248"
host="localhost"
port=3306
database="FIFA"

engine = create_engine(
    f"mysql+mysqlconnector://{username}:{password}@{host}:{port}/{database}"
)

data_folder= "datas"

for file in sorted(os.listdir(data_folder)):
    if not file.endswith(".csv"):
        continue
        print(f"this file is {file}")

    df=pd.read_csv(os.path.join(data_folder,file))

    df["ranks"]=df["ranks"].fillna(99)
    df["player_name"]=df["player_name"].str.title()

    existing_df = pd.read_sql(
    "SELECT player_id,player_name FROM players",
    engine
    )

    merged_df = df.merge(
    existing_df,
    on=["player_id","player_name"],
    how="left",
    indicator=True
    )

    new_df = merged_df[merged_df["_merge"] == "left_only"]
    new_df = new_df.drop(columns=["_merge"])

    if not new_df.empty:
        new_df.to_sql(
            "players",
            engine,
            index=False,
            if_exists="append",
        )
        print(f"Successfully merged {len(new_df)} players")
    else:
        print("No new players found")

print("All done")