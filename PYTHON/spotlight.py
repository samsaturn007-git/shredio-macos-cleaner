import subprocess

def reindex_spotlight():
    try:
        subprocess.run(['sudo', 'mdutil', '-E', '/'], check=True)
        print("Spotlight reindexing initiated. This process may take some time.")
    except subprocess.CalledProcessError as e:
        print("Error occurred while reindexing Spotlight:", e)

if __name__ == "__main__":
    reindex_spotlight()
