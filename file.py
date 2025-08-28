def modify_content(content):
    # Example modification: convert text to uppercase
    return content.upper()

def main():
    filename = input("Enter the filename to read: ")

    try:
        with open(filename, 'r') as infile:
            original_content = infile.read()
            print("✅ File read successfully.")
    except FileNotFoundError:
        print(f"❌ Error: File '{filename}' not found.")
        return
    except IOError:
        print(f"❌ Error: File '{filename}' could not be read.")
        return

    modified_content = modify_content(original_content)

    new_filename = "modified_" + filename
    try:
        with open(new_filename, 'w') as outfile:
            outfile.write(modified_content)
            print(f"✅ Modified content written to '{new_filename}'.")
    except IOError:
        print(f"❌ Error: Could not write to file '{new_filename}'.")

if __name__ == "__main__":
    main()