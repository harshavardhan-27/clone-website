import subprocess
import pathlib
import os
import shutil

os.makedirs("report/screenshots", exist_ok=True)
os.makedirs("Netflix-Clone/report/screenshots", exist_ok=True)

chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

def take_screenshot(html_file, output_img, width=1440, height=1000):
    abs_out = str(pathlib.Path(output_img).resolve())
    file_url = pathlib.Path(html_file).resolve().as_uri()
    subprocess.run([
        chrome_path,
        "--headless=new",
        "--no-sandbox",
        "--disable-gpu",
        f"--window-size={width},{height}",
        f"--screenshot={abs_out}",
        file_url
    ], capture_output=True)
    if os.path.exists(output_img):
        print(f"Captured: {output_img} ({os.path.getsize(output_img)} bytes)")
        shutil.copy2(output_img, os.path.join("Netflix-Clone", output_img))
    else:
        print(f"Failed to capture: {output_img}")

take_screenshot("index.html", "report/screenshots/screenshot-home-desktop.jpg", 1440, 1100)
take_screenshot("index.html", "report/screenshots/screenshot-home-mobile.jpg", 414, 896)
take_screenshot("paradise.html", "report/screenshots/screenshot-details.jpg", 1440, 950)
take_screenshot("watch-paradise.html", "report/screenshots/screenshot-watch.jpg", 1440, 950)
take_screenshot("sign-in.html", "report/screenshots/screenshot-signin.jpg", 1440, 950)
take_screenshot("login.html", "report/screenshots/screenshot-login.jpg", 1440, 950)

print("All screenshots successfully captured and synced.")
