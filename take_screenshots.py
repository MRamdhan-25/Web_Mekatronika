import os
import subprocess
import time

chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
current_dir = os.path.dirname(os.path.abspath(__file__))
base_dir = os.path.join(current_dir, "prototype")
screenshots_dir = os.path.join(base_dir, "screenshots")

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
    time.sleep(0.5)

print("Screenshots generation complete.")
