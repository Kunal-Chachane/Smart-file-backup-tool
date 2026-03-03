import os
import subprocess
import time
from datetime import datetime

def test_backup():
    test_file = "test_file.txt"
    backup_name = "manual_backup.txt"
    
    # Remove old backup if it exists
    if os.path.exists(backup_name):
        os.remove(backup_name)
    
    # Simulate user input: 1 (backup), test_file.txt, y (custom name), manual_backup.txt, 2 (exit)
    input_data = f"1\n{test_file}\ny\n{backup_name}\n2\n"
    
    print(f"Running smart_backup.py with simulated input to create {backup_name}...")
    
    process = subprocess.Popen(['python', 'smart_backup.py'], 
                               stdin=subprocess.PIPE, 
                               stdout=subprocess.PIPE, 
                               stderr=subprocess.PIPE, 
                               text=True)
    
    stdout, stderr = process.communicate(input=input_data)
    
    # print(stdout) # Debugging: show output
    
    if os.path.exists(backup_name):
        with open(test_file, 'r') as original, open(backup_name, 'r') as backup:
            if original.read() == backup.read():
                print(f"SUCCESS: Backup file {backup_name} matches original.")
            else:
                print(f"FAILURE: Backup file {backup_name} content mismatch.")
    else:
        print(f"FAILURE: Backup file {backup_name} was not created.")
        print(stderr)

if __name__ == "__main__":
    test_backup()
