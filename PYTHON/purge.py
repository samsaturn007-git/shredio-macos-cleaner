import subprocess
import re

def free_up_purgeable_space():
    try:
        # Execute tmutil command to free up purgeable space
        result = subprocess.run(["tmutil", "thinlocalsnapshots", "/"], capture_output=True, text=True, check=True)
        
        # Extract the amount of purgeable space freed from the command output
        output = result.stdout
        match = re.search(r"purged (\d+(?:\.\d+)?\s\w+)", output)
        if match:
            space_freed = match.group(1)
            print(f"Purgeable space freed: {space_freed}")
        else:
            print("Failed to determine the amount of purgeable space freed.")
    except subprocess.CalledProcessError as e:
        print(f"Error: {e}")
        
if __name__ == "__main__":
    free_up_purgeable_space()
