import re
import os

def extract_class_definitions(input_file, output_dir):
    # Create output directory if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)

    # Read the input file in chunks to handle large files
    with open(input_file, 'r', encoding='utf-8') as f:
        content = f.read()

    print(f"Read {len(content)} characters from {input_file}")

    # Test if we can find any class definitions
    test_pattern = re.compile(r'class\s+\w+')
    matches = test_pattern.findall(content)
    print(f"Found {len(matches)} potential class definitions")

    # Regular expression to find class definitions with better boundaries
    class_pattern = re.compile(r'class\s+(\w+)\s*\([^)]*\):\s*(?:r"""[^"]*"""\s*)?(?:(?![\n\r]+\s*class\s+\w).)*?(?=\n\nclass|\Z)', re.DOTALL)

    # Find all class definitions
    classes = class_pattern.finditer(content)
    class_count = 0

    for match in classes:
        class_def = match.group(0)

        # Extract class name from the definition
        class_name_match = re.search(r'class\s+(\w+)', class_def)
        if not class_name_match:
            continue

        class_name = class_name_match.group(1)

        # Create a valid filename
        filename = f"{class_name}.py"
        filepath = os.path.join(output_dir, filename)

        # Write the class definition to a file
        with open(filepath, 'w', encoding='utf-8') as out_file:
            out_file.write(class_def)

        print(f"Extracted {class_name} to {filename}")
        class_count += 1

    print(f"Total classes extracted: {class_count}")

if __name__ == "__main__":
    input_file = "unreal.py"
    output_dir = "unreal_classes"
    extract_class_definitions(input_file, output_dir)
