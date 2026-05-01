# Directive: Apply Brand Guidelines

## Goal
Apply the official brand colors and typography (Anthropic style) to the project's styling system.

## Inputs
- None (Directly updates project files)

## Tools
- `execution/apply_brand_guidelines.py`: Updates `globals.css` and `tailwind.config.ts`.

## Brand Specifications
### Colors
- **Dark**: `#141413` (Primary text/backgrounds)
- **Light**: `#faf9f5` (Light backgrounds)
- **Mid Gray**: `#b0aea5`
- **Light Gray**: `#e8e6dc`
- **Orange**: `#d97757` (Primary accent)
- **Blue**: `#6a9bcc` (Secondary accent)
- **Green**: `#788c5d` (Tertiary accent)

### Typography
- **Headings**: Poppins
- **Body**: Lora

## Instructions
1. Run `python execution/apply_brand_guidelines.py`.
2. Verify that `src/app/globals.css` has been updated with the new color variables.
3. Ensure Google Fonts are imported for Poppins and Lora.
4. Update components to use the new brand tokens.
