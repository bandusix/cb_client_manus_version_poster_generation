# Manus Auto Poster Generator

[English Version](README.md) | [中文版](README_zh.md)

This is an auto poster generator script designed to quickly create posters featuring a grid of images, a brand icon, responsive typography for the main title, and a CTA (Call To Action) button. It is built specifically for API integration, batch processing, and cross-language compatibility.

## 🎨 Theme Examples

| Default Red/Pink (`#FF6A7A`) | Light Blue (`#6A8BFF`) | Light Green (`#6AFF8B`) |
| :---: | :---: | :---: |
| <img src="examples/red_pink.png" width="300"/> | <img src="examples/light_blue.png" width="300"/> | <img src="examples/light_green.png" width="300"/> |
| **Light Yellow** (`#FFD16A`) | **Light Purple** (`#B56AFF`) | **Light Gray** (`#8A95A5`) |
| <img src="examples/light_yellow.png" width="300"/> | <img src="examples/light_purple.png" width="300"/> | <img src="examples/light_gray.png" width="300"/> |

## 🌟 Core Features
- **Highly Responsive Typography**: Automatically adjusts the font size to fit the canvas, ensuring no text overflow or truncation, regardless of title length or language.
- **Smart Centering**: Achieves precise horizontal visual centering of text and icons using character metrics (Ascent/Descent).
- **Auto Theme Coloring**: Randomly selects from 6 elegant light gradient backgrounds (e.g., light blue, pink, green) if no color is specified; also supports custom theme colors.
- **Robust Download Mechanism**: Includes network timeout retries and exception handling to prevent generation interruption due to image download failures.
- **Flexible API Integration**: Supports local calls, command-line file arguments, and direct JSON string arguments.

---

## 🛠️ Parameters

Whether you call it via CLI or code, the underlying data structure (JSON/Dict) requires the following parameters:

| Parameter | Type | Required | Description | Example |
| :--- | :--- | :--- | :--- | :--- |
| `icon_url` | String | No | Top-left brand icon. Supports network URLs or absolute local paths. | `"https://capybaba.io/favicon.png"` |
| `brand_text` | String | No | Brand name displayed next to the icon. | `"capybaba.io"` |
| `main_text` | String | Yes | Main title on the left. Use `\n` for line breaks. | `"Top 10\nComedy\nMovies & TV\nShows"` |
| `cta_url` | String | No | Bottom-left CTA/play button icon. Supports network URLs or local paths. | `"assets/play_icon.png"` |
| `cta_text` | String | No | Call-to-action text displayed next to the CTA icon. | `"Watch Now"` |
| `poster_urls` | Array | Yes | Array of poster image URLs for the right grid. 9-10 network images recommended. | `["https://xxx/1.jpg", "https://xxx/2.jpg"]` |
| `output_path` | String | No | The output path for the generated poster. | `"manus_output.png"` |
| `theme_color` | String | No | [Optional] Custom gradient background color (Hex format). If omitted, a random light theme is selected. | `"#FF6A7A"` |

---

## 🚀 How to Use

You can choose any of the following methods depending on your business scenario (e.g., Python backend vs Node.js/Go backend).

### Method 1: CLI + JSON String (Best for Cross-Language APIs)
If your backend is Node.js, Go, or PHP, the simplest way to call this script is by passing the assembled JSON object as a string via the `--json` parameter.

```bash
python3 manus_poster_generator.py --json '{
    "icon_url": "https://capybaba.io/favicon-128x128.png",
    "brand_text": "capybaba.io",
    "main_text": "Top 10\nComedy\nMovies & TV\nShows",
    "cta_url": "assets/play_icon.png",
    "cta_text": "Watch Now",
    "poster_urls": [
        "https://media.themoviedb.org/t/p/w220_and_h330_face/7wIBfBl2gejt6xHxNSK0reVIm7E.jpg",
        "https://media.themoviedb.org/t/p/w220_and_h330_face/bRBeSHfGHwkEpImlhxPmOcUsaeg.jpg"
    ],
    "output_path": "manus_poster.png"
}'
```

### Method 2: CLI + Local JSON File
Generate a `.json` file locally first, then pass the file path via `--config`. This method is suitable for batch processing or testing.

```bash
# Assuming example_data.json is ready
python3 manus_poster_generator.py --config example_data.json
```

### Method 3: Pure Python Module Import (For Python Backends)
If your backend is already written in Python (e.g., Flask, FastAPI, Django), you can just `import` it.

```python
from manus_poster_generator import generate_poster

# Assemble your data
payload = {
    "icon_url": "https://capybaba.io/favicon-128x128.png",
    "brand_text": "capybaba.io",
    "main_text": "Top 10\nComedy\nMovies & TV\nShows",
    "cta_url": "assets/play_icon.png",
    "cta_text": "Watch Now",
    "poster_urls": [
        "https://media.themoviedb.org/t/p/w220_and_h330_face/7wIBfBl2gejt6xHxNSK0reVIm7E.jpg",
        "https://media.themoviedb.org/t/p/w220_and_h330_face/bRBeSHfGHwkEpImlhxPmOcUsaeg.jpg",
        "https://media.themoviedb.org/t/p/w220_and_h330_face/7F0jc75HrSkLVcvOXR2FXAIwuEv.jpg",
        "https://media.themoviedb.org/t/p/w220_and_h330_face/znTPnXCK3lEQJgqXCvP7e5FUz6f.jpg",
        "https://media.themoviedb.org/t/p/w220_and_h330_face/wfuqMlaExcoYiUEvKfVpUTt1v4u.jpg",
        "https://media.themoviedb.org/t/p/w220_and_h330_face/buPFnHZ3xQy6vZEHxbHgL1Pc6CR.jpg",
        "https://media.themoviedb.org/t/p/w220_and_h330_face/yihdXomYb5kTeSivtFndMy5iDmf.jpg",
        "https://media.themoviedb.org/t/p/w220_and_h330_face/jjyuk0edLiW8vOSnlfwWCCLpbh5.jpg",
        "https://media.themoviedb.org/t/p/w220_and_h330_face/mjkS2iAgWj3ik1DTjvI15nHZ7yl.jpg"
    ],
    "output_path": "manus_poster.png"
}

# Call the function
generate_poster(**payload)
```