import os
import pandas as pd

DATA_FOLDER = "data"

deleted = 0

for filename in os.listdir(DATA_FOLDER):

    if not filename.endswith(".csv"):
        continue

    filepath = os.path.join(DATA_FOLDER, filename)

    try:
        df = pd.read_csv(filepath)

        # Delete if empty
        if df.empty:
            os.remove(filepath)
            print(f"Deleted: {filename}")
            deleted += 1

    except Exception:
        # Delete unreadable/corrupted files
        os.remove(filepath)
        print(f"Deleted corrupted: {filename}")
        deleted += 1

print(f"\nDeleted {deleted} corrupted cache files.")