
import pygame
import random
import math
import sys
import os

# =========================
# MASK PROJECT 1.0
# =========================

pygame.init()

pygame.display.set_caption("MASK PROJECT")

info = pygame.display.Info()
W, H = info.current_w, info.current_h

screen = pygame.display.set_mode((W, H), pygame.FULLSCREEN)
clock = pygame.time.Clock()

BLACK = (3, 3, 4)
WHITE = (240, 240, 240)
RED = (220, 25, 35)
GRAY = (115, 115, 115)

# ---------- MASK ----------

folder = os.path.dirname(os.path.abspath(__file__))
mask_path = os.path.join(folder, "mask.jpg")

try:
    original_mask = pygame.image.load(mask_path).convert()
except pygame.error:
    print("Не найден mask.jpg. Положи его рядом с main.py.")
    pygame.quit()
    sys.exit()

def fit_image(image, max_width, max_height):
    iw, ih = image.get_size()
    scale = min(max_width / iw, max_height / ih)
    return pygame.transform.smoothscale(
        image,
        (int(iw * scale), int(ih * scale))
    )

mask = fit_image(original_mask, int(W * 0.72), int(H * 0.70))
mask_rect = mask.get_rect(center=(W // 2, int(H * 0.46)))

# ---------- FONTS ----------

def font(size, bold=False):
    return pygame.font.SysFont("menlo", size, bold=bold)

small = font(max(12, int(H * 0.016)))
medium = font(max(16, int(H * 0.022)), True)
large = font(max(28, int(H * 0.045)), True)

def text(value, used_font, color, x, y, anchor="topleft"):
    surface = used_font.render(value, True, color)
    rect = surface.get_rect()
    setattr(rect, anchor, (x, y))
    screen.blit(surface, rect)

# ---------- PASSWORD ----------

password = ""
correct_password = "777"
status = "WAITING FOR ACCESS CODE"
status_timer = 0

closing = False
closing_time = 0

panel_width = 300
panel_height = 125

panel = pygame.Rect(
    W - panel_width - 25,
    H - panel_height - 25,
    panel_width,
    panel_height
)

def submit_password():
    global password, status, status_timer
    global closing, closing_time

    if password == correct_password:
        status = "ACCESS GRANTED"
        closing = True
        closing_time = pygame.time.get_ticks()
    else:
        status = "ACCESS DENIED"
        status_timer = pygame.time.get_ticks() + 1800
        password = ""

# ---------- SCANLINES ----------

scanlines = pygame.Surface((W, H), pygame.SRCALPHA)

for y in range(0, H, 4):
    pygame.draw.line(
        scanlines,
        (0, 0, 0, 65),
        (0, y),
        (W, y)
    )

# ---------- GLITCH ----------

def draw_glitch():
    screen.blit(mask, mask_rect)

    if random.random() < 0.16:
        for _ in range(random.randint(2, 7)):
            y = random.randint(mask_rect.top, mask_rect.bottom - 2)
            height = random.randint(2, 12)

            source_y = y - mask_rect.top
            height = min(height, mask.get_height() - source_y)

            strip = mask.subsurface(
                (0, source_y, mask.get_width(), height)
            ).copy()

            shift = random.randint(-30, 30)
            screen.blit(strip, (mask_rect.left + shift, y))

    if random.random() < 0.07:
        y = random.randint(0, H - 3)
        pygame.draw.rect(
            screen,
            WHITE,
            (0, y, W, random.randint(1, 3))
        )

    if random.random() < 0.035:
        screen.fill((15, 15, 15))

# ---------- INTERFACE ----------

def draw_interface(now):

    text(
        "M A S K   /   SURVEILLANCE SYSTEM",
        small,
        GRAY,
        28,
        22
    )

    pygame.draw.line(
        screen,
        (65, 65, 65),
        (28, 50),
        (W - 28, 50),
        1
    )

    text(
        "ВАС ЗАМЕТИЛИ",
        large,
        WHITE,
        W // 2,
        int(H * 0.85),
        "center"
    )

    text(
        "YOU HAVE BEEN DETECTED",
        small,
        GRAY,
        W // 2,
        int(H * 0.90),
        "midtop"
    )

    labels = [
        "TRACKING: ENABLED",
        "OPTICAL SENSOR: ACTIVE",
        "SIGNAL: LOCKED",
        "TARGET: DETECTED"
    ]

    for i, label in enumerate(labels):
        color = RED if i == 3 else GRAY
        text(label, small, color, 28, H - 105 + i * 21)

    pulse = 150 + int(70 * math.sin(now * 0.005))
    pygame.draw.circle(
        screen,
        (pulse, 20, 25),
        (W - 35, 28),
        5
    )

    text("LIVE", small, GRAY, W - 50, 20, "topright")

# ---------- PASSWORD PANEL ----------

def draw_panel():

    pygame.draw.rect(
        screen,
        (12, 12, 13),
        panel,
        border_radius=5
    )

    pygame.draw.rect(
        screen,
        (120, 120, 120),
        panel,
        1,
        border_radius=5
    )

    text(
        "SYSTEM ACCESS",
        medium,
        WHITE,
        panel.x + 13,
        panel.y + 10
    )

    text(
        "ENTER ACCESS CODE",
        small,
        GRAY,
        panel.x + 13,
        panel.y + 40
    )

    input_box = pygame.Rect(
        panel.x + 13,
        panel.y + 62,
        panel.width - 26,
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

    visible_password = "*" * len(password)

    text(
        visible_password or "_ _ _",
        medium,
        WHITE,
        input_box.x + 9,
        input_box.y + 3
    )

    status_color = RED if "DENIED" in status else GRAY

    text(
        status,
        font(max(10, int(H * 0.012))),
        status_color,
        panel.x + 13,
        panel.y + 99
    )

# ---------- MAIN LOOP ----------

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
                    submit_password()

            elif event.key == pygame.K_BACKSPACE:
                password = password[:-1]

            elif (
                event.key == pygame.K_q
                and pygame.key.get_mods() & pygame.KMOD_CTRL
                and pygame.key.get_mods() & pygame.KMOD_SHIFT
            ):
                running = False

            elif (
                event.unicode
                and event.unicode.isdigit()
                and not closing
                and len(password) < 8
            ):
                password += event.unicode

    # ---------- DRAW ----------

    screen.fill(BLACK)

    if random.random() < 0.025:
        y = random.randint(0, H - 4)
        pygame.draw.rect(
            screen,
            (12, 12, 13),
            (0, y, W, random.randint(1, 5))
        )

    draw_glitch()
    draw_interface(now)

    screen.blit(scanlines, (0, 0))

    draw_panel()

    if status_timer and now > status_timer and not closing:
        status = "WAITING FOR ACCESS CODE"
        status_timer = 0

    if closing:
        darkness = pygame.Surface((W, H), pygame.SRCALPHA)
        darkness.fill((0, 0, 0, 150))
        screen.blit(darkness, (0, 0))

        text(
            "ACCESS GRANTED",
            large,
            WHITE,
            W // 2,
            H // 2,
            "center"
        )

        if now - closing_time > 900:
            running = False

    pygame.display.flip()
    clock.tick(30)

pygame.quit()
sys.exit()
