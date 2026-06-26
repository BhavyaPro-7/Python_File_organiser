# 📂 Smart File Organizer (Python)

A Python automation tool that organizes files into categorized folders based on their file extensions. The application automatically creates folders, moves files, handles duplicate filenames intelligently, and provides a detailed execution summary.

This project was built to strengthen my understanding of Python by solving a real-world problem using clean code, modular design, and error handling instead of simply following tutorials.

---

## ✨ Features

* 📁 Automatically organizes files by extension
* 📂 Creates destination folders automatically
* 🗂️ Supports multiple file categories:

  * Images
  * PDFs
  * Videos
  * Music
  * Text Files
  * Archives
  * Installers
  * HTML
  * CSS
  * JavaScript
  * Python
* 📄 Unknown file types are moved to an **Others** folder
* ⚠️ Intelligent duplicate file handling

  * Skip
  * Rename
  * Overwrite
* 🚫 Graceful error handling using `try` / `except`
* 📊 Displays execution statistics

  * Files moved
  * Failed operations
  * Category-wise distribution
  * Total execution time

---

## 🛠 Technologies Used

* Python 3
* pathlib
* shutil
* time

---

## 📂 Project Structure

```text
Smart-File-Organizer/
│
├── organizer.py
├── README.md
└── test_folder/
```

---

## 🚀 How It Works

1. Reads every file inside the selected folder.
2. Detects the file extension.
3. Maps the extension to a category.
4. Creates the destination folder if necessary.
5. Detects duplicate filenames.
6. Lets the user choose how to resolve duplicates:

   * Skip
   * Rename
   * Overwrite
7. Moves the file.
8. Displays a complete execution summary.

---

## 🧠 Concepts Practiced

This project helped me learn and apply:

* Functions
* Dictionaries
* Loops
* Conditional Statements
* File Handling
* Path Manipulation (`pathlib`)
* Exception Handling (`try` / `except`)
* Performance Timing
* Modular Programming
* Software Architecture
* Algorithm Design
* Duplicate File Resolution
* Program Refactoring

---

## 📸 Example Output

```text
✅ cat.png → Images
✅ resume.pdf → PDFs
⚠️ Duplicate found: notes.pdf

Choose an action:
[S] Skip
[R] Rename
[O] Overwrite
> r

✅ Renamed to notes (1).pdf

=========================
File Organization Complete
=========================

✅ Files Moved : 15
❌ Failed      : 0

Category Statistics
-------------------
Images       : 7
PDFs         : 4
Videos       : 2
Python       : 1
Others       : 1

Time Taken : 0.031 seconds
```

---

## 💡 Challenges Solved

While building this project, I implemented solutions for several real-world problems:

* Automatically creating folders only when needed
* Handling unknown file extensions
* Detecting duplicate filenames
* Renaming duplicate files without overwriting existing data
* Allowing users to choose between Skip, Rename, or Overwrite
* Preventing the application from crashing using exception handling
* Tracking execution statistics and performance

---

## 📈 Future Improvements

Planned features for future versions include:

* Graphical User Interface (CustomTkinter)
* Drag-and-drop folder support
* Folder picker dialog
* AI-powered document categorization
* Configuration file for custom categories
* Progress bar
* Logging system
* Automatic scheduling
* Build as a standalone desktop application (.exe)

---

## 📚 What I Learned

This project helped me move beyond basic Python syntax by applying programming concepts to a practical automation tool.

Key takeaways include:

* Breaking large problems into smaller functions
* Writing modular and maintainable code
* Working with the file system using `pathlib`
* Handling runtime errors gracefully
* Designing algorithms for duplicate file resolution
* Building software iteratively through multiple versions and refactoring

---

## 🏷 Version

**Current Version:** `v2.0`

### ✅ Completed

* Automatic file categorization
* Folder creation
* File movement
* Duplicate file handling
* Skip / Rename / Overwrite options
* Error handling
* Execution statistics
* Performance measurement
* Modular architecture

---

## 👨‍💻 Author

**Bhavya Kothari**

Building real-world Python projects while learning software engineering and automation.

Feel free to explore the code, suggest improvements, or use this project as inspiration for your own automation tools.
