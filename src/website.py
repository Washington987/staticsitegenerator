import os
import shutil


def copy_directory_contents(source: str, dest: str):
    if not os.path.exists(source):
        raise Exception("source path does not exist")
    if not os.path.isdir(source):
        raise Exception("source path is not a directory")
    
    if os.path.exists(dest):
        if not os.path.isdir(dest):
            raise Exception("destination path is not a directory")
        print(f"Deleting destination directory: {dest}")
        shutil.rmtree(dest)
    print(f"Making destination directory: {dest}")
    os.mkdir(dest)

    source_entries = os.listdir(source)
    for entry in source_entries:
        entry_source_path = os.path.join(source, entry)
        entry_dest_path  = os.path.join(dest, entry)
        if os.path.isfile(entry_source_path):
            print(f"Copying file {entry_source_path} to {entry_dest_path}")
            shutil.copy(entry_source_path, entry_dest_path)
        elif os.path.isdir(entry_source_path):
            copy_directory_contents(entry_source_path, entry_dest_path)
        else:
            raise Exception(f"{entry_source_path} is neither a file nor a directory")
