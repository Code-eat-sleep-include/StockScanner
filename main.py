# from modules.symbol_manager import get_nse_symbols
# from modules.market_scanner import scan_market
# from modules.exporter import export_to_excel

# import time

# symbols = get_nse_symbols()

# start_time = time.time()

# results = scan_market(symbols)

# end_time = time.time()

# export_to_excel(results)

# elapsed_time = end_time - start_time

# minutes = int(elapsed_time // 60)
# seconds = int(elapsed_time % 60)

# print("\n" + "=" * 45)

# print("NSE Scan Completed")

# print(f"Total Stocks : {len(symbols)}")
# print(f"Doji Stocks  : {len(results)}")
# print(f"Time Taken   : {minutes}m {seconds}s")

# print("=" * 45)

from modules.symbol_manager import load_master

df = load_master()

print(df.columns.tolist())