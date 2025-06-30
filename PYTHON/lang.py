import subprocess

def find_language_files():
    try:
        # Run mdfind command to search for language files within Applications folder
        process = subprocess.Popen(['mdfind', 'kMDItemContentTypeTree == "public.directory" && kMDItemDisplayName == "Contents" && kMDItemDisplayName == "Resources"'], stdout=subprocess.PIPE)
        output, error = process.communicate()

        if error:
            raise Exception(error.decode())

        # Process the output to extract language files
        language_files = set()
        for line in output.decode().split('\n'):
            if line.endswith(".lproj"):
                language_files.add(line.split('.lproj')[0])

        return language_files

    except Exception as e:
        print("Error occurred:", e)

if __name__ == "__main__":
    language_files = find_language_files()
    if language_files:
        print("Language files found:")
        for lang_file in language_files:
            print(lang_file)
    else:
        print("No language files found.")
