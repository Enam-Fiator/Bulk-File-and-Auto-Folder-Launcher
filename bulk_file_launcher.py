import os
import platform
import threading
import subprocess

def open_path(path):
    system = platform.system()
    try:
        if system == "Windows":
            os.startfile(path)
        elif system == "Darwin":  # macOS
            subprocess.Popen(["open", path])
        elif system == "Linux":   #Linux
            subprocess.Popen(["xdg-open", path])
    except Exception as e:
        print(f"Could not open {path}: {e}")        
def open_all_in_folder(folder_path):
    if os.path.exists(folder_path):
        for root, dirs, files in os.walk(folder_path):   
            for d in dirs:
                open_path(os.path.join(root, d))
            for f in files:
                open_path(os.path.join(root, f))

def main():
    home = os.path.expanduser("~") 
    
    folders = [
        os.path.join(home, "Downloads"),
        os.path.join(home, "Documents"),
        os.path.join(home, "Desktop")
    ]
    
    print(" WARNING: This will attempt to open EVERY file and folder")
    print("   inside Desktop, Documents, and Downloads (including subfolders).")
    confirm = input("Are you sure you want to continue? (yes/no): ").strip().lower()

    if confirm == "yes":
        threads = []
        for folder in folders:
           print(f"Opening Everything in {folder}...")
           t= threading.Thread(target = open_all_in_folder ,args=(folder,))
           threads.append(t)
           t.start()
        for t in threads:
            t.join()
        print("Done.")
    else:
        print(" Operation cancelled.")
if __name__ == "__main__":
    main()