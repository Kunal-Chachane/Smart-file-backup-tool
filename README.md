# Smart File Backup Tool

A Python-based utility to create secure and exact backups of your files.

## Features
- **Menu-driven Interface:** Easy-to-use command-line menu.
- **Exact Copies:** Uses binary mode and chunk-based reading to ensure perfect replicas, even for large files.
- **Automatic Timestamps:** Generates backup names with current date and time (e.g., `myfile_backup_20260303_120000.txt`).
- **Custom Naming:** Option to specify your own backup file name.
- **File Size Verification:** Displays original and backup file sizes to confirm successful copy.
- **Robust Error Handling:** Handles missing files, permission issues, and other unexpected errors.

## Usage
1. Run the script:
   ```bash
   python smart_backup.py
   ```
2. Choose "1" from the menu to create a backup.
3. Provide the path to the file you want to backup.
4. Choose whether to use the default timestamped name or enter a custom one.

## Testing
Run the verification script to ensure everything is working correctly:
```bash
python verify_backup.py
```
