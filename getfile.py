import os

# directory containing your HTML/CSS/JS files
input_dir = "./"   # change if needed
output_file = "html_files.txt"

with open(output_file, "w", encoding="utf-8") as out:
    for root, dirs, files in os.walk(input_dir):
        for filename in files:
            if filename.endswith(("admin.controller.ts", "admin.routes.ts", "admin.service.ts",
                                "product.html", "products.js",
                                "product.controller.ts", "product.routes.ts", "product.service.ts", "product.entity.ts", "product.validation.ts",
                                "dashboard.html")):
                filepath = os.path.join(root, filename)
                with open(filepath, "r", encoding="utf-8") as f:
                    content = f.read()
                    # escape single quotes so it stays valid
                    content = content.replace("'", "\\'")
                    # use relative path instead of just filename
                    rel_path = os.path.relpath(filepath, input_dir)
                    out.write(f"{rel_path} = '{content}'\n\n")

print(f"Done ✅ Saved to {output_file}")
