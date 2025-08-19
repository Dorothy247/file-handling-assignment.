# File Handling and Exception Handling Assignment

## Overview
This project demonstrates basic file handling and error handling in Python. It includes scripts that read and write files, modify content, and gracefully handle exceptions.  

The project features a small story about **Fefe**, a friendly virtual assistant, to illustrate the functionality.

---

## Files in this Repository

1. **input.txt**  
   Contains the story of Fefe, the virtual assistant.

2. **file_read_write.py**  
   - Reads the content of `input.txt`.  
   - Converts the text to uppercase.  
   - Counts the number of words.  
   - Writes the modified content and word count to `output.txt`.  

3. **error_handling.py**  
   - Asks the user to enter a filename.  
   - Attempts to read and display the file content.  
   - Handles common errors such as:
     - File not found
     - File cannot be read
     - Other unexpected errors

4. **output.txt**  
   Automatically created by `file_read_write.py` containing the modified text and word count.

---

## How to Run

1. Make sure Python is installed on your system.  
2. Open a terminal or command prompt in the project folder.  

### To run the read/write script:
```bash
python file_read_write.py
