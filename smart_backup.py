import os
import shutil
import time
from datetime import datetime

def get_file_size(file_path):
    """Returns file size in a human-readable format."""
    size_bytes = os.path.getsize(file_path)
    if size_bytes < 1024:
        return f"{size_bytes} bytes"
    elif size_bytes < 1024 * 1024:
        return f"{size_bytes / 1024:.2f} KB"
    else:
        return f"{size_bytes / (1024 * 1024):.2f} MB"

def perform_backup(source_path, dest_path, chunk_size=1024 * 1024):
    """Copies file contents in chunks to handle large files and ensure exact copy."""
    try:
        source_size = get_file_size(source_path)
        print(f"Original file size: {source_size}")
        
        with open(source_path, 'rb') as src, open(dest_path, 'wb') as dst:
            while True:
                chunk = src.read(chunk_size)
                if not chunk:
                    break
                dst.write(chunk)
        
        dest_size = get_file_size(dest_path)
        print(f"Backup file size: {dest_size}")
        return True
    except Exception as e:
        print(f"Error during backup: {e}")
        return False

def generate_backup_name(file_path):
    """Generates a default backup name with a timestamp."""
    name, ext = os.path.splitext(file_path)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    return f"{name}_backup_{timestamp}{ext}"

def main():
    print("--- Smart File Backup Tool ---")
    
    while True:
        print("\nMenu:")
        print("1. Create a backup")
        print("2. Exit")
        choice = input("Select an option (1/2): ")
        
        if choice == '2':
            print("Exiting tool. Goodbye!")
            break
        elif choice != '1':
            print("Invalid choice. Please try again.")
            continue

        file_path = input("\nEnter the full path or name of the file to backup: ").strip()
        
        try:
            if not os.path.exists(file_path):
                raise FileNotFoundError(f"The file '{file_path}' does not exist.")
            
            if not os.path.isfile(file_path):
                print("Error: The path provided is a directory, not a file.")
                continue

            print(f"Selected file: {file_path}")
            
            # Optional enhancement: Custom backup name
            custom_choice = input("Do you want to specify a custom backup name? (y/n): ").lower()
            if custom_choice == 'y':
                backup_name = input("Enter custom backup name (with extension): ").strip()
            else:
                backup_name = generate_backup_name(file_path)
            
            print(f"Creating backup: {backup_name}...")
            
            if perform_backup(file_path, backup_name):
                print(f"SUCCESS: Backup created successfully at '{backup_name}'.")
            else:
                print("FAILURE: Could not create backup.")
                
        except FileNotFoundError as e:
            print(f"Error: {e}")
        except PermissionError:
            print("Error: Permission denied. You don't have access to this file.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
