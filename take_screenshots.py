import os
import subprocess
import time
import shutil

chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
current_dir = os.path.dirname(os.path.abspath(__file__))
base_dir = os.path.join(current_dir, "prototype")
screenshots_dir = os.path.join(base_dir, "screenshots")
root_screenshots_dir = os.path.join(current_dir, "screenshots")

os.makedirs(screenshots_dir, exist_ok=True)
os.makedirs(root_screenshots_dir, exist_ok=True)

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
    file_path = os.path.join(base_dir, file_name).replace("\\", "/")
    url = f"file:///{file_path}"
    out_path = os.path.join(screenshots_dir, out_name)
    root_out_path = os.path.join(root_screenshots_dir, out_name)
    
    cmd = [
        chrome_path,
        "--headless",
        "--disable-gpu",
        "--hide-scrollbars",
        "--window-size=1280,960",
        f"--screenshot={out_path}",
        url
    ]
    print(f"Capturing {out_name}...")
    subprocess.run(cmd, capture_output=True)
    time.sleep(0.4)
    if os.path.exists(out_path):
        shutil.copy2(out_path, root_out_path)

print("Screenshots generation complete for both prototype/screenshots and screenshots/.")
