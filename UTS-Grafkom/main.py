"""
UTS Grafika Komputer 2026
Animasi 2D: "Perkemahan di Pegunungan"

Materi:
a. Sistem koordinat 2D, titik, garis, dan piksel
b. Algoritma garis DDA dan Bresenham
c. Midpoint Circle dan poligon
d. Transformasi 2D dengan matriks 3x3: translasi, rotasi, scaling, refleksi
e. Animasi, FPS, timeline, dan pergerakan objek
g. Layering dan Z-order

Kontrol:
SPASI  : Pause / lanjut
PANAH ATAS : Tambah FPS
PANAH BAWAH : Kurangi FPS
ESC    : Keluar
"""

import math
import sys
import pygame

WIDTH, HEIGHT = 800, 500
FPS = 60
GROUND_Y = 350


# ============================================================
# 1. TRANSFORMASI GEOMETRI 2D (MATRIKS HOMOGEN 3x3)
# ============================================================

def mat_mul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(3))
             for j in range(3)] for i in range(3)]


def translation(tx, ty):
    return [[1, 0, tx], [0, 1, ty], [0, 0, 1]]


def rotation(deg):
    a = math.radians(deg)
    c, s = math.cos(a), math.sin(a)
    return [[c, -s, 0], [s, c, 0], [0, 0, 1]]


def scaling(sx, sy):
    return [[sx, 0, 0], [0, sy, 0], [0, 0, 1]]


def reflection_horizontal(y0):
    m = translation(0, -y0)
    m = mat_mul(scaling(1, -1), m)
    return mat_mul(translation(0, y0), m)


def apply(m, points):
    return [(m[0][0] * x + m[0][1] * y + m[0][2],
             m[1][0] * x + m[1][1] * y + m[1][2])
            for x, y in points]


# ============================================================
# 2. ALGORITMA RASTER: PIXEL, DDA, BRESENHAM, MIDPOINT
# ============================================================

def put_pixel(surf, x, y, color, thick=1):
    x, y = int(round(x)), int(round(y))
    w, h = surf.get_size()
    for dx in range(thick):
        for dy in range(thick):
            px, py = x + dx, y + dy
            if 0 <= px < w and 0 <= py < h:
                surf.set_at((px, py), color)


def line_dda(surf, p1, p2, color, thick=1):
    x1, y1 = p1
    x2, y2 = p2
    dx, dy = x2 - x1, y2 - y1
    steps = int(max(abs(dx), abs(dy)))
    if steps == 0:
        put_pixel(surf, x1, y1, color, thick)
        return
    x_inc, y_inc = dx / steps, dy / steps
    x, y = x1, y1
    for _ in range(steps + 1):
        put_pixel(surf, x, y, color, thick)
        x += x_inc
        y += y_inc


def line_bresenham(surf, p1, p2, color, thick=1):
    x1, y1 = int(round(p1[0])), int(round(p1[1]))
    x2, y2 = int(round(p2[0])), int(round(p2[1]))
    dx, dy = abs(x2 - x1), abs(y2 - y1)
    sx = 1 if x1 < x2 else -1
    sy = 1 if y1 < y2 else -1
    err = dx - dy
    while True:
        put_pixel(surf, x1, y1, color, thick)
        if x1 == x2 and y1 == y2:
            break
        e2 = 2 * err
        if e2 > -dy:
            err -= dy
            x1 += sx
        if e2 < dx:
            err += dx
            y1 += sy


def circle_midpoint(surf, cx, cy, r, color, filled=True):
    cx, cy, r = int(round(cx)), int(round(cy)), int(round(r))
    x, y = 0, r
    p = 1 - r
    while x <= y:
        if filled:
            for yy, half in ((cy + y, x), (cy - y, x),
                             (cy + x, y), (cy - x, y)):
                pygame.draw.line(surf, color,
                                 (cx - half, yy), (cx + half, yy))
        else:
            for px, py in ((x, y), (y, x), (-x, y), (-y, x),
                           (x, -y), (y, -x), (-x, -y), (-y, -x)):
                put_pixel(surf, cx + px, cy + py, color)
        x += 1
        if p < 0:
            p += 2 * x + 1
        else:
            y -= 1
            p += 2 * (x - y) + 1


def draw_polygon(surf, pts, fill_color, outline_color=None, thick=1):
    ipts = [(int(round(x)), int(round(y))) for x, y in pts]
    pygame.draw.polygon(surf, fill_color, ipts)
    if outline_color:
        for i in range(len(pts)):
            line_bresenham(surf, pts[i], pts[(i + 1) % len(pts)],
                           outline_color, thick)


# ============================================================
# 3. OBJEK GEOMETRI DALAM KOORDINAT LOKAL
# ============================================================

MOUNTAINS = [
    [(-30, 350), (125, 105), (285, 350)],
    [(150, 350), (365, 75), (585, 350)],
    [(440, 350), (650, 125), (850, 350)]
]

TENT_BODY = [(-78, 35), (0, -55), (78, 35)]
TENT_DOOR = [(-20, 35), (0, -5), (20, 35)]
TREE_TOP = [(0, -65), (-35, -5), (-18, -5),
            (-48, 35), (48, 35), (18, -5), (35, -5)]


# ============================================================
# 4. STATE ANIMASI
# ============================================================

class World:
    def __init__(self):
        self.t = 0.0
        self.paused = False
        self.clouds = [
            {"x": 80.0, "y": 75.0, "speed": 17.0, "scale": 1.0},
            {"x": 410.0, "y": 115.0, "speed": 12.0, "scale": 0.75},
            {"x": 680.0, "y": 55.0, "speed": 20.0, "scale": 0.9}
        ]
        self.smoke_x = 405.0
        self.smoke_y = 270.0
        self.fire_phase = 0.0
        self.stars = [
            (55, 42), (150, 70), (250, 35), (350, 62),
            (475, 38), (575, 75), (690, 32), (755, 95),
            (95, 150), (530, 130), (735, 185)
        ]
        self.moon_x = 670.0

    def update(self, dt):
        if self.paused:
            return
        self.t += dt
        for cloud in self.clouds:
            cloud["x"] += cloud["speed"] * dt
            if cloud["x"] > WIDTH + 90:
                cloud["x"] = -90
        self.smoke_y -= 17 * dt
        self.smoke_x += 8 * dt
        if self.smoke_y < 205:
            self.smoke_y = 270
            self.smoke_x = 405
        self.fire_phase += dt * 9


# ============================================================
# 5. FUNGSI MENGGAMBAR LATAR
# ============================================================

def make_sky():
    sky = pygame.Surface((WIDTH, HEIGHT))
    # Langit senja malam: gradasi dari ungu ke biru gelap
    for y in range(HEIGHT):
        k = y / HEIGHT
        color = (int(32 - 12 * k),
                 int(45 - 20 * k),
                 int(92 - 25 * k))
        pygame.draw.line(sky, color, (0, y), (WIDTH, y))
    return sky


def draw_stars(screen, w):
    for i, (x, y) in enumerate(w.stars):
        pulse = 1.0 + 0.35 * math.sin(w.t * 2.5 + i)
        r = max(1, int(2 * pulse))
        circle_midpoint(screen, x, y, r, (255, 245, 190))


def draw_moon(screen, w):
    # Bulan memakai Midpoint Circle dan sedikit perubahan posisi
    x = w.moon_x + 5 * math.sin(w.t * 0.25)
    circle_midpoint(screen, x, 90, 27, (255, 238, 170))
    circle_midpoint(screen, x + 11, 82, 24, (32, 42, 82))


def draw_clouds(screen, w):
    for c in w.clouds:
        m = mat_mul(translation(c["x"], c["y"]),
                    scaling(c["scale"], c["scale"]))
        for dx, dy, r in [(-25, 0, 17), (0, -12, 23), (25, 0, 17)]:
            (x, y), = apply(m, [(dx, dy)])
            circle_midpoint(screen, x, y, r * c["scale"],
                            (105, 112, 135))


def draw_mountains(screen, w):
    colors = [(78, 91, 125), (62, 75, 110), (83, 94, 125)]
    for poly, color in zip(MOUNTAINS, colors):
        draw_polygon(screen, poly, color, (40, 50, 78), 2)
    # Salju pada puncak gunung
    snow = [
        [(125, 105), (103, 140), (125, 132), (143, 145)],
        [(365, 75), (333, 120), (365, 108), (390, 125)],
        [(650, 125), (625, 160), (650, 151), (671, 164)]
    ]
    for poly in snow:
        draw_polygon(screen, poly, (210, 220, 230))


def draw_ground(screen, w):
    pygame.draw.rect(screen, (38, 67, 57),
                     (0, GROUND_Y, WIDTH, HEIGHT - GROUND_Y))
    # kontur tanah
    line_bresenham(screen, (0, GROUND_Y), (WIDTH, GROUND_Y),
                   (25, 48, 43), 3)
    # garis rumput kecil
    for x in range(10, WIDTH, 35):
        y = GROUND_Y + 18 + (x % 4) * 5
        line_dda(screen, (x, y), (x - 5, y - 8), (75, 112, 68), 2)
        line_dda(screen, (x, y), (x + 5, y - 7), (75, 112, 68), 2)


# ============================================================
# 6. OBJEK PERKEMAHAN
# ============================================================

def draw_tent(screen, w):
    # Tenda bergerak sedikit bergoyang dengan rotasi kecil
    sway = 1.5 * math.sin(w.t * 1.8)
    m = mat_mul(translation(400, 355), rotation(sway))
    draw_polygon(screen, apply(m, TENT_BODY),
                 (190, 92, 55), (65, 42, 35), 3)
    draw_polygon(screen, apply(m, TENT_DOOR),
                 (65, 45, 40), (45, 35, 30), 2)
    # garis penyangga tenda dengan Bresenham
    a, b = apply(m, [(-78, 35), (0, -55)])
    line_bresenham(screen, a, b, (230, 185, 130), 2)
    a, b = apply(m, [(78, 35), (0, -55)])
    line_bresenham(screen, a, b, (230, 185, 130), 2)


def draw_tree(screen, x, y, scale=1.0):
    m = mat_mul(translation(x, y), scaling(scale, scale))
    # batang
    trunk = apply(m, [(-7, 0), (-7, -48), (7, -48), (7, 0)])
    draw_polygon(screen, trunk, (95, 62, 42), (55, 42, 35))
    # daun berbentuk poligon
    draw_polygon(screen, apply(m, TREE_TOP),
                 (28, 91, 65), (20, 65, 48), 2)


def draw_campfire(screen, w):
    # Api terdiri dari beberapa poligon yang berubah ukuran
    pulse = 1.0 + 0.12 * math.sin(w.fire_phase)
    m = mat_mul(translation(400, 420), scaling(pulse, pulse))
    flame_outer = [(-18, 0), (-12, -28), (0, -48),
                   (7, -24), (18, 0)]
    flame_inner = [(-9, 0), (-4, -20), (4, -34),
                   (12, -12), (10, 0)]
    draw_polygon(screen, apply(m, flame_outer),
                 (235, 93, 30), (125, 55, 25), 2)
    draw_polygon(screen, apply(m, flame_inner), (255, 190, 45))
    # kayu api
    line_bresenham(screen, (377, 422), (421, 435), (92, 48, 28), 7)
    line_bresenham(screen, (380, 435), (419, 421), (115, 60, 30), 7)


def draw_smoke(screen, w):
    # Asap bergerak naik dan membesar (translasi + scaling)
    for i in range(3):
        scale = 0.65 + i * 0.16
        x = w.smoke_x + i * 7
        y = w.smoke_y - i * 10
        circle_midpoint(screen, x, y, 9 * scale, (125, 130, 145))


def draw_lantern(screen, w):
    # Lentera tergantung, berayun dengan rotasi
    m = mat_mul(translation(545, 335),
                mat_mul(rotation(8 * math.sin(w.t * 2)),
                        scaling(1.0, 1.0)))
    draw_polygon(screen, apply(m, [(-12, -12), (12, -12),
                                   (9, 17), (-9, 17)]),
                 (65, 48, 38), (30, 25, 22), 2)
    circle_midpoint(screen, 545, 340, 5, (255, 205, 90))
    a, b = apply(m, [(0, -12), (0, -28)])
    line_bresenham(screen, a, b, (45, 40, 35), 2)


def draw_camp_sign(screen, w):
    draw_polygon(screen, [(65, 370), (72, 370), (72, 455), (65, 455)],
                 (105, 69, 42))
    draw_polygon(screen, [(28, 380), (112, 380), (112, 410), (28, 410)],
                 (150, 92, 48), (75, 48, 30), 2)
    # tulisan sederhana
    font = pygame.font.SysFont(None, 18)
    label = font.render("CAMP", True, (255, 235, 190))
    screen.blit(label, (47, 388))


# ============================================================
# 7. HUD DAN PROGRAM UTAMA
# ============================================================

def draw_hud(screen, clock, fps_target, paused):
    font = pygame.font.SysFont(None, 21)
    status = "PAUSE" if paused else "BERJALAN"
    txt = (f"Perkemahan Pegunungan | FPS target: {fps_target} | "
           f"FPS aktual: {clock.get_fps():.0f} | {status} | "
           "[SPASI] Pause [UP/DOWN] FPS [ESC] Keluar")
    # latar HUD agar tulisan terbaca
    pygame.draw.rect(screen, (20, 28, 45), (0, 0, WIDTH, 27))
    screen.blit(font.render(txt, True, (255, 255, 255)), (9, 6))


def main():
    global FPS
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption(
        "UTS Grafika Komputer - Perkemahan di Pegunungan")
    clock = pygame.time.Clock()
    world = World()
    sky = make_sky()

    # Z-ORDER: objek dengan angka kecil digambar lebih dahulu
    layers = [
        (0, lambda s, w: s.blit(sky, (0, 0))),
        (1, draw_stars),
        (2, draw_moon),
        (3, draw_clouds),
        (4, draw_mountains),
        (5, draw_ground),
        (6, lambda s, w: draw_tree(s, 120, 405, 1.05)),
        (7, lambda s, w: draw_tree(s, 700, 410, 0.9)),
        (8, draw_camp_sign),
        (9, draw_tent),
        (10, draw_smoke),
        (11, draw_campfire),
        (12, draw_lantern)
    ]
    layers.sort(key=lambda item: item[0])

    running = True
    while running:
        dt = clock.tick(FPS) / 1000.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_SPACE:
                    world.paused = not world.paused
                elif event.key == pygame.K_UP:
                    FPS = min(120, FPS + 10)
                elif event.key == pygame.K_DOWN:
                    FPS = max(10, FPS - 10)

        world.update(dt)

        for _, draw_function in layers:
            draw_function(screen, world)

        draw_hud(screen, clock, FPS, world.paused)
        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
