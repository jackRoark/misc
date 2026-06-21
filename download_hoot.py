import os
import requests

outdir = r"C:\temp\hoot"
os.makedirs(outdir, exist_ok=True)

base_url = "https://files.readanybook.com/840775/epub/hoot.epub/OPS/Hiaa_9780375890277_epub_c{:02d}_r1.htm"

for i in range(11, 50):  # 1 to 10 inclusive
    url = base_url.format(i)
    outpath = os.path.join(outdir, f"Hiaa_9780375890277_epub_c{i:02d}_r1.htm")
    print("Downloading", url)
    resp = requests.get(url)
    with open(outpath, "wb") as f:
        f.write(resp.content)
