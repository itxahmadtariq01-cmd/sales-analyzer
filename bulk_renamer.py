import os
from datetime import datetime

folder_path = "test_files"
today_date = datetime.now().strftime("%Y-%m-%d")
prefix = f"{today_date}_AhmadBinTariq_"

if not os.path.isdir(folder_path):
    print(f"Folder '{folder_path}' does not exist")
else:
    files = os.listdir(folder_path)
    if len(files) == 0:
        print("Folder is empty so no file exists to rename")
    for file_name in files:
        clean_name = file_name.replace(" ", "_")
        new_name = prefix + clean_name
        old_file_path = os.path.join(folder_path, file_name)
        new_file_path = os.path.join(folder_path, new_name)
        if os.path.exists(new_file_path):
            print(f"File {new_name} already exists. Skipping rename for {file_name}.")
            continue
        try:
            os.rename(old_file_path, new_file_path)
            print(f"Renamed {file_name} to {new_name}")
        except Exception as main_error:
            print(f"Error renaming {file_name}: {main_error}")
