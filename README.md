# Brand Identity Scrollytelling App (BISA)

This application is a proof-of-concept for an automated "Brand Intelligence" pipeline. It combines AI-powered scraping with high-end frontend presentation.

## 🚀 Key Features

- **Automated Brand Extraction**: Uses Firecrawl to scrape any website and extract its brand identity (colors, fonts, assets).
- **AI-Driven Design Specification**: Generates a structured Markdown design spec in `tmp/`.
- **Dynamic Frontend Branding**: Automatically updates the Next.js `globals.css` theme variables based on the extracted brand.
- **Premium Scrollytelling**: Showcases the brand using a high-performance Next.js + Framer Motion + Canvas scroll sequence.

## 🏗️ Architecture (3-Layer)

1.  **Directive Layer (`directives/`)**: SOPs and instruction sets for scraping and building.
2.  **Execution Layer (`execution/`)**: Deterministic Python scripts that handle API calls and file mutations.
3.  **Presentation Layer (`src/`)**: A modern Next.js 16 application optimized for visual excellence.

## 🛠️ Getting Started

### 1. Install Dependencies
```bash
npm install
pip install -r requirements.txt
```

### 2. Configure Environment
Add your Firecrawl API key to `.env`:
```
FIRECRAWL_API_KEY=your_key_here
```

### 3. Run the Pipeline
Extract brand data:
```bash
python3 execution/extract_brand_identity.py https://example.com
```
Apply to frontend:
```bash
python3 execution/apply_brand_spec.py
```

### 4. Start the App
```bash
npm run dev
```

## 📂 Project Structure
- `directives/`: Project SOPs.
- `execution/`: Python tools.
- `src/`: Next.js source code.
- `public/frames/`: Assets for scrollytelling animation.
- `tmp/`: Generated brand specifications.
- `skill-creator/`: Framework for building and evaluating AI skills.

---
Created by Antigravity AI.
