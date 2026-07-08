import os
import pandas as pd

from config import OUTPUT_FOLDER


def export_to_excel(results, filename="6M_HA_Doji.xlsx"):
    """
    Export scan results to an Excel file.
    """

    os.makedirs(OUTPUT_FOLDER, exist_ok=True)

    filepath = os.path.join(OUTPUT_FOLDER, filename)

    df = pd.DataFrame(results)

    df.to_excel(filepath, index=False)

    print(f"\nResults exported to:\n{filepath}")