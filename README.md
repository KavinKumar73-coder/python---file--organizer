# 📂 Python File Organizer

A simple Python project that automatically organizes files into folders based on their file extensions.

## 🚀 Features

- Automatically creates folders if they don't exist.
- Organizes image files into `Images/`
- Organizes PDF files into `PDFs/`
- Organizes audio files into `Audio/`
- Organizes video files into `Videos/`
- Easy to modify and extend for more file types.

## 🛠️ Technologies Used

- Python 3
- os module
- shutil module

## 📁 Supported File Types

| File Type | Destination Folder |
|-----------|--------------------|
| .jpg, .jpeg, .png | Images |
| .pdf | PDFs |
| .mp3 | Audio |
| .mp4 | Videos |


(NOTE : 👉 Any extension As User defined ,As changes Made in code )

## 📸 Example

Before:

```
Downloads/
├── photo.jpg
├── music.mp3
├── notes.pdf
├── movie.mp4
```

After:

```
Downloads/
├── Images/
│   └── photo.jpg
├── Audio/
│   └── music.mp3
├── PDFs/
│   └── notes.pdf
├── Videos/
│   └── movie.mp4
```

## ▶️ How to Run

1. Clone this repository.
2. Open the project in VS Code.
3. Update the folder path in `organizer.py`.
4. Run:

```bash
python organizer.py
```

## 📌 Future Improvements

- Support more file types
- Organize Word, Excel and PowerPoint files
- Create a graphical user interface (GUI)
- Automatically monitor folders in real time

## 👨‍💻 Author

**Kavin Kumar**

---

⭐ If you found this project useful, consider giving it a star!
