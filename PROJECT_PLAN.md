# Buratino Project - Next Plan

## Project Overview
This is a web-based translation project for the classic Russian children's book **"Золотой ключик, или приключения Буратино"** (The Golden Key, or The Adventures of Buratino) by Aleksey Nikolayevich Tolstoy.

- **Original Language:** Russian
- **Translated Language:** Indonesian
- **Translator:** Heri Rudini
- **Original Publication:** 1936
- **Translation Published:** October 29, 2023
- **Hosting:** GitHub Pages (https://herirudini.github.io/buratino)

## Current Project Status
✅ **Completed:**
- Indonesian translation of the full book
- Website with responsive design
- 60 illustrations integrated (image001.png - image060.png)
- SEO optimization with metadata and JSON-LD
- Google Analytics integration
- Mobile-responsive CSS

✅ **Resolved:**
- The AST Publisher (Moscow) illustrations are no longer used; all 60 images are
  now original AI-generated artwork owned by the author, and `README.html` /
  `LICENSE` reflect that.

## 🎯 Next Plan: Replace Illustrations with AI-Generated Images

### Objective
Replace all 60 existing illustrations with AI-generated images to:
1. Resolve copyright concerns with AST Publisher illustrations
2. Achieve full ownership of all project assets
3. Create original, unique artwork for the book
4. Eliminate pending permission request status

### 🔴 PRIMARY PRIORITY: CONSISTENCY OVER QUALITY
**The most important requirement is visual consistency across all 60 images.**
- Characters must look identical throughout the book
- Art style must remain constant (simple 2D anime, minimalist)
- Color palette must not change
- Character proportions must stay the same
- Readers should experience a unified visual narrative

**→ See CONSISTENCY_GUIDE.md for detailed requirements**

### Implementation Details

#### Target Images
- **Location:** `/illustration/` folder
- **Count:** 60 PNG images
- **File Pattern:** image001.png through image060.png

#### AI Image Generation Requirements
- **Style:** Simple 2D anime style characters (minimalist, not complex or rich in detail)
- **Approach:** Clean, straightforward children's book illustrations with whimsical and adventure-themed aesthetics
- **Simplicity:** Keep designs simple and easy to understand; avoid overly detailed or complex artwork
- **Theme:** Match the story of Buratino's golden key adventure
- **Consistency:** Maintain consistent simple anime art style across all 60 images
- **Format:** PNG files (matching current format)
- **Resolution:** Minimum 400px width (to match current CSS `img { width: 400px; }`)

#### Story Context for Illustrations
The book tells the story of a wooden puppet (Pinocchio-like character) named Buratino who goes on adventures with friends searching for a golden key hidden in a secret forest. Key scenes include:
- Buratino's creation
- Meetings with various characters
- Forest adventures
- Treasure hunting
- Character interactions and friendships

### Files Updated After Image Generation
- **README.html:** ✅ illustration notice now states the images are AI-generated
  originals created in 2026; the AST Publisher exception is gone
- **LICENSE:** ✅ Part 3 claims full ownership of the new artwork
- **index.html:** No changes needed (dynamically loads images)
- **style.css:** No changes needed

### Documentation to Add/Update
- Add AI generation credits/attribution
- Update copyright/licensing section
- Document the AI generation date (August 2026)

## Technical Notes
- Images are embedded in HTML via `<img>` tags
- CSS responsive design already supports various image sizes
- Images use `box-shadow: 1px 1px 10px 1px #888888;` and `border-radius: 20px;`
- Mobile breakpoints: 700px and 440px width

## Success Criteria
✓ All 60 images in `/illustration/` folder replaced with AI-generated versions
✓ README.html copyright section updated
✓ Website displays correctly with new illustrations
✓ Full project ownership claimed for all assets
✓ Copyright/permission concerns resolved
