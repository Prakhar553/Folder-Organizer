# Folder Organizer CLI Tool

## Problem Statement
My Downloads folder often becomes cluttered with files of different types,
making it difficult to locate important documents quickly.(Taken an example of test folder)

## Solution
This command-line utility organizes files into folders based on their
file extensions such as Images, Documents, Archives, Code, and Others.

## How to Run
1. Install Python 3.x
2. Navigate to the project directory
3. Run the command:
   python organizer.py <folder_path>

Example:
python organizer.py C:\Users\YourName\Downloads

## Design Decisions
- Python was chosen for its simplicity and built-in file handling support
- Standard libraries (`os`, `shutil`, `sys`) were used
- Extension-based categorization keeps the logic simple and readable
- Error handling ensures the program does not crash unexpectedly
