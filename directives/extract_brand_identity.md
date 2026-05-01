# Directive: Extract Brand Identity

## Goal
Extract a comprehensive brand identity and design system from a target URL to use as a specification for building identically branded websites.

## Inputs
- `url`: The full URL of the website to analyze.

## Tools
- `execution/extract_brand_identity.py`: The Python script that calls Firecrawl API.

## Requirements
- Valid `FIRECRAWL_API_KEY` in `.env`.
- Firecrawl API access with `branding` and `images` format support.

## Output
- A structured Markdown document containing:
    1. **Brand Assets**: Logos, favicons, key images.
    2. **Color Palette**: Hex codes for primary/secondary/accent/background/text.
    3. **Typography & Styling**: Fonts, spacing units, border radiuses.
    4. **UI Components**: Specifications for buttons and inputs.
    5. **Core Content**: Summary of the site's structure/copy.

## Instructions
1. Ensure the `url` is valid.
2. Run `python execution/extract_brand_identity.py <url>`.
3. Review the generated specification in `tmp/`.
4. If the API fails due to timeout, retry once.
5. If certain fields (e.g., typography) are missing from the API response, try to infer them from the markdown or note them as "Not detected".

## Edge Cases
- **Auth Failure**: Verify `FIRECRAWL_API_KEY`.
- **Invalid URL**: Ensure URL starts with `http://` or `https://`.
- **Scraping Blocked**: Some sites might block Firecrawl; check the error message in the output.
