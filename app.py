# to-webp/app.py
from pathlib import Path
from PIL import Image, ImageOps
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import multiprocessing

VALID_EXTS = {".png", ".jpg", ".jpeg", ".webp", ".bmp", ".tiff", ".tif", ".gif"}

def convert_image(src: Path, dst: Path, quality: int, lossless: bool, max_w: int, max_h: int, overwrite: bool):
    dst.parent.mkdir(parents=True, exist_ok=True)
    if not overwrite and dst.exists():
        return "skipped"

    with Image.open(src) as im:
        im = ImageOps.exif_transpose(im)

        if max_w or max_h:
            mw = max_w or im.width
            mh = max_h or im.height
            im.thumbnail((mw, mh))

        # Mantener transparencia si existe, si no -> RGB
        if im.mode in ("RGBA", "LA") or (im.mode == "P" and "transparency" in im.info):
            pass
        else:
            im = im.convert("RGB")

        save_kwargs = {"format": "WEBP", "method": 6}
        if lossless:
            save_kwargs["lossless"] = True
        else:
            save_kwargs["quality"] = quality

        im.save(dst, **save_kwargs)
    return "converted"

def convert_image_wrapper(args_tuple):
    """Función auxiliar para el procesamiento paralelo"""
    src, dst, quality, lossless, max_w, max_h, overwrite = args_tuple
    try:
        status = convert_image(src, dst, quality, lossless, max_w, max_h, overwrite)
        return src, dst, status, None
    except Exception as e:
        return src, dst, "error", str(e)

def main():
    base = Path(__file__).resolve().parent    # …/to-webp
    input_dir = base / "input"
    output_dir = base / "output"

    parser = argparse.ArgumentParser("Convierte imágenes de input/ a WebP en output/")
    parser.add_argument("--quality", type=int, default=82, help="Calidad (0-100). Ignorado si --lossless.")
    parser.add_argument("--lossless", action="store_true", help="Compresión sin pérdida.")
    parser.add_argument("--max-width", type=int, default=0, help="Ancho máximo opcional.")
    parser.add_argument("--max-height", type=int, default=0, help="Alto máximo opcional.")
    parser.add_argument("--overwrite", action="store_true", help="Sobrescribe si ya existe el .webp.")
    parser.add_argument("--recursive", action="store_true", help="Procesa subcarpetas dentro de input/.")
    parser.add_argument("--workers", type=int, default=None, help="Número de procesos paralelos (por defecto: núcleos del CPU).")
    args = parser.parse_args()

    input_dir.mkdir(parents=True, exist_ok=True)
    output_dir.mkdir(parents=True, exist_ok=True)

    it = (input_dir.rglob("*") if args.recursive else input_dir.iterdir())
    imgs = [p for p in it if p.is_file() and p.suffix.lower() in VALID_EXTS]

    if not imgs:
        print(f"No se encontraron imágenes en {input_dir}")
        return

    # Preparar argumentos para procesamiento paralelo
    tasks = []
    for src in imgs:
        rel = src.relative_to(input_dir) if args.recursive else src.name
        dst = (output_dir / rel).with_suffix(".webp")
        tasks.append((src, dst, args.quality, args.lossless, args.max_width, args.max_height, args.overwrite))

    # Determinar número de workers
    workers = args.workers or multiprocessing.cpu_count()
    print(f"Procesando {len(imgs)} imágenes con {workers} procesos paralelos...")

    converted = skipped = errors = 0
    
    # Procesamiento paralelo
    with ThreadPoolExecutor(max_workers=workers) as executor:
        # Enviar todas las tareas
        future_to_task = {executor.submit(convert_image_wrapper, task): task for task in tasks}
        
        # Procesar resultados conforme se completan
        for future in as_completed(future_to_task):
            src, dst, status, error = future.result()
            
            if status == "converted":
                converted += 1
                print(f"✔ {src.name} -> {dst.relative_to(output_dir)}")
            elif status == "skipped":
                skipped += 1
                print(f"↷ (saltado) {dst.name} ya existe")
            elif status == "error":
                errors += 1
                print(f"✖ Error en {src.name}: {error}")

    print(f"\nListo. Convertidas: {converted} | Saltadas: {skipped} | Errores: {errors} | Salida: {output_dir}")

if __name__ == "__main__":
    main()
