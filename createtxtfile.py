# Function to create and write to a text file
def create_text_file(file_name, content):
    with open(file_name, 'w', encoding='utf-8') as file:
        file.write(content)
file_name = "assignment1.txt"
content = "Hello, my name is Mayank Tanishk. This is my Assignment 1 of Python. This is the text file in which I am writing this."

create_text_file(file_name, content)

print(f"File '{file_name}' has been created successfully.")
