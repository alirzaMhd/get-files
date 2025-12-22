import json
import os

def extract_and_save_snippets(notebook_path, output_folder, output_filename):
    """
    Parses a Colab notebook, extracts code with titles, and saves them
    to a specific text file in a specific folder.
    """
    
    # 1. Load the Notebook
    try:
        with open(notebook_path, 'r', encoding='utf-8') as f:
            notebook = json.load(f)
    except FileNotFoundError:
        print(f"Error: The file '{notebook_path}' was not found.")
        return
    except json.JSONDecodeError:
        print(f"Error: The file '{notebook_path}' is not a valid JSON/Notebook file.")
        return

    # 2. Prepare the Output Directory and File
    # Create the directory if it does not exist
    os.makedirs(output_folder, exist_ok=True)
    
    # Construct the full path (e.g., colab_files/colab_snippt.txt)
    output_path = os.path.join(output_folder, output_filename)

    current_title = None
    count = 0

    # 3. Open the output file for writing
    with open(output_path, 'w', encoding='utf-8') as out_file:
        
        # Iterate through cells
        for cell in notebook.get('cells', []):
            
            # --- Check for Title (Markdown) ---
            if cell['cell_type'] == 'markdown':
                content = "".join(cell['source'])
                lines = content.split('\n')
                for line in lines:
                    if line.strip().startswith('#'):
                        current_title = line.strip().lstrip('#').strip()
                        break 
            
            # --- Check for Code ---
            elif cell['cell_type'] == 'code':
                source_code = "".join(cell['source']).strip()
                
                if source_code:
                    # Escape existing double quotes in the code to prevent formatting issues
                    # (Optional: remove .replace if you want raw code)
                    clean_code = source_code.replace('"', "'") 
                    
                    # Write to file
                    if current_title:
                        out_file.write(f"Title: {current_title}\n")
                    
                    # Write the code wrapped in ""
                    out_file.write(f'"{clean_code}"\n')
                    out_file.write("-" * 20 + "\n") # Separator
                    
                    count += 1

    print(f"Success! Extracted {count} snippets.")
    print(f"Results saved to: {output_path}")

# ==========================================
# Example Usage
# ==========================================

# 1. Name of your downloaded notebook
input_filename = "texture_editing.ipynb"  # <--- REPLACE THIS with your file name

# 2. Define output settings
folder_name = "colab_files"
text_file_name = "colab_snippt.txt"

# 3. Run the function
extract_and_save_snippets(input_filename, folder_name, text_file_name)