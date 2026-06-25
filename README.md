📂 AI File Organizer

A Python-based file organizer that automatically sorts files into categorized folders based on their file extensions.

This project was built to strengthen my understanding of Python fundamentals, file handling, program architecture, and error handling while creating a practical automation tool.

✨ Features
📁 Automatically organizes files by extension
🗂️ Creates folders automatically if they don't exist
📄 Supports multiple file types:
Images
PDFs
Videos
Music
Text Files
Archives
Installers
HTML
CSS
JavaScript
Python
📦 Unknown file types are moved into an Others folder
⚠️ Handles file movement errors gracefully using try / except
📊 Displays:
Total files moved
Failed transfers
Category-wise statistics
Execution time
🛠️ Technologies Used
Python 3
pathlib
shutil
time
📁 Project Structure
AI-File-Organizer/
│
├── organiser.py
├── README.md
└── test_folder/
⚙️ How It Works
Reads every file inside the selected folder.
Detects the file extension.
Finds the correct category.
Creates the destination folder if necessary.
Moves the file.
Tracks statistics.
Displays a summary.
🧠 Python Concepts Practiced

This project helped me learn:

Functions
Dictionaries
Loops
Conditional Statements
File Handling
Error Handling (try / except)
pathlib
shutil
Program Architecture
Performance Timing
Modular Code Design
📷 Example Output
✅ cat.png → Images
✅ resume.pdf → PDFs
✅ song.mp3 → Music

==========================
File Organizer Complete
==========================

✅ Files Moved : 9
❌ Failed      : 0

Category Statistics
-------------------
Images      : 6
PDFs        : 2
Videos      : 1

Time Taken : 0.043 seconds
🚀 Future Improvements

Planned features for future versions:

Duplicate file detection
Rename / Skip / Overwrite options
Folder selection using a GUI
Desktop application using CustomTkinter
AI-powered document categorization
Drag & Drop support
Configuration file for custom categories
Progress bar
Logging system
Executable (.exe) build
🎯 Why I Built This

I built this project to move beyond basic Python syntax and learn how to design a complete application.

Rather than writing everything in a single script, I refactored the project into multiple functions, handled exceptions gracefully, collected execution statistics, and followed a modular design approach. This project helped me understand how real-world Python programs are structured.

📌 Current Version

Version: v2.0

Completed
✅ Automatic file categorization
✅ Folder creation
✅ File movement
✅ Unknown file handling
✅ Error handling
✅ Statistics tracking
✅ Execution time measurement
✅ Modular function-based architecture
Planned
⏳ Duplicate file handling
⏳ GUI
⏳ AI-powered organization
⏳ Desktop application
👨‍💻 Author

Bhavya Kothari

Learning Python by building real-world automation projects.