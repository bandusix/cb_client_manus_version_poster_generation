import json
import os
from manus_poster_generator import generate_poster

colors = {
    "red_pink": "#FF6A7A",
    "light_blue": "#6A8BFF",
    "light_green": "#6AFF8B",
    "light_yellow": "#FFD16A",
    "light_purple": "#B56AFF",
    "light_gray": "#8A95A5"
}

with open('example_data.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

os.makedirs('examples', exist_ok=True)

for name, color in colors.items():
    print(f"Generating {name}...")
    generate_poster(
        icon_url=data.get('icon_url', ''),
        brand_text=data.get('brand_text', ''),
        main_text=data.get('main_text', ''),
        cta_url=data.get('cta_url', ''),
        cta_text=data.get('cta_text', ''),
        poster_urls=data.get('poster_urls', []),
        output_path=f"examples/{name}.png",
        theme_color=color
    )