def process_file():
    try:
        # Ask the user for the input filename
        input_file = input("Enter the name of the file to read: ")

        # Open and read the file
        with open(input_file, 'r') as f:
            content = f.read()

        # Modify the content (e.g., convert to uppercase)
        modified_content = content.upper()

        # Write the modified content to a new file
        with open('output.txt', 'w') as f:
            f.write(modified_content)

        print("✅ Success! Modified content written to 'output.txt'.")

    except FileNotFoundError:
        print("❌ Error: File not found.")
    except IOError:
        print("❌ Error: Could not read or write to file.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")

# Run the function
process_file()
