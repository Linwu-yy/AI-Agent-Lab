# -*- coding: utf-8 -*-
"""
压缩 assets (图片、截图) 中的作品图片。

流程：
1. 把原图备份到 原图/ 子文件夹（供网页"点击查看原图"使用）
2. 在原始位置生成压缩版（最长边 1600px，JPEG 质量 82）
3. 打印压缩前后大小对比

以后新增 作品N.jpg 后重新运行本脚本即可：
    python compress_images.py
"""
from pathlib import Path
from PIL import Image, ImageOps

ASSETS = Path(r"d:\AI-Agent-Lab\assets (图片、截图)")
BACKUP = ASSETS / "原图"
MAX_DIM = 1600      # 压缩版最长边
QUALITY = 82        # JPEG 质量


def fmt(n):
    if n >= 1024 * 1024:
        return f"{n / 1024 / 1024:.2f} MB"
    return f"{n / 1024:.0f} KB"


BACKUP.mkdir(exist_ok=True)

files = sorted(
    p for p in ASSETS.glob("*.jpg")
    if p.name.startswith(("作品", "视觉作品", "自动化"))
)
if not files:
    print("未找到需要压缩的图片文件")
    raise SystemExit(0)

total_before = total_after = 0

for src in files:
    backup = BACKUP / src.name
    before = src.stat().st_size
    total_before += before

    # 原图备份（只备份一次）
    if not backup.exists():
        src.replace(backup)
    else:
        src.unlink(missing_ok=True)

    # 压缩
    with Image.open(backup) as im:
        im = ImageOps.exif_transpose(im)  # 修正手机照片方向
        im = im.convert("RGB")
        w, h = im.size
        if max(w, h) > MAX_DIM:
            scale = MAX_DIM / max(w, h)
            im = im.resize((max(1, int(w * scale)), max(1, int(h * scale))), Image.LANCZOS)
        im.save(src, "JPEG", quality=QUALITY, optimize=True, progressive=True)

    after = src.stat().st_size
    total_after += after
    ratio = before / after if after else 0
    print(f"{src.name}: {fmt(before)} -> {fmt(after)}  (缩小 {ratio:.1f}x)")

print("-" * 40)
print(f"合计: {fmt(total_before)} -> {fmt(total_after)}  (缩小 {total_before / max(total_after, 1):.1f}x)")
print(f"原图已备份至: {BACKUP}")
