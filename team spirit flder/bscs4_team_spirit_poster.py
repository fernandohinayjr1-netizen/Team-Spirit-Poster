from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
import math, os

# ---------------- PARAMETERS ----------------
COURSE_CODE = 'BSCS4'
SECTION = '4A'
SURNAME_FIRST = 'HinayFernnando'
TEAM_NAME = 'Quantum Coders'
SLOGAN = 'ONE TEAM. ONE SPIRIT.'

OUTPUT_DIR = '.'
OUTPUT_FILENAME = f"{COURSE_CODE}_{SECTION}_{SURNAME_FIRST}_Banner2.png"

WIDTH, HEIGHT = 1920, 1080  # wide banner size

PRIMARY = (16, 24, 82)       # indigo
SECONDARY = (14, 177, 201)   # cyan
ACCENT = (255, 200, 56)      # gold
TEXT_COLOR = (255, 255, 255)

MASCOT_PATH = 'coding.png'
EXTRA_IMAGE_PATH = 'extra.png'

FONT_FILES = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "C:/Windows/Fonts/arialbd.ttf",
    "C:/Windows/Fonts/arial.ttf",
]

# ---------------- HELPERS ----------------
def load_font(size):
    for path in FONT_FILES:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size=size)
            except:
                continue
    return ImageFont.load_default()

def radial_gradient(size, inner_color, outer_color):
    w,h = size
    img = Image.new("RGB", (w,h), outer_color)
    draw = ImageDraw.Draw(img)
    max_radius = math.sqrt((w/2)**2 + (h/2)**2)
    for r in range(int(max_radius),0,-4):
        alpha = r/max_radius
        r_color = (
            int(inner_color[0]*alpha + outer_color[0]*(1-alpha)),
            int(inner_color[1]*alpha + outer_color[1]*(1-alpha)),
            int(inner_color[2]*alpha + outer_color[2]*(1-alpha))
        )
        draw.ellipse((w/2-r,h/2-r,w/2+r,h/2+r), fill=r_color)
    return img

def add_text_with_glow(base, pos, text, font, fill, glow_color=(0,0,0), radius=12, anchor="mm"):
    x,y = pos
    glow = Image.new("RGBA", base.size, (0,0,0,0))
    gdraw = ImageDraw.Draw(glow)
    gdraw.text((x,y), text, font=font, fill=glow_color+(255,), anchor=anchor)
    glow = glow.filter(ImageFilter.GaussianBlur(radius))
    base.alpha_composite(glow)
    d = ImageDraw.Draw(base)
    d.text((x,y), text, font=font, fill=fill, anchor=anchor)

# ---------------- MAIN ----------------
def create_banner():
    # background
    bg = radial_gradient((WIDTH,HEIGHT), SECONDARY, PRIMARY).convert("RGBA")
    canvas = Image.new("RGBA", (WIDTH, HEIGHT))
    canvas.paste(bg,(0,0))

    draw = ImageDraw.Draw(canvas)

    # wave shapes
    wave = Image.new("RGBA", (WIDTH, HEIGHT), (0,0,0,0))
    wdraw = ImageDraw.Draw(wave)
    wdraw.polygon([
        (0, HEIGHT*0.7),
        (WIDTH*0.3, HEIGHT*0.6),
        (WIDTH*0.7, HEIGHT*0.9),
        (WIDTH, HEIGHT*0.8),
        (WIDTH, HEIGHT),
        (0, HEIGHT)
    ], fill=(ACCENT[0], ACCENT[1], ACCENT[2], 90))
    wdraw.polygon([
        (0, HEIGHT*0.3),
        (WIDTH*0.4, HEIGHT*0.2),
        (WIDTH*0.8, HEIGHT*0.4),
        (WIDTH, HEIGHT*0.35),
        (WIDTH, HEIGHT),
        (0, HEIGHT)
    ], fill=(SECONDARY[0], SECONDARY[1], SECONDARY[2], 100))
    canvas = Image.alpha_composite(canvas,wave)

    # mascot / extra on right
    if os.path.exists(MASCOT_PATH):
        mascot = Image.open(MASCOT_PATH).convert("RGBA")
        max_w = WIDTH//3
        scale = min(max_w/mascot.width, HEIGHT*0.7/mascot.height)
        mascot = mascot.resize((int(mascot.width*scale), int(mascot.height*scale)), Image.LANCZOS)
        mx = WIDTH - mascot.width - 80
        my = (HEIGHT - mascot.height)//2
        shadow = Image.new("RGBA", mascot.size, (0,0,0,180)).filter(ImageFilter.GaussianBlur(14))
        canvas.paste(shadow, (mx+20,my+20), shadow)
        canvas.paste(mascot, (mx,my), mascot)

    # main text (center-left)
    title_font = load_font(120)
    slogan_font = load_font(55)
    tx, ty = WIDTH//3, HEIGHT//2-80
    add_text_with_glow(canvas, (tx,ty), TEAM_NAME, title_font, TEXT_COLOR, glow_color=ACCENT, radius=18)
    add_text_with_glow(canvas, (tx,ty+130), SLOGAN, slogan_font, ACCENT, glow_color=(0,0,0), radius=8)

    # info bar (bottom)
    info_h = 100
    info = Image.new("RGBA", (WIDTH, info_h), (0,0,0,150))
    idraw = ImageDraw.Draw(info)
    info_font = load_font(28)
    text = f"{COURSE_CODE} • Section {SECTION} • {SURNAME_FIRST}"
    idraw.text((40, info_h//2), text, font=info_font, fill=TEXT_COLOR, anchor="lm")
    canvas.paste(info, (0, HEIGHT-info_h), info)

    # fake QR (bottom-right)
    qr = Image.new("RGBA", (140,140), (255,255,255,10))
    qd = ImageDraw.Draw(qr)
    qd.rectangle((10,10,60,60), fill=(255,255,255,220))
    qd.rectangle((70,10,120,60), fill=(255,255,255,220))
    qd.rectangle((10,70,60,120), fill=(255,255,255,220))
    canvas.paste(qr, (WIDTH-180, HEIGHT-info_h-120), qr)

    if not os.path.exists(OUTPUT_DIR): os.makedirs(OUTPUT_DIR)
    outpath = os.path.join(OUTPUT_DIR, OUTPUT_FILENAME)
    canvas.convert("RGB").save(outpath, quality=95)
    print(f"Banner saved to {outpath}")

if __name__ == "__main__":
    create_banner()
