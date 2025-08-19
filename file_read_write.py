with open("input.txt", "r") as file:
    content = file.read()

modified_content = content.upper()

word_count = len(content.split())

with open("output.txt", "w") as file:
    file.write("Modified Content:\n")
    file.write(modified_content + "\n")
    file.write(f"\nWord Count: {word_count}")

print("File output.txt has been created with modified content and word count.")
