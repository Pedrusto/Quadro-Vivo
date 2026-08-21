"""
Gerador de dataset sintético para treinar no Teachable Machine.
Cria imagens de símbolos desenhados (Check, X, Seta, Neutro) com variações
aleatórias de posição, tamanho, rotação e espessura de traço, simulando
desenhos feitos à mão num canvas.

Uso:
    python gerar_dataset.py

Saída:
    dataset/
        check/  check_00.png ... check_39.png
        x/      x_00.png ... x_39.png
        seta/   seta_00.png ... seta_39.png
        neutro/ neutro_00.png ... neutro_39.png
"""

import os
import random
import math
from PIL import Image, ImageDraw

# ----------------------------------------------------------------------
# Configurações gerais
# ----------------------------------------------------------------------
IMG_SIZE = 224          # mesma resolução recomendada para o canvas do app
BG_COLOR = "white"
STROKE_COLOR = "black"
N_PER_CLASS = 40        # quantidade de imagens por classe
OUTPUT_DIR = "dataset"

random.seed(42)


def new_canvas():
    img = Image.new("RGB", (IMG_SIZE, IMG_SIZE), BG_COLOR)
    return img, ImageDraw.Draw(img)


def random_center(margin=60):
    cx = random.randint(margin, IMG_SIZE - margin)
    cy = random.randint(margin, IMG_SIZE - margin)
    return cx, cy


def rotate_point(px, py, cx, cy, angle_deg):
    angle = math.radians(angle_deg)
    dx, dy = px - cx, py - cy
    rx = dx * math.cos(angle) - dy * math.sin(angle)
    ry = dx * math.sin(angle) + dy * math.cos(angle)
    return cx + rx, cy + ry


def draw_check(draw, cx, cy, scale, width, angle):
    # Dois segmentos: curto (descendo) + longo (subindo), formando um "check"
    p1 = (cx - 40 * scale, cy)
    p2 = (cx - 10 * scale, cy + 30 * scale)
    p3 = (cx + 45 * scale, cy - 35 * scale)
    pts = [rotate_point(x, y, cx, cy, angle) for x, y in (p1, p2, p3)]
    draw.line([pts[0], pts[1]], fill=STROKE_COLOR, width=width)
    draw.line([pts[1], pts[2]], fill=STROKE_COLOR, width=width)


def draw_x(draw, cx, cy, scale, width, angle):
    p1 = (cx - 40 * scale, cy - 40 * scale)
    p2 = (cx + 40 * scale, cy + 40 * scale)
    p3 = (cx - 40 * scale, cy + 40 * scale)
    p4 = (cx + 40 * scale, cy - 40 * scale)
    pts = [rotate_point(x, y, cx, cy, angle) for x, y in (p1, p2, p3, p4)]
    draw.line([pts[0], pts[1]], fill=STROKE_COLOR, width=width)
    draw.line([pts[2], pts[3]], fill=STROKE_COLOR, width=width)


def draw_seta(draw, cx, cy, scale, width, angle):
    # Seta apontando para a direita: haste + duas farpas
    tail = (cx - 45 * scale, cy)
    head = (cx + 45 * scale, cy)
    barb1 = (cx + 20 * scale, cy - 25 * scale)
    barb2 = (cx + 20 * scale, cy + 25 * scale)
    pts = [rotate_point(x, y, cx, cy, angle) for x, y in (tail, head, barb1, barb2)]
    draw.line([pts[0], pts[1]], fill=STROKE_COLOR, width=width)
    draw.line([pts[1], pts[2]], fill=STROKE_COLOR, width=width)
    draw.line([pts[1], pts[3]], fill=STROKE_COLOR, width=width)


def draw_neutro(draw, cx, cy, scale, width, angle):
    # Rabisco aleatório: várias pequenas linhas conectadas em direções soltas
    n_segments = random.randint(3, 6)
    x, y = cx + random.randint(-30, 30), cy + random.randint(-30, 30)
    for _ in range(n_segments):
        nx = x + random.randint(-35, 35)
        ny = y + random.randint(-35, 35)
        draw.line([(x, y), (nx, ny)], fill=STROKE_COLOR, width=width)
        x, y = nx, ny


DRAW_FUNCS = {
    "check": draw_check,
    "x": draw_x,
    "seta": draw_seta,
    "neutro": draw_neutro,
}


def generate_class(name, draw_func, n_images):
    out_dir = os.path.join(OUTPUT_DIR, name)
    os.makedirs(out_dir, exist_ok=True)
    for i in range(n_images):
        img, draw = new_canvas()
        cx, cy = random_center()
        scale = random.uniform(0.8, 1.3)
        width = random.randint(6, 14)
        angle = random.uniform(-25, 25)
        draw_func(draw, cx, cy, scale, width, angle)
        img.save(os.path.join(out_dir, f"{name}_{i:02d}.png"))
    print(f"[ok] {n_images} imagens geradas em {out_dir}/")


if __name__ == "__main__":
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    for class_name, func in DRAW_FUNCS.items():
        generate_class(class_name, func, N_PER_CLASS)
    print("\nPronto! Agora é só subir as pastas dataset/check, dataset/x, "
          "dataset/seta e dataset/neutro em cada classe correspondente no "
          "Teachable Machine (botão Upload).")
