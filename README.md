# 🖋️🧪 File Read & Write with Error Handling

This Python program reads the contents of a user-specified file, modifies the content (by converting it to uppercase), and writes the result to a new file. It also includes robust error handling to manage common issues like missing or unreadable files.

## 🚀 Features

- Prompts the user for a filename to read
- Reads and modifies the file content
- Writes the modified content to a new file
- Handles errors gracefully:
  - File not found
  - File cannot be read or written

## 🛠️ How It Works

1. The user is prompted to enter the name of the file they want to read.
2. The program attempts to open and read the file.
3. If successful, it modifies the content (e.g., converts it to uppercase).
4. The modified content is saved to a new file prefixed with `modified_`.
5. If any error occurs during reading or writing, a helpful message is displayed.

## 📦 Example

Suppose you have a file named `notes.txt` with the following content:
