import os
import subprocess

def open_chrome():
    chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    profile = "Default"  # or "Profile 1", "Profile 2", etc.
    subprocess.Popen([chrome_path, f'--profile-directory={profile}'])


def open_vscode():
    print("Opening VS code")
    os.startfile("C:\\Users\\Rohit Maiya M\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe")


    
