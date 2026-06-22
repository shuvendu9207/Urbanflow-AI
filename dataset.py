import os
import sys

# Append the scripts folder path so we can import the downloader modules
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "scripts")))

from download_datasets import main

if __name__ == "__main__":
    main()
