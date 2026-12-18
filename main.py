
import pygame
import random
import math
import os
import sys

# ==========================================
# SUBJECT 777 — VERSION 2.0
# ==========================================

pygame.init()

pygame.display.set_caption("SUBJECT 777")

info = pygame.display.Info()
W, H = info.current_w, info.current_h

screen = pygame.display.set_mode((W, H), pygame.FULLSCREEN)
clock = pygame.time.Clock()

BLACK = (3, 3, 4)
WHITE = (245, 245, 245)
GRAY = (135, 135, 135)
RED = (220, 25, 35)

# ==========================================
# FONTS
# ==========================================

def get_font(size, bold=False):
    return pygame.font.SysFont("Arial", size, bold=bold)

font_small = get_font(max(13, int(H * 0.016)))
font_medium = get_font(max(17, int(H * 0.022)), True)
font_title = get_font(max(30, int(H * 0.047)), True)

# ==========================================
# LOAD MASK
# ==========================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MASK_PATH = os.path.join(BASE_DIR, "mask.jpg")

try:
    original_mask = pygame.image.load(MASK_PATH).convert()
except Exception as error:
    print("ОШИБКА: не удалось загрузить mask.jpg")
    print(error)
    pygame.quit()
    sys.exit()

def scale_image(image, max_width, max_height):
    iw, ih = image.get_size()
    ratio = min(max_width / iw, max_height / ih)

    new_size = (
        int(iw * ratio),
        int(ih * ratio)
    )

    return pygame.transform.smoothscale(image, new_size)

mask = scale_image(
    original_mask,
    int(W * 0.68),
    int(H * 0.68)
)

mask_rect = mask.get_rect(
    center=(W // 2, int(H * 0.43))
)

# ==========================================
# SCANLINES
# ==========================================

scanlines = pygame.Surface(
    (W, H),
    pygame.SRCALPHA
)

for y in range(0, H, 4):
    pygame.draw.line(
        scanlines,
        (0, 0, 0, 65),
        (0, y),
        (W, y)
    )

# ==========================================
# PASSWORD
# ==========================================

PASSWORD = "777"
entered_password = ""

message = "WAITING FOR ACCESS CODE"
message_until = 0

closing = False
closing_started = 0

panel_width = 300
panel_height = 130

panel = pygame.Rect(
    W - panel_width - 25,
    H - panel_height - 25,
    panel_width,
    panel_height
)

def check_password():
    global entered_password
    global message, message_until
    global closing, closing_started

    if entered_password == PASSWORD:
        message = "ACCESS GRANTED"
        closing = True
        closing_started = pygame.time.get_ticks()
    else:
        message = "ACCESS DENIED"
        message_until = pygame.time.get_ticks() + 1800
        entered_password = ""

# ==========================================
# TEXT
# ==========================================

def draw_text(value, used_font, color, x, y, anchor="topleft"):
    surface = used_font.render(value, True, color)
    rect = surface.get_rect()
    setattr(rect, anchor, (x, y))
    screen.blit(surface, rect)

# ==========================================
# GLITCH EFFECTS
# ==========================================

def draw_mask_glitch():
    screen.blit(mask, mask_rect)

    # Horizontal image displacement
    if random.random() < 0.18:
        for _ in range(random.randint(2, 6)):
            source_y = random.randint(0, mask.get_height() - 3)
            strip_height = random.randint(2, 12)

            strip_height = min(
                strip_height,
                mask.get_height() - source_y
            )

            strip = mask.subsurface(
                (
                    0,
                    source_y,
                    mask.get_width(),
                    strip_height
                )
            ).copy()

            shift = random.randint(-35, 35)

            screen.blit(
                strip,
                (
                    mask_rect.left + shift,
                    mask_rect.top + source_y
                )
            )

    # White noise flashes
    if random.random() < 0.035:
        for _ in range(random.randint(5, 15)):
            x = random.randint(0, W)
            y = random.randint(0, H)

            pygame.draw.rect(
                screen,
                WHITE,
                (
                    x,
                    y,
                    random.randint(1, 5),
                    random.randint(1, 3)
                )
            )

    # Horizontal interference
    if random.random() < 0.06:
        y = random.randint(0, H - 4)

        pygame.draw.rect(
            screen,
            (180, 180, 180),
            (0, y, W, random.randint(1, 4))
        )

# ==========================================
# INTERFACE
# ==========================================

def draw_interface(now):

    # Top header
    draw_text(
        "S U B J E C T   7 7 7",
        font_small,
        GRAY,
        28,
        22
    )

    draw_text(
        "SURVEILLANCE SYSTEM",
        font_small,
        GRAY,
        W - 28,
        22,
        "topright"
    )

    pygame.draw.line(
        screen,
        (65, 65, 65),
        (28, 52),
        (W - 28, 52),
        1
    )

    # Main Russian title
    draw_text(
        "ВАС ЗАМЕТИЛИ",
        font_title,
        WHITE,
        W // 2,
        int(H * 0.80),
        "center"
    )

    # English subtitle
    draw_text(
        "YOU HAVE BEEN DETECTED",
        font_medium,
        GRAY,
        W // 2,
        int(H * 0.86),
        "center"
    )

    # Bottom-left system information
    labels = [
        "TRACKING: ENABLED",
        "OPTICAL SENSOR: ACTIVE",
        "SIGNAL: LOCKED",
        "TARGET: DETECTED"
    ]

    for i, label in enumerate(labels):
        color = RED if i == 3 else GRAY

        draw_text(
            label,
            font_small,
            color,
            28,
            H - 105 + i * 22
        )

    # Live indicator
    pulse = 150 + int(70 * math.sin(now * 0.005))

    pygame.draw.circle(
        screen,
        (pulse, 20, 25),
        (W - 35, 85),
        5
    )

    draw_text(
        "LIVE",
        font_small,
        GRAY,
        W - 50,
        77,
        "topright"
    )

# ==========================================
# PASSWORD PANEL
# ==========================================

def draw_password_panel():

    pygame.draw.rect(
        screen,
        (12, 12, 13),
        panel,
        border_radius=5
    )

    pygame.draw.rect(
        screen,
        (110, 110, 110),
        panel,
        1,
        border_radius=5
    )

    draw_text(
        "SYSTEM ACCESS",
        font_medium,
        WHITE,
        panel.x + 14,
        panel.y + 10
    )

    draw_text(
        "ENTER ACCESS CODE",
        font_small,
        GRAY,
        panel.x + 14,
        panel.y + 42
    )

    input_box = pygame.Rect(
        panel.x + 14,
        panel.y + 66,
        panel.width - 28,
        27
    )

    pygame.draw.rect(
        screen,
        (28, 28, 29),
        input_box,
        border_radius=3
    )

    pygame.draw.rect(
        screen,
        (90, 90, 90),
        input_box,
        1,
        border_radius=3
    )

    shown = "*" * len(entered_password)

    draw_text(
        shown if shown else "_ _ _",
        font_medium,
        WHITE,
        input_box.x + 9,
        input_box.y + 2
    )

    status_color = RED if "DENIED" in message else GRAY

    draw_text(
        message,
        get_font(12),
        status_color,
        panel.x + 14,
        panel.y + 103
    )

# ==========================================
# MAIN LOOP
# ==========================================

running = True

while running:

    now = pygame.time.get_ticks()

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.KEYDOWN:

            # ESC intentionally does nothing

            if event.key == pygame.K_RETURN:
                if not closing:
                    check_password()

            elif event.key == pygame.K_BACKSPACE:
                entered_password = entered_password[:-1]

            elif (
                event.key == pygame.K_q
                and pygame.key.get_mods() & pygame.KMOD_CTRL
                and pygame.key.get_mods() & pygame.KMOD_SHIFT
            ):
                running = False

            elif (
                event.unicode.isdigit()
                and len(entered_password) < 8
                and not closing
            ):
                entered_password += event.unicode

    # ======================================
    # DRAW FRAME
    # ======================================

    screen.fill(BLACK)

    draw_mask_glitch()

    draw_interface(now)

    screen.blit(scanlines, (0, 0))

    draw_password_panel()

    # Reset temporary error message
    if message_until and now > message_until and not closing:
        message = "WAITING FOR ACCESS CODE"
        message_until = 0

    # Closing animation after correct password
    if closing:

        darkness = pygame.Surface(
            (W, H),
            pygame.SRCALPHA
        )

        darkness.fill((0, 0, 0, 150))
        screen.blit(darkness, (0, 0))

        draw_text(
            "ACCESS GRANTED",
            font_title,
            WHITE,
            W // 2,
            H // 2,
            "center"
        )

        if now - closing_started > 900:
            running = False

    pygame.display.flip()
    clock.tick(30)

pygame.quit()
sys.exit()
