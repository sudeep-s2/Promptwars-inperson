import os
import re

def apply_spec(spec_path, css_path):
    if not os.path.exists(spec_path):
        print(f"Error: {spec_path} not found.")
        return
    
    with open(spec_path, "r") as f:
        spec_text = f.read()
    
    # Extract colors using regex
    colors = {}
    color_matches = re.findall(r"([a-zA-Z ]+ Color|Background|Text): (#[0-9A-Fa-f]{6})", spec_text)
    for label, hex_code in color_matches:
        colors[label.lower().replace(" ", "-")] = hex_code
    
    # Extract fonts
    font_match = re.search(r"Font Families: ([^\\n]+)", spec_text)
    fonts = font_match.group(1) if font_match else "Inter, sans-serif"

    # Update CSS
    if not os.path.exists(css_path):
        print(f"Error: {css_path} not found.")
        return

    with open(css_path, "r") as f:
        css_content = f.read()

    # Create new brand variables
    brand_vars = f"""
  --background: {colors.get('background', '#000000')};
  --foreground: {colors.get('text', '#F5F5F7')};
  --brand-primary: {colors.get('primary-color', '#0071E3')};
  --brand-accent: {colors.get('accent-color', '#0071E3')};
  --font-sans: {fonts.split(',')[0].strip() if ',' in fonts else fonts};
"""

    # Inject into :root
    if ":root {" in css_content:
        # Replace or insert
        css_content = re.sub(r":root \{[^}]*\}", f":root {{{brand_vars}\n}}", css_content, flags=re.DOTALL)
    else:
        css_content = f":root {{{brand_vars}\n}}\n" + css_content

    with open(css_path, "w") as f:
        f.write(css_content)
    
    print(f"Successfully applied Apple brand styles to {css_path}")

if __name__ == "__main__":
    apply_spec("tmp/brand_spec_apple_com.md", "src/app/globals.css")
