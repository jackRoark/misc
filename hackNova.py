# hackNova.py tags two degrees epub decode b64decode decode base64 
# https://copilot.microsoft.com/conversations/join/nFttJUV2ekirZUiNTxFe9

import base64
import os

dir_input  = r"D:\torrents\epub\two degrees by alan gratz\parts"
dir_output = r"D:\torrents\epub\two degrees by alan gratz\decoded"
 

# Chapters 1 through 150 (inclusive)
for chapter in range(1, 151):
    path_input  = os.path.join(dir_input,  f"chapter{chapter}.xhtml")
    path_output = os.path.join(dir_output, f"chapter{chapter}.xhtml")

    # Skip missing files
    if not os.path.isfile(path_input):
        print(f"Skipping missing file: {path_input}")
        continue

    # Read Base64
    with open(path_input, "r", encoding="utf-8") as f:
        encoded_data = f.read().strip()

    # Decode Base64 → HTML
    try:
        decoded_html = base64.b64decode(encoded_data).decode("utf-8", errors="replace")
    except Exception as e:
        print(f"Error decoding {path_input}: {e}")
        continue

    # Write decoded file
    with open(path_output, "w", encoding="utf-8") as f:
        f.write(decoded_html)

    print(f"Decoded: {path_input} → {path_output}")
