import os

IMAGE_FOLDER = "photos"
OUTPUT_FILE = "index.html"

print("当前工作目录:", os.getcwd())

if not os.path.exists(IMAGE_FOLDER):
    print("❌ 找不到文件夹:", IMAGE_FOLDER)
    exit()

valid_ext = [".jpg", ".jpeg", ".png", ".webp", ".gif"]

images = os.listdir(IMAGE_FOLDER)
print("原始文件:", images)

images = [
    f for f in images
    if os.path.splitext(f)[1].lower() in valid_ext
]

print("筛选后图片:", images)

if len(images) == 0:
    print("❌ 没有找到图片文件")
    exit()

images.sort()

html = "<html><body><h1>My Gallery</h1>"

for img in images:
    html += f'<img src="{IMAGE_FOLDER}/{img}" width="200">\n'

html += "</body></html>"

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    f.write(html)

print("✅ index.html 已生成，共", len(images), "张图片")