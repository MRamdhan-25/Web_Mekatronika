import os
import subprocess
import time
import shutil

chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = current_dir
proto_dir = os.path.join(current_dir, "prototype")

screenshots_root = os.path.join(current_dir, "screenshots")
screenshots_proto = os.path.join(proto_dir, "screenshots")

os.makedirs(screenshots_root, exist_ok=True)
os.makedirs(screenshots_proto, exist_ok=True)

pages = [
    ("01-beranda.png", "index.html"),
    ("02-profil.png", "profile.html"),
    ("03-kurikulum.png", "curriculum.html"),
    ("04-mata-kuliah.png", "courses.html"),
    ("05-kegiatan.png", "activities.html"),
    ("06-prestasi.png", "achievements.html"),
    ("07-kerja-sama.png", "partners.html"),
    ("08-unduhan.png", "download.html"),
    ("09-kontak.png", "contact.html"),
    ("10-admin-cms.png", "admin.html")
]

for out_name, file_name in pages:
    file_path = os.path.join(root_dir, file_name).replace("\\", "/")
    url = f"file:///{file_path}"
    out_root = os.path.join(screenshots_root, out_name)
    out_proto = os.path.join(screenshots_proto, out_name)
    
    cmd = [
        chrome_path,
        "--headless=new",
        "--disable-gpu",
        "--hide-scrollbars",
        "--window-size=1280,960",
        f"--screenshot={out_root}",
        url
    ]
    print(f"Capturing {out_name} from {file_name}...")
    res = subprocess.run(cmd, capture_output=True)
    if res.returncode == 0 and os.path.exists(out_root):
        shutil.copy2(out_root, out_proto)
        print(f"  -> SUCCESS: {out_name} captured ({os.path.getsize(out_root)} bytes)")
    else:
        print(f"  -> FAILED: returncode {res.returncode}")
    time.sleep(0.3)

print("Screenshots refresh completely done.")
