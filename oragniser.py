from pathlib import Path
import shutil   
import time

FILE_TYPES = {
    ".png": "Images",
    ".jpg": "Images",
    ".jpeg": "Images",
    ".pdf": "PDFs",
    ".mp4": "Videos",
    ".mp3": "Music",
    ".txt": "Text Files",
    ".zip": "Archives",
    ".exe": "Installers",
    ".jfif": "Images",
    ".html": "HTML",
    ".css" : "CSS",
    ".py" : "Python",
    ".js" : "Javascript"
}


#Functions for File Sorting -- 
def get_category(file):
    return FILE_TYPES.get(file.suffix, "Others")

def get_destination(base_folder,category):
    return base_folder / category

def create_folder_if_needed(destination):
    if not destination.exists():
        destination.mkdir()

def move_file(file,destination):
     try:
        shutil.move(file,destination)
        return True
     except Exception as e:
        print(f"❌Failed to move {file}")
        print(f"Reason: {e}")
        print("Moving to the next one...")
        return False

def print_status(file,category):
    print(f"✅ {file.name} → {category}")


def main():
    folder = Path("test_folder") 
    files_moved=0
    failed=0
    stats={}
    start_time=time.perf_counter()
    for item in folder.iterdir():
        if  not item.is_file():
            continue
        category = get_category(item)
        destination = get_destination(folder,category)
        create_folder_if_needed(destination)
        success = move_file(item,destination)
        if success:
            files_moved+=1
            print_status(item,category)
        else:
            failed+=1
        current_count=stats.get(category,0) 
        stats[category] = current_count + 1
    end_time = time.perf_counter()
    execution_time = end_time - start_time
    print("==========================")
    print("File Organiser Compelte")
    print("==========================")
    print()
    print(f"✅ Files moved: {files_moved}")
    print(f"❌ Failed: {failed}")
    print()
    for category,count in stats.items():
        print(f"{category} : {count}")
    print(f"Time taken: {execution_time:.3f} seconds")
        

if __name__ == "__main__":
    main()