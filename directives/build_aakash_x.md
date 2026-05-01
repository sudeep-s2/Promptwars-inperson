# Directive: Build Aakash X Landing Page

## Goal
Build a premium, high-end "Scrollytelling" landing page for the fictional headphone brand "Aakash X" using Next.js, Framer Motion, and HTML5 Canvas.

## Requirements
- **Framework**: Next.js 14 (App Router).
- **Styling**: Tailwind CSS (as specified in the project prompt).
- **Animation**: Framer Motion `useScroll` linked to an image sequence (120 frames).
- **Performance**: Use HTML5 Canvas for rendering the sequence.
- **Aesthetics**: Pure Dark Mode (#050505), minimalist typography (Inter/San Francisco).

## Project Structure
- `src/app/page.tsx`: Main landing page entry.
- `src/components/HeadphoneScroll.tsx`: The core sticky canvas component.
- `src/app/globals.css`: Global styles including the base background color.

## Implementation Steps
1. **Initialize Next.js**: Run `npx create-next-app@latest ./ --typescript --tailwind --eslint --app --src-dir --import-alias "@/*"`.
2. **Setup Canvas Logic**: Implement the frame-loading and canvas-drawing logic in `HeadphoneScroll.tsx`.
3. **Scroll Interpolation**: Map scroll progress [0, 1] to frame index [0, 119].
4. **Overlay Content**: Add fading text elements at specific scroll checkpoints (0%, 30%, 60%, 90%).
5. **Loading State**: Implement a pre-loader for the 120 images.
6. **Placeholder Assets**: Use `execution/generate_placeholder_frames.py` to generate test frames if needed.

## Assets
- Need 120 images named `frame_[i]_delay-0.04s.webp` in `/public/frames/`.
- Generated placeholder frames for initial testing.

## Edge Cases
- Canvas scaling on mobile.
- Image pre-loading failure.
- Performance on low-end devices (smooth interpolation).
