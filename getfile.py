import os

# --- Configuration ---
# Directory containing your source files
INPUT_DIR = "./"

# Directory where output files will be saved
OUTPUT_DIR = "html_files"

# Maximum number of lines allowed in any single output file
MAX_LINES = 3000

# --- Main Script ---

# 1. Create the output directory if it doesn't exist
os.makedirs(OUTPUT_DIR, exist_ok=True)

# --- State variables for file management ---
file_index = 0          # To create html_files1.txt, html_files2.txt, etc.
current_line_count = 0  # To track lines in the current output file
out_file = None         # Will hold the current open file object
total_files_processed = 0

print("Starting to process files...")

# --- Main loop to walk through directories ---
for root, dirs, files in os.walk(INPUT_DIR):
    # Exclude node_modules and the output directory itself from scanning
    if "node_modules" in dirs:
        dirs.remove("node_modules")
    if OUTPUT_DIR in dirs:
        dirs.remove(OUTPUT_DIR)
        
    for filename in files:
        if filename.endswith((
            "current_architecture.txt",
            "pages and modules.txt",
            "stack.txt",
            'schema.prisma',
            ".ts",
            '.json',
            '.yaml'
        )):
            filepath = os.path.join(root, filename)
            rel_path = os.path.relpath(filepath, INPUT_DIR)

            try:
                with open(filepath, "r", encoding="utf-8") as f:
                    content = f.read()
            except Exception as e:
                print(f"Could not read file {filepath}: {e}")
                continue

            # --- 3. Split content if it's too large itself ---
            content_lines = content.splitlines()
            num_content_lines = len(content_lines)

            # We set a chunk size slightly smaller than MAX_LINES to be safe.
            # A single large file will be split into chunks of this many lines.
            CHUNK_SIZE = MAX_LINES - 50 
            
            content_chunks = []
            if num_content_lines > CHUNK_SIZE:
                print(f"File {rel_path} has {num_content_lines} lines, splitting into parts...")
                part_num = 1
                for i in range(0, num_content_lines, CHUNK_SIZE):
                    chunk_lines = content_lines[i:i + CHUNK_SIZE]
                    chunk_content = "\n".join(chunk_lines)
                    chunk_rel_path = f"{rel_path} (part {part_num})"
                    content_chunks.append((chunk_rel_path, chunk_content))
                    part_num += 1
            else:
                # If the file is small, treat it as a single chunk
                content_chunks.append((rel_path, content))

            # --- Process each chunk (there will be only one for small files) ---
            for chunk_path, chunk_content in content_chunks:
                # Escape single quotes so the output remains a valid string literal
                chunk_content = chunk_content.replace("'", "\\'")

                # Calculate how many lines this new entry will add to the output file
                # (content lines + the 'path = ...' line + 2 newlines)
                lines_to_add = chunk_content.count('\n') + 1 + 2

                # --- 2. Check if a new output file is needed ---
                # This is triggered if it's the very first write, or if adding content exceeds the limit
                if out_file is None or (current_line_count + lines_to_add) > MAX_LINES:
                    if out_file:
                        out_file.close() # Close the previous file
                        print(f"File '{out_file.name}' is full. Wrote {current_line_count} lines.")

                    # Determine the new output filename
                    output_filename = f"html_files{'' if file_index == 0 else file_index}.txt"
                    output_filepath = os.path.join(OUTPUT_DIR, output_filename)
                    
                    print(f"Opening new output file: {output_filepath}")
                    
                    # Open the new file and reset the state
                    out_file = open(output_filepath, "w", encoding="utf-8")
                    current_line_count = 0
                    file_index += 1

                # Write the content chunk to the currently open file
                out_file.write(f"{chunk_path} = '{chunk_content}'\n\n")
                current_line_count += lines_to_add
            
            total_files_processed += 1


# --- Final cleanup ---
if out_file:
    out_file.close()
    print(f"Finished writing to '{out_file.name}'. Total lines: {current_line_count}")

print(f"\nDone ✅ Processed {total_files_processed} files. Saved to the '{OUTPUT_DIR}/' folder.")