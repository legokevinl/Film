import os

IMAGE_FOLDER = "photos"
OUTPUT_FILE = "index.html"

valid_ext = (".jpg", ".jpeg", ".png", ".webp", ".gif")

images = sorted([
    f for f in os.listdir(IMAGE_FOLDER)
    if f.lower().endswith(valid_ext)
])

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
    break-inside: avoid;
    transition: 0.25s;
    background: #222;
}}

.gallery img:hover {{
    transform: scale(1.02);
    filter: brightness(1.1);
}}

#lightbox {{
    position: fixed;
    display: none;
    top: 0; left: 0;
    width: 100%; height: 100%;
    background: rgba(0,0,0,0.92);
    justify-content: center;
    align-items: center;
    z-index: 999;
}}

#lightbox img {{
    max-width: 92%;
    max-height: 92%;
    border-radius: 10px;
}}
</style>
</head>

<body>

<h1>📸 My Photo Gallery</h1>

<div class="gallery">
"""

# =========================
# 关键：直接生成 img 标签（最稳定）
# =========================
for img in images:
    html += f'<img src="photos/{img}" loading="lazy">\n'

html += """
</div>

<div id="lightbox" onclick="this.style.display='none'">
    <img id="lightbox-img">
</div>

<script>
// 点击放大（极简稳定版）
document.addEventListener("click", function(e) {
    if (e.target.tagName === "IMG") {
        const lb = document.getElementById("lightbox");
        const lbImg = document.getElementById("lightbox-img");

        lb.style.display = "flex";
        lbImg.src = e.target.src;
    }
});
</script>

</body>
</html>
"""

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    f.write(html)

print(f"✅ 稳定版生成完成：{len(images)} 张图片")