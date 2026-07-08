import os
import pandas as pd

from config import OUTPUT_FOLDER


def export_failed_symbols(failed_symbols):
    """
    Export failed symbols to a CSV file.
    """

    if not failed_symbols:
        return

    os.makedirs(OUTPUT_FOLDER, exist_ok=True)

    filepath = os.path.join(
        OUTPUT_FOLDER,
        "failed_symbols.csv"
    )

    df = pd.DataFrame(failed_symbols)

    df.to_csv(filepath, index=False)

    print(f"\nFailed symbols exported to:\n{filepath}")