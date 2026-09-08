import google.auth
from googleapiclient.discovery import build

def main():
    # 1. Authenticate using the credentials configured via gcloud
    print("Authenticating...")
    credentials, project_id = google.auth.default(
        scopes=[
            'https://www.googleapis.com/auth/drive.readonly',
            'https://www.googleapis.com/auth/spreadsheets.readonly'
        ]
    )
    
    drive_service = build('drive', 'v3', credentials=credentials)
    sheets_service = build('sheets', 'v4', credentials=credentials)

    # 2. Search for Google Sheets matching the query '260' in their title
    print("Searching for Sheets with '260' in the title...")
    query = "mimeType='application/vnd.google-apps.spreadsheet' and name contains '260' and trashed = false"
    
    results = drive_service.files().list(
        q=query, 
        fields="files(id, name)"
    ).execute()
    
    files = results.get('files', [])

    if not files:
        print("No matching Google Sheets found.")
        return

    print(f"Found {len(files)} matching Sheet(s).\n")

    # 3. Iterate through each matching spreadsheet
    for file in files:
        spreadsheet_id = file['id']
        spreadsheet_name = file['name']
        print(f"==========================================")
        print(f"Processing Sheet: '{spreadsheet_name}' (ID: {spreadsheet_id})")
        print(f"==========================================")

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
            
            if 'sku' in headers:
                sku_idx = headers.index('sku')
            if 'upc' in headers:
                upc_idx = headers.index('upc')

            if sku_idx is None and upc_idx is None:
                print("  [Warning] Could not find 'sku' or 'upc' column headers on this sheet.")
                continue

            # Print column status
            found_cols = []
            if sku_idx is not None: found_cols.append("SKU")
            if upc_idx is not None: found_cols.append("UPC")
            print(f"  Found columns: {', '.join(found_cols)}")
            print(f"  {'-' * 40}")
            print(f"  {'Row':<5} | {'SKU':<20} | {'UPC':<20}")
            print(f"  {'-' * 40}")

            # 4. Export / Print row data
            for i, row in enumerate(rows[1:], start=2):
                sku_val = row[sku_idx] if (sku_idx is not None and len(row) > sku_idx) else "N/A"
                upc_val = row[upc_idx] if (upc_idx is not None and len(row) > upc_idx) else "N/A"
                
                # Only print if there is data in either column
                if sku_val != "N/A" or upc_val != "N/A":
                    print(f"  {i:<5} | {sku_val:<20} | {upc_val:<20}")
            print()

        except Exception as e:
            print(f"  [Error] Failed to process sheet: {e}\n")

if __name__ == '__main__':
    main()
