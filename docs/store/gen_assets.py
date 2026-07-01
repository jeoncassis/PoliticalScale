"""
PoliticalScale Play Store 자산 생성
- icon-512.png : 512x512
- feature-1024x500.png : 1024x500 알파 없음
"""
from PIL import Image, ImageDraw, ImageFont
import os

OUT = os.path.dirname(os.path.abspath(__file__))

LEFT_BLUE  = (21, 101, 192)   # #1565C0
RIGHT_RED  = (198, 40, 40)    # #C62828
WHITE      = (255, 255, 255)

# ── 공통: 저울 아이콘 그리기 ─────────────────────────────────────────────
def draw_scale(draw, cx, cy, size):
    """
    cx,cy = 중심, size = 기준 단위(108dp 기준)
    """
    s = size / 108

    def p(x, y):   # 좌표 변환
        return (int(cx + (x - 54) * s), int(cy + (y - 54) * s))

    def rect(x1, y1, x2, y2, color=WHITE):
        draw.rectangle([p(x1, y1), p(x2, y2)], fill=color)

    # 저울대 (세로)
    rect(53, 28, 55, 78)
    # 저울대 (가로)
    rect(30, 32, 78, 36)

    # 좌측 접시
    pts_l = [p(22,40), p(40,40), p(34,54), p(24,54)]
    draw.polygon(pts_l, outline=WHITE, fill=None)
    draw.line([p(22,40), p(40,40)], fill=WHITE, width=max(1, int(3*s)))
    draw.line([p(40,40), p(34,54)], fill=WHITE, width=max(1, int(3*s)))
    draw.line([p(34,54), p(24,54)], fill=WHITE, width=max(1, int(3*s)))
    draw.line([p(24,54), p(22,40)], fill=WHITE, width=max(1, int(3*s)))

    # 우측 접시
    pts_r = [p(68,40), p(86,40), p(80,54), p(70,54)]
    draw.polygon(pts_r, outline=WHITE, fill=None)
    draw.line([p(68,40), p(86,40)], fill=WHITE, width=max(1, int(3*s)))
    draw.line([p(86,40), p(80,54)], fill=WHITE, width=max(1, int(3*s)))
    draw.line([p(80,54), p(70,54)], fill=WHITE, width=max(1, int(3*s)))
    draw.line([p(70,54), p(68,40)], fill=WHITE, width=max(1, int(3*s)))

    # 받침
    rect(40, 78, 68, 82)
    rect(44, 82, 64, 86)


# ── 1. 아이콘 512x512 ────────────────────────────────────────────────────
def make_icon():
    img = Image.new("RGBA", (512, 512))
    draw = ImageDraw.Draw(img)
    # 배경: 좌 파랑 / 우 빨강
    draw.rectangle([0, 0, 255, 511], fill=LEFT_BLUE)
    draw.rectangle([256, 0, 511, 511], fill=RIGHT_RED)
    # 저울
    draw_scale(draw, 256, 256, 360)
    path = os.path.join(OUT, "icon-512.png")
    img.save(path, "PNG")
    w, h = img.size
    print(f"icon-512.png saved  {w}x{h}")
    assert w == 512 and h == 512, "아이콘 치수 오류"


# ── 2. 피처 그래픽 1024x500 (알파 없음) ─────────────────────────────────
def make_feature():
    img = Image.new("RGB", (1024, 500))
    draw = ImageDraw.Draw(img)
    # 좌 파랑 / 우 빨강
    draw.rectangle([0, 0, 511, 499], fill=LEFT_BLUE)
    draw.rectangle([512, 0, 1023, 499], fill=RIGHT_RED)
    # 저울 중앙
    draw_scale(draw, 512, 250, 320)
    # 앱 이름 텍스트 (폰트 없으면 기본 폰트 사용)
    try:
        font_lg = ImageFont.truetype("C:/Windows/Fonts/malgun.ttf", 52)
        font_sm = ImageFont.truetype("C:/Windows/Fonts/malgun.ttf", 28)
    except Exception:
        font_lg = ImageFont.load_default()
        font_sm = font_lg

    # 좌측 레이블
    draw.text((100, 380), "진보", font=font_lg, fill=WHITE, anchor="mm")
    draw.text((100, 430), "한겨레 · 경향신문", font=font_sm, fill=(200,220,255), anchor="mm")

    # 우측 레이블
    draw.text((924, 380), "보수", font=font_lg, fill=WHITE, anchor="mm")
    draw.text((924, 430), "조선 · 동아", font=font_sm, fill=(255,200,200), anchor="mm")

    # 중앙 앱명
    draw.text((512, 60), "정치저울", font=font_lg, fill=WHITE, anchor="mm")
    draw.text((512, 115), "좌우 언론을 한눈에", font=font_sm, fill=(220,220,220), anchor="mm")

    path = os.path.join(OUT, "feature-1024x500.png")
    img.save(path, "PNG")
    w, h = img.size
    print(f"feature-1024x500.png saved  {w}x{h}")
    assert w == 1024 and h == 500, "피처 치수 오류"
    # 알파 채널 없는지 확인
    assert img.mode == "RGB", f"알파 채널 있음: mode={img.mode}"


if __name__ == "__main__":
    make_icon()
    make_feature()
    print("모든 자산 생성 완료")
