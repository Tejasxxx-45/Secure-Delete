import os
import json
from datetime import datetime

LOG_FILE = "delete_log.json"



def log_deleted_file(filepath, delete_type="Normal"):
    try:
        record = {
            "file_name": os.path.basename(filepath),
            "full_path": os.path.abspath(filepath),
            "delete_type": delete_type,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

        if not os.path.exists(LOG_FILE):
            with open(LOG_FILE, "w") as f:
                json.dump([], f)

        with open(LOG_FILE, "r") as f:
            data = json.load(f)

        data.append(record)

      
        with open(LOG_FILE, "w") as f:
            json.dump(data, f, indent=4)

    except Exception as e:
        print(f"Logging error: {e}")


def view_delete_logs():
    if not os.path.exists(LOG_FILE):
        print("No logs found.")
        return

    print("\n--- Delete Logs ---")

    try:
        with open(LOG_FILE, "r") as f:
            data = json.load(f)

            if not data:
                print("No logs available.")
                return

            for record in data:
                print(f"""
File Name : {record['file_name']}
Path      : {record['full_path']}
Type      : {record['delete_type']}
Time      : {record['timestamp']}
------------------------------
""")

    except Exception as e:
        print(f"Error reading logs: {e}")




def secdel(filename, passes=3):
    try:
        if not os.path.isfile(filename):
            print("File not found!")
            return

        filesize = os.path.getsize(filename)
        chunk_size = 1024 * 1024  

        with open(filename, "r+b") as f:
            for i in range(passes):
                f.seek(0)
                remaining = filesize

                while remaining > 0:
                    write_size = min(chunk_size, remaining)

                    if i % 2 == 0:
                        data = b"\x00" * write_size
                    else:
                        data = b"\xFF" * write_size

                    f.write(data)
                    remaining -= write_size

                f.flush()
                os.fsync(f.fileno())
                print(f"Pass {i+1}/{passes} complete")

        os.remove(filename)
        log_deleted_file(filename, "Secure")
        print(f"Securely deleted '{filename}'")

    except Exception as e:
        print(f"Error: {e}")


def file_manager():
    while True:
        print("\n===== FILE MANAGER =====")
        print("1. List files in current directory")
        print("2. Delete a file (normal)")
        print("3. Change directory")
        print("4. Secure Delete (overwrite with 0s/1s)")
        print("5. View Delete Logs")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            try:
                files = os.listdir(".")
                print("\nFiles in current directory:")
                for f in files:
                    print(" -", f)
            except Exception as e:
                print(f"Error: {e}")

        elif choice == "2":
            filename = input("Enter file name to delete: ").strip()

            if os.path.isfile(filename):
                print(f"Full Path: {os.path.abspath(filename)}")
                confirm = input(f"Are you sure you want to delete '{filename}'? (y/n): ").lower()

                if confirm == "y":
                    os.remove(filename)
                    log_deleted_file(filename, "Normal")
                    print(f"Deleted '{filename}'")
                else:
                    print("Cancelled")
            else:
                print("File not found!")

        elif choice == "3":
            path = input("Enter new directory path: ").strip()
            try:
                os.chdir(path)
                print(f"Changed directory to {os.getcwd()}")
            except Exception as e:
                print(f"Error: {e}")

        elif choice == "4":
            filename = input("Enter file name to securely delete: ").strip()

            if os.path.isfile(filename):
                print(f"Full Path: {os.path.abspath(filename)}")
                confirm = input(f"SECURE DELETE '{filename}'? (y/n): ").lower()

                if confirm == "y":
                    secdel(filename)
                else:
                    print("Cancelled")
            else:
                print("File not found!")

        elif choice == "5":
            view_delete_logs()

        elif choice == "6":
            print("Exiting File Manager...")
            break

        else:
            print("Invalid choice!")


file_manager()