import hashlib
from difflib import SequenceMatcher


def hash_file(fileName1, fileName2):
    """
    Compare two files using SHA-1 hash
    """

    h1 = hashlib.sha1()
    h2 = hashlib.sha1()

    # Read first file
    with open(fileName1, "rb") as file1:
        chunk = 0
        while chunk != b'':
            chunk = file1.read(1024)
            h1.update(chunk)

    # Read second file
    with open(fileName2, "rb") as file2:
        chunk = 0
        while chunk != b'':
            chunk = file2.read(1024)
            h2.update(chunk)

    return h1.hexdigest(), h2.hexdigest()


# File names
file1 = "pdf1.pdf"
file2 = "pdf2.pdf"

hash1, hash2 = hash_file(file1, file2)

if hash1 == hash2:
    print("These files are identical")
else:
    print("These files are not identical")