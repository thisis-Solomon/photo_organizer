import os

def batch_rename_files(folder, base_name, file_extension):
    files = [file for file in os.listdir(folder) if file.lower().endswith(file_extension.lower())]
    files.sort()

    if not files:
        print("No files found in dir")
        return
    
    for i, file in enumerate(files, start=1):
        new_name = f"{base_name}_{i}{file_extension}"
        print(f"Renaming '{file}' to '{new_name}'")
        confirm = input("Press (y) to confirm or (n) to reject: ").strip().lower()
        
        if confirm != 'y':
            print("Cancel")
            return
    
    for i, file in enumerate(files, start=1):
        src = os.path.join(folder, file)
        new_name = f"{base_name}_{i}{file_extension}"
        dst = os.path.join(folder, new_name)
        os.rename(src, dst)
    print(f"Renamed {len(files)} files successfull")          

if __name__ == "__main__":
    folder =  input("Enter folder path or leave it blank for current directory: ").strip()

    if not os.path.isdir(folder):
        print("Invalid folder path. Please try again.")
    else:
        base_name = input("Enter the base name for files (e.g., 'image'): ").strip()
        file_extension = input("Enter the file extension to filter (e.g., '.jpg'): ").strip()
        
        batch_rename_files(folder, base_name, file_extension)
        print("Batch renaming completed.")