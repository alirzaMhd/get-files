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
        if 'lock' in filename:
            continue
        
        filepath = os.path.join(root, filename)
        rel_path = os.path.relpath(filepath, INPUT_DIR)
        
        # List of files to match - can be exact relative paths or just filenames
        # If it contains a path separator, it's treated as a relative path
        # Otherwise, it's treated as a filename (for backward compatibility)
        files_to_match = [
            # "current_architecture.txt",
            # "package.json",
            # "pages and modules.txt",
            # "stack.txt",
            # '.schema.prisma',
            # '.tsx',
            # 'analytics.controller.ts',
            # 'reports.controller.ts',
            # 'reports.service.ts',
            # 'sales.controller.ts',
            # 'sales.service.ts',
            # 'purchases.controller.ts',
            # 'purchases.service.ts',
            # 'cash.controller.ts',
            # 'cash.service.ts',
            # 'products.controller.ts',
            # 'products.service.ts',
            # 'customers.controller.ts',
            # 'customers.service.ts',
            # 'customers.module.ts',
            # 'create-customer.dto.ts',
            # 'update-customer.dto.ts',
            # 'transactions.module.ts',
            # 'purchases.controller.ts',
            # 'purchases.service.ts',
            # 'purchases.module.ts',
            # 'create-purchase.dto.ts',
            # 'update-purchase.dto.ts',
            # 'returns.controller.ts',
            # 'returns.service.ts',
            # 'returns.module.ts',
            # 'create-return.dto.ts',
            # 'update-return.dto.ts',
            'sales.controller.ts',
            'sales.service.ts',
            'sales.module.ts',
            'create-sale.dto.ts',
            'update-sale.dto.ts',
            # 'inventory.module.ts',
            # 'financials.module.ts',
            # 'ap.controller.ts',
            # 'ap.service.ts',
            # 'ap.module.ts',
            # 'create-ap.dto.ts',
            # 'update-ap.dto.ts',
            # 'record-payment.dto.ts',
            # 'ar.controller.ts',
            # 'ar.service.ts',
            # 'ar.module.ts',
            # 'create-ar.dto.ts',
            # 'update-ar.dto.ts',
            'bank-accounts.controller.ts',
            'bank-accounts.service.ts',
            'bank-accounts.module.ts',
            'create-bank-accounts.dto.ts',
            'update-bank-accounts.dto.ts',
            # 'record-transaction.dto.ts',
            # 'cash.controller.ts',
            # 'cash.service.ts',
            # 'cash.module.ts',
            # 'create-cash.dto.ts',
            # 'update-cash.dto.ts',
            # 'checks.controller.ts',
            # 'checks.service.ts',
            # 'checks.module.ts',
            # 'create-check.dto.ts',
            # 'update-check.dto.ts',
            # 'update-check-status.dto.ts',
            # 'expenses.controller.ts',
            # 'expenses.service.ts',
            # 'expenses.module.ts',
            # 'create-expense.dto.ts',
            # 'update-expense.dto.ts',
            # 'create-expense-category.dto.ts',
            # 'update-expense-category.dto.ts',
            # 'ap.controller.ts',
            # 'ap.service.ts',
            # 'ap.module.ts',
            # 'create-ap.dto.ts',
            # 'update-ap.dto.ts',
            # 'suppliers.controller.ts',
            # 'suppliers.service.ts',
            # 'suppliers.module.ts',
            # 'create-supplier.dto.ts',
            # 'update-supplier.dto.ts',
            # 'employees.module.ts',
            # 'attendance.controller.ts',
            # 'attendance.service.ts',
            # 'attendance.module.ts',
            # 'clock-out.dto.ts',
            # 'clock-in.dto.ts',
            # 'update-attendance.dto.ts',
            # 'payroll.controller.ts',
            # 'payroll.service.ts',
            # 'payroll.module.ts',
            # 'generate-payroll.dto.ts',
            # 'pay-payroll.dto.ts',
            # 'workshops.controller.ts',
            # 'workshops.service.ts',
            # 'workshops.module.ts',
            # 'create-workshop.dto.ts',
            # 'update-workshop.dto.ts',
            # 'create-work-order.dto.ts',
            # 'update-work-order.dto.ts',
            # 'transfer-work-order.dto.ts',
            # 'add-image.dto.ts',
            # 'update-status.dto.ts',
            # 'coins.controller.ts',
            # 'currency.controller.ts',
            # 'general-goods.controller.ts',
            # 'general-goods.service.ts',
            # 'general-goods.module.ts',
            # 'create-general-goods.dto.ts',
            # 'update-general-goods.dto.ts',
            # 'inventory.module.ts',
            # 'products.controller.ts',
            # 'raw-gold.controller.ts',
            # '.controller.ts',
            # 'qr-code.service.ts',
            # 'utilities.module.ts',
        ]
        
        # Check if the file matches any pattern
        should_process = False
        for pattern in files_to_match:
            # Normalize path separators for cross-platform compatibility
            normalized_rel_path = rel_path.replace('\\', '/')
            normalized_pattern = pattern.replace('\\', '/')
            
            # If pattern contains a path separator, check for exact relative path match
            if os.sep in pattern or '/' in pattern:
                # Check if relative path ends with or equals the pattern
                if normalized_rel_path == normalized_pattern or normalized_rel_path.endswith('/' + normalized_pattern):
                    should_process = True
                    break
            else:
                # If pattern is just a filename, check if filename matches (backward compatibility)
                if filename == pattern or filename.endswith(pattern):
                    should_process = True
                    break
        
        if should_process:
            try:
                with open(filepath, "r", encoding="utf-8") as f:
                    content = f.read()
            except Exception as e:
                print(f"Could not read file {filepath}: {e}")
                continue

            # --- 3. Split content if it's too large itself ---
            content_lines = content.splitlines()
            num_content_lines = len(content_lines)

            # We set a cpython getfile.pyhunk size slightly smaller than MAX_LINES to be safe.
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