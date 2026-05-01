# SKILL: Brand Guidelines (Anthropic Style)

## Extracted Design Tokens

### Colors
| Name | Hex | Usage |
| :--- | :--- | :--- |
| **Dark** | `#141413` | Primary text and dark backgrounds |
| **Light** | `#faf9f5` | Light backgrounds and text on dark |
| **Mid Gray** | `#b0aea5` | Secondary elements |
| **Light Gray** | `#e8e6dc` | Subtle backgrounds |
| **Orange** | `#d97757` | Primary accent color |
| **Blue** | `#6a9bcc` | Secondary accent color |
| **Green** | `#788c5d` | Tertiary accent color |

### Typography
- **Headings**: `Poppins`, sans-serif (Headings 24pt and larger)
- **Body Text**: `Lora`, serif
- **Fallback**: Arial (Headings), Georgia (Body)

### Spacing & UI
- **Buttons**: Background uses primary accent (Orange), text is Light.
- **Hierarchy**: High contrast text on Light Gray or Dark backgrounds.

## Implementation Status
- **globals.css**: Variables injected.
- **Google Fonts**: Linked in stylesheet.
- **Automation Script**: Available at `execution/apply_brand_guidelines.py`.
