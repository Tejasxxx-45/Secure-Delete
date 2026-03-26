# 🗑️ Secure File Deletion Tool with Logging

![Python](https://img.shields.io/badge/Python-3.11-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

---

## Table of Contents
1. [Overview](#overview)
2. [Features](#features)
3. [Installation](#installation)
4. [Usage](#usage)
5. [File Structure](#file-structure)
6. [Security Notes](#security-notes)
7. [Screenshots](#screenshots)
8. [Future Improvements](#future-improvements)
9. [License](#license)

---

## Overview
This is a **Python-based file manager** with enhanced features for secure file deletion and logging. It allows you to:

- List files in the current directory  
- Delete files normally or securely (overwrite with 0s and 1s)  
- Keep a **JSON log** of deleted files with timestamp, file path, and delete type  
- Navigate directories  
- View deletion logs  

> Designed as a cybersecurity-style project for safe file handling and logging.

---

## Features

### ✅ File Operations
- **List files** in the current directory  
- **Delete a file** (normal deletion)  
- **Secure delete** a file by overwriting multiple times (0s and 1s) before deletion  
- **Change directories**  
- **View JSON logs** of deleted files  

### ✅ Logging
- All deletions are recorded in `delete_log.json`  
- Log includes:
  - File name  
  - Full file path  
  - Delete type (`Normal` or `Secure`)  
  - Timestamp of deletion  

### ✅ Secure Deletion
- Supports multiple overwrite passes  
- Uses chunk-based writing for large files to avoid memory issues  

> **Note:** Secure deletion may not be fully effective on SSDs due to wear leveling.

---

## Installation

1. Make sure you have **Python 3.x** installed  
2. Clone this repository:

```bash
git clone <your-repo-url>
cd <repo-folder>
```
Usage
The program displays the following menu:
1. List files in current directory
2. Delete a file (normal)
3. Change directory
4. Secure Delete (overwrite with 0s/1s)
5. View Delete Logs
6. Exit
Enter the choice number to perform an action
For deletions, the program shows the full file path and asks for confirmation
Deleted files are logged automatically in delete_log.json


Security Notes
Logging now uses JSON, avoiding unsafe pickle usage
Secure deletion:
Uses multiple overwrite passes
Writes in chunks for large files
Limitations:
SSDs may retain data due to wear leveling
Program does not restrict file deletion outside current directory; be careful
