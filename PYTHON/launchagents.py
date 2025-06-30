import os

def delete_files_in_folder(folder_path):
    try:
        # Iterate over all files in the folder
        for file_name in os.listdir(folder_path):
            file_path = os.path.join(folder_path, file_name)
            
            # Check if the path is a file (not a directory)
            if os.path.isfile(file_path):
                os.remove(file_path)  # Delete the file
                
        print("All files in the folder have been deleted.")
    except Exception as e:
        print("An error occurred while deleting files:", e)

if __name__ == "__main__":
    folder_path = r"/Users/samuelsaturn/Library/LaunchAgents"  # Replace this with the path to your folder
    delete_files_in_folder(folder_path)
