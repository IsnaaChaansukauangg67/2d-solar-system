
import pygame
import math
import sys
import random

pygame.init()

# =====================================================
# 1. KONFIGURASI LAYAR
# =====================================================

WIDTH = 1100
HEIGHT = 700

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Sistem Tata Surya 2D - Grafika Komputer")

clock = pygame.time.Clock()

FPS = 60

font = pygame.font.SysFont("Arial", 16, bold=True)
title_font = pygame.font.SysFont("Arial", 34, bold=True)

BLACK = (5, 5, 20)
WHITE = (255, 255, 255)
YELLOW = (255, 230, 0)
GRAY = (70, 70, 85)

center_x = WIDTH // 2
center_y = HEIGHT // 2 + 20

# =====================================================
# 2. DATA PLANET
# =====================================================

# Nama, Radius Orbit, Radius Planet, Warna, Kecepatan

planets = [
    ["Merkurius", 50, 6, (160, 160, 160), 0.90],
    ["Venus", 80, 10, (200, 140, 80), 0.65],
    ["Bumi", 115, 11, (70, 140, 255), 0.50],
    ["Mars", 150, 8, (220, 80, 40), 0.40],
    ["Jupiter", 200, 22, (210, 180, 140), 0.25],
    ["Saturnus", 250, 19, (220, 190, 130), 0.20],
    ["Uranus", 290, 15, (100, 200, 255), 0.15],
    ["Neptunus", 330, 15, (50, 80, 255), 0.12]
]

angles = [
    random.uniform(0, 2 * math.pi)
    for _ in planets
]

# =====================================================
# 3. BINTANG LATAR
# =====================================================

stars = []

for _ in range(250):
    stars.append((
        random.randint(0, WIDTH),
        random.randint(0, HEIGHT),
        random.randint(1, 2)
    ))

# =====================================================
# 4. TRANSFORMASI MATRIKS 3x3
# =====================================================

def multiply_matrix(A, B):
    """Perkalian dua matriks 3x3."""

    result = [
        [0, 0, 0],
        [0, 0, 0],
        [0, 0, 0]
    ]

    for i in range(3):
        for j in range(3):
            for k in range(3):
                result[i][j] += A[i][k] * B[k][j]

    return result


def apply_matrix(matrix, point):
    """Menerapkan matriks pada titik 2D."""

    x, y = point

    new_x = (
        matrix[0][0] * x +
        matrix[0][1] * y +
        matrix[0][2]
    )

    new_y = (
        matrix[1][0] * x +
        matrix[1][1] * y +
        matrix[1][2]
    )

    return (round(new_x), round(new_y))


def translation(tx, ty):
    """Matriks translasi."""

    return [
        [1, 0, tx],
        [0, 1, ty],
        [0, 0, 1]
    ]


def rotation(angle):
    """Matriks rotasi."""

    rad = math.radians(angle)

    return [
        [math.cos(rad), -math.sin(rad), 0],
        [math.sin(rad), math.cos(rad), 0],
        [0, 0, 1]
    ]


def scaling(sx, sy):
    """Matriks scaling."""

    return [
        [sx, 0, 0],
        [0, sy, 0],
        [0, 0, 1]
    ]


def reflection():
    """Refleksi terhadap sumbu Y."""

    return [
        [-1, 0, 0],
        [0, 1, 0],
        [0, 0, 1]
    ]


# =====================================================
# 5. ALGORITMA GARIS DDA
# =====================================================

def draw_dda(surface, color, x1, y1, x2, y2):
    """Menggambar garis menggunakan algoritma DDA."""

    dx = x2 - x1
    dy = y2 - y1

    steps = int(max(abs(dx), abs(dy)))

    if steps == 0:
        surface.set_at((int(x1), int(y1)), color)
        return

    x_increment = dx / steps
    y_increment = dy / steps

    x = x1
    y = y1

    for _ in range(steps + 1):

        px = round(x)
        py = round(y)

        if 0 <= px < WIDTH and 0 <= py < HEIGHT:
            surface.set_at((px, py), color)

        x += x_increment
        y += y_increment


# =====================================================
# 6. ALGORITMA GARIS BRESENHAM
# =====================================================

def draw_bresenham(surface, color, x1, y1, x2, y2):
    """Menggambar garis menggunakan Bresenham."""

    x1 = int(x1)
    y1 = int(y1)
    x2 = int(x2)
    y2 = int(y2)

    dx = abs(x2 - x1)
    dy = abs(y2 - y1)

    sx = 1 if x1 < x2 else -1
    sy = 1 if y1 < y2 else -1

    error = dx - dy

    while True:

        if 0 <= x1 < WIDTH and 0 <= y1 < HEIGHT:
            surface.set_at((x1, y1), color)

        if x1 == x2 and y1 == y2:
            break

        e2 = 2 * error

        if e2 > -dy:
            error -= dy
            x1 += sx

        if e2 < dx:
            error += dx
            y1 += sy


# =====================================================
# 7. ALGORITMA MIDPOINT CIRCLE
# =====================================================

def draw_midpoint_circle(surface, color, xc, yc, radius):
    """Menggambar lingkaran dengan algoritma Midpoint Circle."""

    x = 0
    y = radius
    p = 1 - radius

    while x <= y:

        points = [
            (xc + x, yc + y),
            (xc - x, yc + y),
            (xc + x, yc - y),
            (xc - x, yc - y),
            (xc + y, yc + x),
            (xc - y, yc + x),
            (xc + y, yc - x),
            (xc - y, yc - x)
        ]

        for px, py in points:

            if 0 <= px < WIDTH and 0 <= py < HEIGHT:
                surface.set_at((px, py), color)

        x += 1

        if p < 0:
            p += 2 * x + 1

        else:
            y -= 1
            p += 2 * (x - y) + 1


# =====================================================
# 8. ALGORITMA POLIGON
# =====================================================

def draw_polygon_bresenham(surface, color, points):
    """Menggambar poligon menggunakan garis Bresenham."""

    total = len(points)

    for i in range(total):

        x1, y1 = points[i]
        x2, y2 = points[(i + 1) % total]

        draw_bresenham(
            surface,
            color,
            x1, y1,
            x2, y2
        )


# =====================================================
# 9. FUNGSI TEKS
# =====================================================

def draw_text(text, x, y, color=WHITE, selected_font=font):

    label = selected_font.render(text, True, color)

    screen.blit(label, (x, y))


# =====================================================
# 10. FUNGSI CAHAYA
# =====================================================

def draw_glow(surface, color, position, radius):

    glow_surface = pygame.Surface(
        (radius * 4, radius * 4),
        pygame.SRCALPHA
    )

    pygame.draw.circle(
        glow_surface,
        (*color, 25),
        (radius * 2, radius * 2),
        radius * 2
    )

    pygame.draw.circle(
        glow_surface,
        (*color, 45),
        (radius * 2, radius * 2),
        radius
    )

    surface.blit(
        glow_surface,
        (
            position[0] - radius * 2,
            position[1] - radius * 2
        )
    )


# =====================================================
# 11. FUNGSI GAMBAR PLANET
# =====================================================

def draw_planet(name, x, y, radius, color):

    # Efek cahaya
    draw_glow(
        screen,
        color,
        (x, y),
        radius + 5
    )

    # Lingkaran planet
    pygame.draw.circle(
        screen,
        color,
        (x, y),
        radius
    )

    # Garis luar Midpoint Circle
    draw_midpoint_circle(
        screen,
        WHITE,
        x,
        y,
        radius
    )

    # Cincin Saturnus
    if name == "Saturnus":

        pygame.draw.ellipse(
            screen,
            (220, 200, 150),
            (x - 32, y - 9, 64, 18),
            3
        )

        draw_bresenham(
            screen,
            (240, 220, 170),
            x - 32, y,
            x + 32, y
        )

    # Nama planet
    draw_text(
        name,
        x - radius,
        y + radius + 5
    )


# =====================================================
# 12. FUNGSI ANIMASI KOMET
# =====================================================

def draw_comet(time):

    # Posisi komet berdasarkan timeline
    comet_x = center_x + 340 * math.cos(time * 0.4)
    comet_y = center_y + 180 * math.sin(time * 0.4)

    # Bentuk dasar komet (poligon)
    comet_points = [
        (0, -9),
        (18, 0),
        (0, 9),
        (-12, 0)
    ]

    # Matriks scaling
    S = scaling(1.3, 1.3)

    # Matriks refleksi
    F = reflection()

    # Matriks rotasi
    R = rotation(35)

    # Matriks translasi
    T = translation(comet_x, comet_y)

    # Gabungan transformasi:
    # Translasi x Rotasi x Refleksi x Scaling

    M = multiply_matrix(
        T,
        multiply_matrix(
            R,
            multiply_matrix(F, S)
        )
    )

    # Transformasi setiap titik poligon
    transformed_points = [
        apply_matrix(M, point)
        for point in comet_points
    ]

    # Ekor komet menggunakan DDA
    draw_dda(
        screen,
        (100, 180, 255),
        int(comet_x - 15),
        int(comet_y),
        int(comet_x - 75),
        int(comet_y + 25)
    )

    draw_dda(
        screen,
        (150, 200, 255),
        int(comet_x - 15),
        int(comet_y),
        int(comet_x - 65),
        int(comet_y - 25)
    )

    # Gambar poligon komet menggunakan Bresenham
    draw_polygon_bresenham(
        screen,
        (255, 150, 50),
        transformed_points
    )

    # Isi bagian tengah komet
    pygame.draw.circle(
        screen,
        (255, 180, 70),
        (int(comet_x), int(comet_y)),
        5
    )


# =====================================================
# 13. LOOP UTAMA
# =====================================================

running = True

start_time = pygame.time.get_ticks()

print("PROGRAM DIMULAI")
print("Versi Pygame:", pygame.version.ver)
print("Resolusi:", WIDTH, "x", HEIGHT)

while running:

    # FPS
    clock.tick(FPS)

    # TIMELINE
    current_time = (pygame.time.get_ticks() - start_time) / 1000

    # EVENT
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

    # =================================================
    # LAYER 1 - BACKGROUND
    # =================================================

    screen.fill(BLACK)

    # =================================================
    # LAYER 2 - BINTANG
    # =================================================

    for star in stars:

        pygame.draw.circle(
            screen,
            WHITE,
            (star[0], star[1]),
            star[2]
        )

    # =================================================
    # LAYER 3 - JUDUL
    # =================================================

    title = title_font.render(
        "SISTEM TATA SURYA 2D",
        True,
        WHITE
    )

    screen.blit(
        title,
        (WIDTH // 2 - title.get_width() // 2, 15)
    )

    # =================================================
    # LAYER 4 - ORBIT PLANET
    # =================================================

    for planet in planets:

        radius = planet[1]

        draw_midpoint_circle(
            screen,
            GRAY,
            center_x,
            center_y,
            radius
        )

    # =================================================
    # LAYER 5 - CAHAYA MATAHARI
    # =================================================

    draw_glow(
        screen,
        YELLOW,
        (center_x, center_y),
        45
    )

    # =================================================
    # LAYER 6 - MATAHARI
    # =================================================

    pygame.draw.circle(
        screen,
        YELLOW,
        (center_x, center_y),
        30
    )

    draw_midpoint_circle(
        screen,
        (255, 255, 150),
        center_x,
        center_y,
        30
    )

    draw_text(
        "MATAHARI",
        center_x - 35,
        center_y + 40
    )

    # =================================================
    # LAYER 7 - PLANET
    # =================================================

    for i, planet in enumerate(planets):

        nama, radius_orbit, planet_radius, color, speed = planet

        # ROTASI menggunakan matriks 3x3
        angle_degrees = math.degrees(angles[i])

        R = rotation(angle_degrees)

        # Titik awal planet
        initial_point = (radius_orbit, 0)

        # Rotasi
        rotated_point = apply_matrix(
            R,
            initial_point
        )

        # Translasi
        T = translation(center_x, center_y)

        final_point = apply_matrix(
            T,
            rotated_point
        )

        x, y = final_point

        # Gambar planet
        draw_planet(
            nama,
            x,
            y,
            planet_radius,
            color
        )

        # Update sudut orbit
        angles[i] += speed * 0.05

    # =================================================
    # LAYER 8 - KOMET
    # =================================================

    draw_comet(current_time)

    # =================================================
    # 14. INFORMASI FPS DAN TIMELINE
    # =================================================

    fps_value = int(clock.get_fps())

    draw_text(
        f"FPS: {fps_value}",
        20,
        HEIGHT - 70,
        (100, 255, 100)
    )

    draw_text(
        f"Timeline: {current_time:.1f} detik",
        20,
        HEIGHT - 45,
        WHITE
    )

    draw_text(
        "DDA | Bresenham | Midpoint Circle | Matriks 3x3",
        20,
        HEIGHT - 22,
        (150, 200, 255)
    )

    # UPDATE LAYAR
    pygame.display.flip()


# =====================================================
# 15. KELUAR PROGRAM
# =====================================================

pygame.quit()
sys.exit()
