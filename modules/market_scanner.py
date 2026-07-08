from concurrent.futures import ThreadPoolExecutor, as_completed
from tqdm import tqdm

from config import MAX_WORKERS
from modules.scanner import scan_stock

from modules.failed_exporter import export_failed_symbols


def scan_market(symbols):
    """
    Scan a list of stock symbols in parallel.
    Returns only matching stocks.
    """

    results = []
    failed_symbols = []

    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:

        future_to_symbol = {
            executor.submit(scan_stock, symbol): symbol
            for symbol in symbols
        }

        for future in tqdm(
            as_completed(future_to_symbol),
            total=len(symbols),
            desc="Scanning Stocks"
        ):

            symbol = future_to_symbol[future]

            try:
                result = future.result()

                if result is not None and result["Doji"]:
                    results.append(result)

            except Exception as e:

                failed_symbols.append({
                    "Symbol": symbol,
                    "Error": str(e)
                })
                
    export_failed_symbols(failed_symbols)

    return results