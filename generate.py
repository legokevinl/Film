import os

IMAGE_FOLDER = "photos"
OUTPUT_FILE = "index.html"

valid_ext = [".jpg", ".jpeg", ".png", ".webp", ".gif"]

# 读取所有图片
images = [
    f for f in os.listdir(IMAGE_FOLDER)
    if os.path.splitext(f)[1].lower() in valid_ext
]

images.sort()

# 转成 JS 数组
js_images = ",\n    ".join([f'"{img}"' for img in images])

html = f"""
<!DOCTYPE html>
<html lang="zh">
<head>
<meta charset="UTF-8">
<title>My Photo Gallery</title>

<style>
body {{
    margin: 0;
    background: #0b0b0f;
    color: white;
    font-family: Arial, sans-serif;
}}

h1 {{
    text-align: center;
    padding: 20px;
    font-weight: 300;
    letter-spacing: 2px;
}}

.gallery {{
    column-count: 4;
    column-gap: 12px;
    padding: 20px;
}}

@media (max-width: 1200px) {{
    .gallery {{ column-count: 3; }}
}}

@media (max-width: 800px) {{
    .gallery {{ column-count: 2; }}
}}

@media (max-width: 500px) {{
    .gallery {{ column-count: 1; }}
}}

.gallery img {{
    width: 100%;
    margin-bottom: 12px;
    border-radius: 12px;
    cursor: pointer;
    transition: 0.3s;
    break-inside: avoid;
}}

.gallery img:hover {{
    transform: scale(1.03);
    filter: brightness(1.1);
}}

#lightbox {{
    position: fixed;
    display: none;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background: rgba(0,0,0,0.9);
    justify-content: center;
    align-items: center;
}}

#lightbox img {{
    max-width: 90%;
    max-height: 90%;
    border-radius: 10px;
}}
</style>
</head>

<body>

<h1>📸 My Photo Gallery</h1>

<div class="gallery" id="gallery"></div>

<div id="lightbox" onclick="closeLightbox()">
    <img id="lightbox-img">
</div>

<script>
const photosPath = "photos/";
const images = [
    {js_images}
];

const gallery = document.getElementById("gallery");

images.forEach(img => {{
    const el = document.createElement("img");
    el.src = photosPath + img;
    el.loading = "lazy";

    el.onclick = () => {{
        document.getElementById("lightbox").style.display = "flex";
        document.getElementById("lightbox-img").src = el.src;
    }};

    gallery.appendChild(el);
}});

function closeLightbox() {{
    document.getElementById("lightbox").style.display = "none";
}}
</script>

</body>
</html>
"""

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    f.write(html)

print(f"✅ index.html 已生成，共 {len(images)} 张图片")