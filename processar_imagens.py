#!/usr/bin/env python3
"""
Processa imagens em massa:
- Redimensiona para 1200x1200px
- Fundo branco (preserva proporção com padding)
- Suporta JPG, PNG, WEBP, BMP, TIFF

Uso:
  python processar_imagens.py                        # pasta atual
  python processar_imagens.py /caminho/das/imagens   # pasta específica
  python processar_imagens.py img1.jpg img2.png      # arquivos individuais
"""

import sys
import os
from pathlib import Path
from PIL import Image

OUTPUT_SIZE = (1200, 1200)
BACKGROUND_COLOR = (255, 255, 255)  # branco
SUPPORTED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".bmp", ".tiff", ".tif"}


def processar_imagem(caminho_entrada: Path, pasta_saida: Path) -> bool:
    try:
        with Image.open(caminho_entrada) as img:
            # Converte para RGBA para suportar transparência
            img = img.convert("RGBA")

            # Cria canvas branco 1200x1200
            canvas = Image.new("RGBA", OUTPUT_SIZE, (*BACKGROUND_COLOR, 255))

            # Calcula proporção para caber em 1200x1200 sem distorcer
            img.thumbnail(OUTPUT_SIZE, Image.LANCZOS)

            # Centraliza na canvas
            offset_x = (OUTPUT_SIZE[0] - img.width) // 2
            offset_y = (OUTPUT_SIZE[1] - img.height) // 2
            canvas.paste(img, (offset_x, offset_y), mask=img)

            # Converte para RGB (remove transparência, garante fundo branco)
            final = Image.new("RGB", OUTPUT_SIZE, BACKGROUND_COLOR)
            final.paste(canvas.convert("RGB"), mask=canvas.split()[3])

            # Salva como JPG de alta qualidade
            nome_saida = caminho_entrada.stem + ".jpg"
            caminho_saida = pasta_saida / nome_saida
            final.save(caminho_saida, "JPEG", quality=95, optimize=True)

            print(f"  ✓ {caminho_entrada.name} → {nome_saida} ({img.width}x{img.height} → 1200x1200)")
            return True

    except Exception as e:
        print(f"  ✗ ERRO em {caminho_entrada.name}: {e}")
        return False


def coletar_imagens(args: list[str]) -> list[Path]:
    imagens = []

    if not args:
        # Pasta atual
        pasta = Path(".")
        imagens = [f for f in pasta.iterdir()
                   if f.is_file() and f.suffix.lower() in SUPPORTED_EXTENSIONS]
    else:
        for arg in args:
            p = Path(arg)
            if p.is_dir():
                imagens += [f for f in p.iterdir()
                            if f.is_file() and f.suffix.lower() in SUPPORTED_EXTENSIONS]
            elif p.is_file() and p.suffix.lower() in SUPPORTED_EXTENSIONS:
                imagens.append(p)
            else:
                print(f"  Aviso: '{arg}' ignorado (não é imagem ou pasta válida)")

    return sorted(set(imagens))


def main():
    args = sys.argv[1:]
    imagens = coletar_imagens(args)

    if not imagens:
        print("Nenhuma imagem encontrada.")
        print(f"Formatos suportados: {', '.join(SUPPORTED_EXTENSIONS)}")
        sys.exit(1)

    print(f"\n{'='*50}")
    print(f"  Processando {len(imagens)} imagem(ns) → 1200x1200 fundo branco")
    print(f"{'='*50}\n")

    # Cria pasta de saída ao lado da primeira imagem
    pasta_base = imagens[0].parent
    pasta_saida = pasta_base / "processadas_1200x1200"
    pasta_saida.mkdir(exist_ok=True)
    print(f"  Saída: {pasta_saida.resolve()}\n")

    ok = 0
    erro = 0
    for img in imagens:
        if processar_imagem(img, pasta_saida):
            ok += 1
        else:
            erro += 1

    print(f"\n{'='*50}")
    print(f"  Concluído: {ok} processada(s), {erro} erro(s)")
    print(f"  Pasta de saída: {pasta_saida.resolve()}")
    print(f"{'='*50}\n")


if __name__ == "__main__":
    main()
