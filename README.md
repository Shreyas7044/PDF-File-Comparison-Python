# Check if Two PDF Documents are Identical using Python

Python is an interpreted, general-purpose programming language that supports both Object-Oriented and Procedural programming paradigms.  
This project demonstrates how to compare two PDF files efficiently using hashing techniques.

---

## 🔧 Modules Used

### hashlib
Used to generate cryptographic hash values of files.

### difflib
Provides tools for comparing sequences (imported for extensibility).

---

## 🧠 Functions Used

- `hashlib.sha1()`  
  Generates a SHA-1 hash object.

- `object.hexdigest()`  
  Returns the hash value as a hexadecimal string (160-bit).

- `file.read(size)`  
  Reads file data in chunks to handle large files efficiently.

---

## ⚙️ Approach

1. Import required modules.
2. Define a function with two file arguments.
3. Create two SHA-1 hash objects.
4. Open both PDF files in binary mode.
5. Read each file in small chunks (1024 bytes).
6. Update hash objects incrementally.
7. Generate hexadecimal hash values.
8. Compare both hashes.
9. Display whether files are identical or not.

---

## 🚀 Use Cases
- File integrity verification
- Duplicate file detection
- Secure file comparison
- Learning file handling in Python
