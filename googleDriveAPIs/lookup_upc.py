# onenote:google drive api
# https://grok.com/c/437773a5-a6c5-4a68-8e00-323e43b4c7a2?rid=e132a4d2-b20c-4450-b20d-54cdcd4b2fb0
##########################################
# python lookup_upc.py 012345678901
###########################################

import sys
import pyodbc

INVENTORY_CONNECTION_STRING = (
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=sn--atlantis-tillie.database.windows.net,1433;"
    "DATABASE=bhs_inventory1;"
    "UID=tillie;"
    "PWD=Matilda61615!;"
)

def lookup_upc(upc: str) -> None:
    """Look up a single UPC (vc_GTIN) in tb_GTINmfg and print the results."""
    conn = None
    try:
        conn = pyodbc.connect(INVENTORY_CONNECTION_STRING)
        cursor = conn.cursor()

        sql = """
            SELECT
                vc_sku,
                vc_GTIN,
                vc_mfg,
                dt_updated,
                vc_source
            FROM [dbo].[tb_GTINmfg]
            WHERE vc_GTIN = ?
        """
        cursor.execute(sql, (upc,))
        rows = cursor.fetchall()

        if not rows:
            print(f"No records found for UPC: {upc}")
            return

        print(f"Found {len(rows)} record(s) for UPC: {upc}\n")
        print(f"{'SKU':<20} | {'GTIN (UPC)':<20} | {'MFG':<25} | {'Updated':<20} | {'Source'}")
        print("-" * 100)

        for row in rows:
            sku      = row.vc_sku or ""
            gtin     = row.vc_GTIN or ""
            mfg      = row.vc_mfg or ""
            updated  = row.dt_updated.strftime("%Y-%m-%d %H:%M:%S") if row.dt_updated else ""
            source   = row.vc_source or ""
            print(f"{sku:<20} | {gtin:<20} | {mfg:<25} | {updated:<20} | {source}")

    except pyodbc.Error as e:
        print(f"Database error: {e}")
    finally:
        if conn:
            conn.close()


if __name__ == "__main__":
    if len(sys.argv) > 1:
        upc_to_lookup = sys.argv[1].strip()
    else:
        upc_to_lookup = input("Enter UPC to look up: ").strip()

    if not upc_to_lookup:
        print("No UPC provided. Exiting.")
        sys.exit(1)

    lookup_upc(upc_to_lookup)
