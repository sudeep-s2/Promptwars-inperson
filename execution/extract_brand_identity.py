import os
import json
import requests
from typing import Dict, Any, Optional

def extract_brand_identity(url: str, api_key: str) -> Dict[str, Any]:
    """
    Uses Firecrawl API to extract brand identity and accessibility mapping from a URL.
    """
    endpoint = "https://api.firecrawl.dev/v1/scrape"
    
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "url": url,
        "formats": ["markdown", "branding", "json"],
        "jsonOptions": {
            "prompt": "Extract a detailed mapping of the page's semantic HTML structure (e.g., <header>, <nav>, <main>, <section>, <footer>) and all accessibility ARIA attributes (e.g., role, aria-label, aria-expanded, aria-hidden). Return a clean, hierarchical overview of the document's layout and accessibility features."
        },
        "onlyMainContent": True
    }
    
    try:
        response = requests.post(endpoint, json=payload, headers=headers, timeout=120)
        if response.status_code != 200:
            return {"error": f"Scrape failed: {response.status_code} - {response.text}"}
        data = response.json()
        
        if not data.get("success"):
            return {"error": f"Scrape failed: {data.get('error', 'Unknown error')}"}
            
        return data.get("data", {})
        
    except requests.exceptions.RequestException as e:
        return {"error": f"Request failed: {str(e)}"}

def format_brand_spec(data: Dict[str, Any]) -> str:
    """
    Formats the raw data into a clean design specification document.
    """
    branding = data.get("branding", {})
    metadata = data.get("metadata", {})
    images = data.get("images", [])
    markdown = data.get("markdown", "")
    extraction = data.get("json", {}) # The result of the custom JSON prompt
    
    spec = []
    spec.append(f"# Brand Identity & Accessibility Specification: {metadata.get('title', 'Unknown Site')}")
    spec.append(f"**Target URL:** {data.get('url', 'N/A')}\n")
    
    # 1. Brand Assets
    spec.append("## 1. Brand Assets")
    logo = branding.get("logo") or metadata.get("ogImage")
    spec.append(f"- **Primary Logo/Image:** {logo if logo else 'Not detected'}")
    spec.append(f"- **Favicon:** {metadata.get('favicon', 'Not detected')}")
    
    hero_images = [img.get("url") for img in images if img.get("url")]
    if hero_images:
        spec.append("- **Detected Images:**")
        for img in hero_images[:5]:
            spec.append(f"  - {img}")
    spec.append("")
    
    # 2. Color Palette
    spec.append("## 2. Color Palette")
    colors = branding.get("colors", {})
    spec.append(f"- **Detected Scheme:** {branding.get('colorScheme', 'Unknown')}")
    spec.append(f"- **Primary Color:** {colors.get('primary', 'N/A')}")
    spec.append(f"- **Secondary Color:** {colors.get('secondary', 'N/A')}")
    spec.append(f"- **Accent Color:** {colors.get('accent', 'N/A')}")
    spec.append(f"- **Background:** {colors.get('background', 'N/A')}")
    spec.append(f"- **Text:** {colors.get('text', 'N/A')}")
    spec.append("")
    
    # 3. Typography & Styling
    spec.append("## 3. Typography & Styling")
    typography = branding.get("typography", {})
    spec.append(f"- **Font Families:** {', '.join(typography.get('fontFamilies', [])) if typography.get('fontFamilies') else 'N/A'}")
    
    spacing = branding.get("spacing", {})
    spec.append(f"- **Base Spacing:** {spacing.get('baseUnit', 'N/A')}")
    spec.append(f"- **Border Radius:** {spacing.get('borderRadius', 'N/A')}")
    spec.append("")
    
    # 4. UI Components
    spec.append("## 4. UI Components")
    components = branding.get("components", {})
    buttons = components.get("buttons", {})
    spec.append("### Buttons")
    spec.append(f"- **Background:** {buttons.get('backgroundColor', 'N/A')}")
    spec.append(f"- **Text Color:** {buttons.get('textColor', 'N/A')}")
    spec.append(f"- **Border:** {buttons.get('border', 'N/A')}")
    
    inputs = components.get("inputs", {})
    spec.append("### Inputs")
    spec.append(f"- **Border:** {inputs.get('border', 'N/A')}")
    spec.append(f"- **Background:** {inputs.get('backgroundColor', 'N/A')}")
    spec.append("")

    # 5. Semantic Structure & Accessibility (NEW)
    spec.append("## 5. Semantic Structure & Accessibility")
    if extraction:
        spec.append("```json")
        spec.append(json.dumps(extraction, indent=2))
        spec.append("```")
    else:
        spec.append("- No semantic/accessibility data extracted.")
    spec.append("")
    
    # 6. Core Content Summary
    spec.append("## 6. Core Content Summary")
    summary = markdown[:1000] + "..." if len(markdown) > 1000 else markdown
    spec.append(summary)
    
    return "\n".join(spec)

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python extract_brand_identity.py <url>")
        sys.exit(1)
        
    url = sys.argv[1]
    api_key = os.getenv("FIRECRAWL_API_KEY")
    
    if not api_key:
        print("Error: FIRECRAWL_API_KEY environment variable not set.")
        sys.exit(1)
        
    print(f"Scraping {url} for brand identity and semantic structure...")
    data = extract_brand_identity(url, api_key)
    
    if "error" in data:
        print(f"Error: {data['error']}")
        sys.exit(1)
        
    report = format_brand_spec(data)
    
    # Save to tmp
    os.makedirs("tmp", exist_ok=True)
    safe_url = url.replace("https://", "").replace("http://", "").replace("/", "_").replace(".", "_")
    filename = f"tmp/brand_spec_{safe_url}.md"
    with open(filename, "w") as f:
        f.write(report)
        
    print(f"\n--- SUCCESS ---\nBrand specification generated: {filename}")
    print("\n" + report[:500] + "...\n")

