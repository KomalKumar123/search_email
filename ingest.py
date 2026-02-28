import pandas as pd
import sqlite3
import os

folder_path = "data"
conn = sqlite3.connect("students.db")

all_data = []

for file in os.listdir(folder_path):
    if file.endswith(".xlsx"):
        path = os.path.join(folder_path, file)

        df = pd.read_excel(path, header=1)

        df.columns = [
            "id", "cnf_id", "txn_id", "participation_type",
            "amount", "name", "mobile", "email", "organization"
        ]

        df["source_file"] = file
        all_data.append(df)

final_df = pd.concat(all_data, ignore_index=True)

final_df.to_sql("students", conn, if_exists="replace", index=False)

# Create index for fast search
conn.execute("CREATE INDEX IF NOT EXISTS idx_email ON students(email)")
conn.commit()

print("✅ Data loaded successfully!")