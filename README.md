# 📂 Python File Organizer

A simple yet powerful Python automation script that automatically organizes files into folders based on their file extensions.

Perfect for cleaning up messy Downloads, Desktop, or any folder with just one command.

---

## ✨ Features

- Automatically detects file types
- Organizes files into categorized folders
- Creates folders if they don't already exist
- Supports multiple file formats
- Ignores unknown file types safely
- Fast and lightweight
- Easy to customize

---

## 📁 Supported Categories

| File Type | Folder |
|-----------|--------|
| .png, .jpg, .jpeg, .jfif | Images |
| .pdf | PDFs |
| .mp4 | Videos |
| .mp3 | Music |
| .txt | Text Files |
| .zip | Archives |
| .exe | Installers |
| .html | HTML |
| .css | CSS |
| .js | JavaScript |
| .py | Python |
| ...and more |

---

## 🛠️ Technologies Used

- Python 3
- pathlib
- shutil
- os
- time

---

## 🚀 How It Works

1. Select the folder you want to organize.
2. The script scans every file.
3. It checks each file's extension.
4. Creates folders if necessary.
5. Moves files into their respective categories.

Example:

Before:

```
Downloads/
│
├── image.png
├── song.mp3
├── notes.pdf
├── project.py
├── movie.mp4
```

After:

```
Downloads/
│
├── Images/
│   └── image.png
│
├── Music/
│   └── song.mp3
│
├── PDFs/
│   └── notes.pdf
│
├── Python/
│   └── project.py
│
└── Videos/
    └── movie.mp4
```

---

## ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/yourusername/python-file-organizer.git
```

Move into the project directory

```bash
cd python-file-organizer
```

Run the script

```bash
python main.py
```

---

## 📌 Future Improvements

- [ ] GUI using Tkinter or CustomTkinter
- [ ] Drag & Drop support
- [ ] Duplicate file detection
- [ ] Undo last organization
- [ ] Custom folder rules
- [ ] File size based organization
- [ ] Automatic scheduled organization
- [ ] Dark mode interface
- [ ] Logging system
- [ ] Recursive folder organization

---

## 🤝 Contributing

Contributions are welcome!

If you'd like to improve the project:

1. Fork the repository
2. Create a new branch
3. Make your changes
4. Commit your changes
5. Open a Pull Request

---

## 📜 License

This project is licensed under the MIT License.

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.

It helps others discover the project and motivates me to build more open-source tools.

---

Made with ❤️ by **Bhavya Kothari**