import subprocess

def get_safari_extensions():
    # AppleScript to get the list of installed Safari extensions from preferences
    script = """
    tell application "System Events"
        tell process "Safari"
            set extensionList to {}
            click menu item "Preferences…" of menu "Safari" of menu bar 1
            delay 1
            click button "Extensions" of toolbar 1 of window 1
            delay 1
            set extTable to table 1 of scroll area 1 of window 1
            set extRows to rows of extTable
            repeat with extRow in extRows
                set extName to value of static text 1 of extRow
                set extensionList to extensionList & extName
            end repeat
            click button "Done" of window 1
            return extensionList
        end tell
    end tell
    """
    # Execute AppleScript
    output = subprocess.run(['osascript', '-e', script], capture_output=True, text=True)
    
    if output.returncode == 0:
        extensions = output.stdout.strip().split(", ")
        return extensions
    else:
        print("Error:", output.stderr)
        return None

# Get and print the list of installed Safari extensions
extensions = get_safari_extensions()
if extensions:
    print("Installed Safari Extensions:")
    for extension in extensions:
        print("-", extension)
