import os
import re

def update_globals_css():
    path = "src/app/globals.css"
    if not os.path.exists(path):
        print(f"Error: {path} not found.")
        return

    with open(path, "r") as f:
        content = f.read()

    # Define brand variables
    brand_vars = """
  --brand-dark: #141413;
  --brand-light: #faf9f5;
  --brand-mid-gray: #b0aea5;
  --brand-light-gray: #e8e6dc;
  --brand-orange: #d97757;
  --brand-blue: #6a9bcc;
  --brand-green: #788c5d;
  --font-heading: 'Poppins', sans-serif;
  --font-body: 'Lora', serif;
"""

    # Add Google Fonts import at the top if not present
    fonts_import = "@import url('https://fonts.googleapis.com/css2?family=Lora:ital,wght@0,400..700;1,400..700&family=Poppins:wght@300;400;600;700&display=swap');\n"
    if fonts_import not in content:
        content = fonts_import + content

    # Inject variables into :root
    if ":root {" in content:
        content = content.replace(":root {", f":root {{{brand_vars}")
    else:
        content += f"\n:root {{{brand_vars}\n}}"

    # Update body font
    content = re.sub(r"font-family: [^;]+;", "font-family: var(--font-body);", content)

    with open(path, "w") as f:
        f.write(content)
    print(f"Updated {path} with brand guidelines.")

def update_tailwind_config():
    path = "tailwind.config.ts"
    # If it doesn't exist, we skip or create a basic one. 
    # The project uses @import "tailwindcss" in globals.css, suggesting Tailwind v4 or a specific setup.
    # I'll check package.json to be sure.
    pass

if __name__ == "__main__":
    update_globals_css()
    print("Brand guidelines instantiated successfully.")
