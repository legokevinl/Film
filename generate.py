import os

IMAGE_FOLDER = "photos"
OUTPUT_FILE = "index.html"

valid_ext = [".jpg", ".jpeg", ".png", ".webp", ".gif"]

images = [
    f for f in os.listdir(IMAGE_FOLDER)
    if os.path.splitext(f)[1].lower() in valid_ext
]

images.sort()

js_images = ",\n    ".join([f'"{img}"' for img in images])

html = f"""
<!DOCTYPE html>
<html lang="zh">
<head>
<meta charset="UTF-8">
<title>My Gallery</title>

<style>
body {{
    margin: 0;
    background: #0b0b0f;
    color: white;
    font-family: Arial;
}}

h1 {{
    text-align: center;
    padding: 20px;
    font-weight: 300;
}}

.gallery {{
    column-count: 4;
    column-gap: 12px;
    padding: 20px;
}}

@media (max-width: 1200px) {{ .gallery {{ column-count: 3; }} }}
@media (max-width: 800px) {{ .gallery {{ column-count: 2; }} }}
@media (max-width: 500px) {{ .gallery {{ column-count: 1; }} }}

img {{
    width: 100%;
    margin-bottom: 12px;
    border-radius: 12px;
    cursor: pointer;
    break-inside: avoid;
    background: #222;
    transition: 0.3s;
}}

img:hover {{
    transform: scale(1.02);
}}

#lightbox {{
    position: fixed;
    display: none;
    top: 0; left: 0;
    width: 100%; height: 100%;
    background: rgba(0,0,0,0.9);
    justify-content: center;
    align-items: center;
}}

#lightbox img {{
    max-width: 90%;
    max-height: 90%;
}}
</style>
</head>

<body>

<h1>📸 My Gallery</h1>

<div class="gallery" id="gallery"></div>

<div id="lightbox" onclick="this.style.display='none'">
    <img id="lightbox-img">
</div>

<script>
const photosPath = "photos/";
const images = [
    {js_images}
];

const gallery = document.getElementById("gallery");

/* =========================
   🚀 分批加载（关键优化）
========================= */
let index = 0;
const batchSize = 20;

function loadBatch() {{
    const end = Math.min(index + batchSize, images.length);

    for (let i = index; i < end; i++) {{
        const img = document.createElement("img");

        // 懒加载关键
        img.dataset.src = photosPath + images[i];
        img.loading = "lazy";

        gallery.appendChild(img);
    }}

    index = end;
    observeImages();
}}

loadBatch();

/* =========================
   👀 IntersectionObserver 懒加载
========================= */
function observeImages() {{
    const imgs = document.querySelectorAll("img");

    const observer = new IntersectionObserver(entries => {{
        entries.forEach(entry => {{
            if (entry.isIntersecting) {{
                const img = entry.target;
                if (!img.src) {{
                    img.src = img.dataset.src;
                }}
                observer.unobserve(img);
            }}
        }});
    }});

    imgs.forEach(img => observer.observe(img));
}}

/* =========================
   🖼 点击放大
========================= */
document.addEventListener("click", e => {{
    if (e.target.tagName === "IMG") {{
        document.getElementById("lightbox").style.display = "flex";
        document.getElementById("lightbox-img").src = e.target.src;
    }}
}});
</script>

</body>
</html>
"""

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    f.write(html)

print(f"✅ 已优化加载，共 {len(images)} 张图片")