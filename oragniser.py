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
    return FILE_TYPES.get(file.suffix.lower(), "Others")

def get_destination(base_folder,category):
    return base_folder / category

def create_folder_if_needed(destination):
    if not destination.exists():
        destination.mkdir()

def resolve_duplicate(destination,item):
    destination_file= destination / item.name
    if destination_file.exists():
        print(f"\n⚠️ Duplicate found: {item.name}")
        while True:
            ask = input(
            "\nChoose an action:\n"
            "[S] Skip\n"
            "[R] Rename\n"
            "[O] Overwrite\n"
            "> "
            ).lower()
            if ask in ("s","r","o"):
                break
            else:
                print("Invalid choice. Try again!")
        if ask == "s":
            print(f"⏭️ Skipped {item.name}")
            return None
        if ask == "r":
            number =1
            while True:
                new_name=f"{item.stem} ({number}){item.suffix}"
                if (destination/new_name).exists():
                    number+=1
                    continue
                else:
                    destination_file= destination/ new_name
                    return destination_file
        print(f"✅ Renamed to {new_name}")    
        if ask == "o":
            print(f"♻️ Overwriting {item.name}...")
            destination_file.unlink()
            return destination_file
        
    else:
        return destination_file

def move_file(file,destination_path):
     try:
        shutil.move(file,destination_path)
        return True
     except Exception as e:
        print(f"❌Failed to move {file.name}")
        print(f"Reason: {e}")
        print("Moving to the next one...")
        return False

def print_status(file,category):
    print(f"✅ {file.name} → {category}")


def main():
    folder = Path("test_folder") 
    files_moved=0
    failed=0
    skipped = 0
    stats={}
    start_time=time.perf_counter()
    for item in folder.iterdir():
        if  not item.is_file():
            continue
        category = get_category(item)
        destination_folder = get_destination(folder,category)
        create_folder_if_needed(destination_folder)
        new_destination=resolve_duplicate(destination_folder,item)
        if new_destination is None:
            skipped +=1
            print(f"⏭️ Skipped {item.name}")
            continue
        success = move_file(item,new_destination)
        if success:
            files_moved+=1
            current_count=stats.get(category,0) 
            stats[category] = current_count + 1
            print_status(item,category)
        else:
            failed+=1
    end_time = time.perf_counter()
    execution_time = end_time - start_time
    print("==========================")
    print("File Organisation Complete")
    print("==========================")
    print()
    print(f"✅ Files moved: {files_moved}")
    print(f"   Files Skipped : {skipped}")
    print(f"❌ Failed: {failed}")
    print()
    for category,count in stats.items():
        print(f"{category:<12} : {count}")
    print(f"Time taken: {execution_time:.3f} seconds")
        

if __name__ == "__main__":
    main()