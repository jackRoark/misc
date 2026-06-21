import base64
import os

# Hard-coded paths
input_dir = r"D:\torrents\epub\two degrees by alan gratz\parts"
output_dir = r"D:\torrents\epub\two degrees by alan gratz\parts\decoded"

for filename in os.listdir(input_dir):
    if not filename.lower().endswith(".xhtml"):
        continue

    input_path = f"{input_dir}\\{filename}"
    output_path = f"{output_dir}\\{filename}"

    with open(input_path, "r", encoding="utf-8") as f:
        encoded_data = f.read().strip()

    try:
        decoded_html = base64.b64decode(encoded_data).decode("utf-8", errors="replace")
    except Exception as e:
        print(f"Error decoding {filename}: {e}")
        continue

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(decoded_html)

    print(f"Decoded: {filename}")
