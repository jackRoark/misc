# onenote:google drive api
import os
import pyodbc
from datetime import datetime

# Auth libraries (handles credentials)
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow

# API client builder (KEEP THIS - interacts with Drive and Sheets APIs)
from googleapiclient.discovery import build


INVENTORY_CONNECTION_STRING = (
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=sn--atlantis-tillie.database.windows.net,1433;"
    "DATABASE=bhs_inventory1;"
    "UID=tillie;"  
    "PWD=Matilda61615!;"  
)

SCOPES = [
    'https://www.googleapis.com/auth/drive.readonly',
    'https://www.googleapis.com/auth/spreadsheets.readonly'
]

def get_credentials():
    creds = None
    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                'client_secret.json', SCOPES
            )
            creds = flow.run_local_server(port=0)
        with open('token.json', 'w') as token:
            token.write(creds.to_json())
    return creds

def main():
    print("Authenticating...")
    credentials = get_credentials()
    drive_service = build('drive', 'v3', credentials=credentials)
    sheets_service = build('sheets', 'v4', credentials=credentials)

    # Connect to SQL Server
    print("Connecting to SQL Server...")
    conn = pyodbc.connect(INVENTORY_CONNECTION_STRING)
    cursor = conn.cursor()

    # 2. Search for Google Sheets matching the query '260128' in their title
    print("Searching for Sheets with '[19|18]*_MD' in the title...")       #|||||||||||||||||||||||||||||||||       
    query = ("mimeType='application/vnd.google-apps.spreadsheet' and "  #|||||||||||||||||||||||||||||||||         
                "(name contains '19' OR name contains '18') and "                             #|||||||||||||||||||||||||||||||||
                "name contains '_MD' and "                              #|||||||||||||||||||||||||||||||||
                "not name contains '_reprints' and "                              #|||||||||||||||||||||||||||||||||
                "trashed = false")                                      #|||||||||||||||||||||||||||||||||
    
    results = drive_service.files().list(
        q=query, 
        fields="files(id, name)"
    ).execute()
    
    files = results.get('files', [])

    if not files:
        print("No matching Google Sheets found.")
        cursor.close()
        conn.close()
        return

    print(f"Found {len(files)} matching Sheet(s).\n")

    # 3. Iterate through each matching spreadsheet
    for file in files:
        spreadsheet_id = file['id']
        spreadsheet_name = file['name']
        # print(f"=========================================="*2) 
        print(f"Processing Sheet: '{spreadsheet_name}' (ID: {spreadsheet_id})")
        # print(f"=========================================="*2)
# '''
        try:
            # Fetch the data from the first sheet (e.g., cell A1 to Z2000)
            sheet_metadata = sheets_service.spreadsheets().get(spreadsheetId=spreadsheet_id).execute()
            first_sheet_name = sheet_metadata['sheets'][0]['properties']['title']
            
            range_name = f"'{first_sheet_name}'!A1:Z2000"
            result = sheets_service.spreadsheets().values().get(
                spreadsheetId=spreadsheet_id, 
                range=range_name
            ).execute()
            
            rows = result.get('values', [])
            if not rows:
                print("  [Warning] Sheet is empty.")
                continue

            # Identify the column indices of 'sku' and 'upc' headers
            headers = [col.lower().strip() for col in rows[0]]
            
            sku_idx = None
            upc_idx = None
            mfg_idx = None
            
            if 'sku' in headers:
                sku_idx = headers.index('sku')
            if 'upc' in headers:
                upc_idx = headers.index('upc')
            if 'mfg' in headers:
                mfg_idx = headers.index('mfg')

            if sku_idx is None and upc_idx is None:
                print("  [Warning] Could not find 'sku' or 'upc' column headers on this sheet.")
                continue

            # Print column status
            found_cols = []
            if sku_idx is not None: found_cols.append("SKU")
            if upc_idx is not None: found_cols.append("UPC")
            if mfg_idx is not None: found_cols.append("MFG")
            print(f"  Found columns: {', '.join(found_cols)}")
            print(f"  {'-' * 80}")
            print(f"  {'Row':<5} | {'SKU':<20} | {'UPC':<20} | {'mfg':<20} | {'foundIn':<20}")
            print(f"  {'-' * 80}")

            # 4. Export / Print row data
            for i, row in enumerate(rows[1:], start=2):
                sku_val = row[sku_idx] if (sku_idx is not None and len(row) > sku_idx) else "N/A"
                upc_val = row[upc_idx] if (upc_idx is not None and len(row) > upc_idx) else "N/A"
                mfg_val = row[mfg_idx] if (mfg_idx is not None and len(row) > mfg_idx) else "N/A"
                
                # Only print if there is data in either column
                if sku_val != "N/A" and upc_val != "N/A" and upc_val != "000000000000":
                    print(f"  {i:<5} | {sku_val:<20} | {upc_val:<20} | {mfg_val:<20} | {spreadsheet_name:<20}")

                    # UPSERT into tb_GTINmfg
                    # Match on vc_sku, vc_GTIN, vc_mfg.
                    # If matched: update only dt_updated and vc_source.
                    # If not matched: insert all columns.
                    merge_sql = """
                    MERGE INTO [dbo].[tb_GTINmfg] AS target
                    USING (SELECT ? AS vc_sku, ? AS vc_GTIN, ? AS vc_mfg) AS source
                    ON target.vc_sku = source.vc_sku
                       AND target.vc_GTIN = source.vc_GTIN
                       AND target.vc_mfg = source.vc_mfg
                    WHEN MATCHED THEN
                        UPDATE SET
                            dt_updated = GETDATE(),
                            vc_source = ?
                    WHEN NOT MATCHED THEN
                        INSERT (vc_sku, vc_GTIN, vc_mfg, dt_updated, vc_source)
                        VALUES (source.vc_sku, source.vc_GTIN, source.vc_mfg, GETDATE(), ?);
                    """
                    cursor.execute(merge_sql, (sku_val, upc_val, mfg_val, spreadsheet_name, spreadsheet_name))
                    conn.commit()

            print()

        except Exception as e:
            print(f"  [Error] Failed to process sheet: {e}\n")

    cursor.close()
    conn.close()
    print("Database connection closed.")
# '''
if __name__ == '__main__':
    main()
