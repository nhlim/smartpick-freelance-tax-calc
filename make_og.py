#!/usr/bin/env python3
"""OG 이미지(1200x630) 생성 — 프리랜서 3.3% 환급 계산기"""
from PIL import Image, ImageDraw, ImageFont
import random

W, H = 1200, 630
FONT = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf"


def f(size):
    return ImageFont.truetype(FONT, size)


def bold_text(d, xy, text, font, fill, anchor="la", sw=2):
    d.text(xy, text, font=font, fill=fill, anchor=anchor,
           stroke_width=sw, stroke_fill=fill)


img = Image.new("RGB", (W, H), "#0a3a33")
d = ImageDraw.Draw(img)

top, bot = (10, 58, 51), (19, 122, 103)
for y in range(H):
    t = y / (H - 1)
    c = tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3))
    d.line([(0, y), (W, y)], fill=c)

# 오른쪽 위 황금빛 글로우
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
for r in range(380, 0, -6):
    a = int(30 * (1 - r / 380))
    gd.ellipse([W - 140 - r, -180 - r, W - 140 + r, -180 + r], fill=(240, 180, 41, a))
img = Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB")
d = ImageDraw.Draw(img)

random.seed(7)
for _ in range(80):
    x, y = random.randint(0, W), random.randint(0, H)
    r = random.choice([1, 1, 2])
    d.ellipse([x, y, x + r, y + r], fill=(255, 255, 255, random.randint(18, 60)))

# 상단 배지
bx, by, bw, bh = 80, 58, 620, 56
d.rounded_rectangle([bx, by, bx + bw, by + bh], radius=28, fill=(255, 255, 255))
# 영수증 아이콘
ix, iy = bx + 26, by + 13
d.rectangle([ix + 3, iy, ix + 25, iy + 30], outline="#0f6b5c", width=3)
d.line([(ix + 10, iy + 9), (ix + 19, iy + 9)], fill="#0f6b5c", width=3)
d.line([(ix + 10, iy + 17), (ix + 19, iy + 17)], fill="#e0a020", width=3)
d.text((bx + 66, by + bh / 2), "2026년 귀속 · 국세청 경비율 기준", font=f(24),
       fill="#0f6b5c", anchor="lm")

# 제목
bold_text(d, (78, 146), "프리랜서 3.3% 환급 계산기", f(78), "#ffffff", sw=2)
d.text((80, 252), "떼인 3.3%, 5월에 얼마 돌려받을까?", font=f(37), fill="#c3e2d8")

# 하단 결과 카드
cx, cy, cw, ch = 80, 340, 1040, 172
overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
od = ImageDraw.Draw(overlay)
od.rounded_rectangle([cx, cy, cx + cw, cy + ch], radius=26, fill=(255, 255, 255, 28))
od.rounded_rectangle([cx, cy, cx + cw, cy + ch], radius=26, outline=(255, 255, 255, 62), width=2)
img = Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")
d = ImageDraw.Draw(img)

d.text((cx + 40, cy + 24), "예상 환급액 (예시 · 컴퓨터프로그래머 64.1%)", font=f(24), fill="#a8ccc1")
bold_text(d, (cx + 38, cy + 62), "455,180원", f(68), "#ffd97a", sw=1)
# 오른쪽 예시 설명
d.text((cx + 470, cy + 54), "연 수입 3,000만 원", font=f(28), fill="#e6f3ef")
d.text((cx + 470, cy + 92), "3.3% 원천징수 99만 원", font=f(28), fill="#cde5dd")
d.rounded_rectangle([cx + 470, cy + 128, cx + 726, cy + 162], radius=17, fill=(255, 227, 168))
d.text((cx + 486, cy + 135), "결정세액 53만 원", font=f(22), fill="#6b4a06")

# 하단 브랜드
d.text((80, 556), "스마트머니 절세노트  ·  smartmoneykr.tistory.com", font=f(23), fill="#8fbdb0")

img.save("/workspace/work/freelance-tax-calc/og.png", "PNG", optimize=True)
print("saved", img.size)
