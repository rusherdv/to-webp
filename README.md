# 🖼️ to-webp

Un convertidor de imágenes a formato WebP con procesamiento paralelo para máxima velocidad.

## 📋 Descripción

Esta herramienta convierte automáticamente imágenes de múltiples formatos (PNG, JPG, JPEG, BMP, TIFF, GIF) a WebP, optimizando el tamaño y calidad de las imágenes para uso web.

## ⚡ Características

- **Procesamiento paralelo**: Utiliza todos los núcleos del CPU para conversión ultra-rápida
- **Múltiples formatos**: Soporta PNG, JPG, JPEG, WEBP, BMP, TIFF, GIF
- **Redimensionado inteligente**: Mantiene proporciones al redimensionar
- **Preservación de transparencia**: Conserva canales alfa automáticamente
- **Compresión configurable**: Calidad ajustable o compresión sin pérdida
- **Procesamiento recursivo**: Opción para procesar subcarpetas
- **Manejo de EXIF**: Corrige automáticamente la orientación de imágenes

## 🚀 Uso

### Instalación de dependencias

```bash
pip install Pillow
```

### Uso básico

```bash
# Conversión estándar
python app.py

# Con calidad específica
python app.py --quality 90

# Compresión sin pérdida
python app.py --lossless

# Redimensionar durante conversión
python app.py --max-width 1920 --max-height 1080

# Procesar subcarpetas
python app.py --recursive

# Controlar procesos paralelos
python app.py --workers 8

# Sobrescribir archivos existentes
python app.py --overwrite
```

### Estructura de carpetas

```
to-webp/
├── app.py          # Script principal
├── input/          # Imágenes de origen
├── output/         # Imágenes WebP generadas
└── README.md       # Esta documentación
```

## ⚙️ Parámetros

| Parámetro      | Descripción                      | Valor por defecto |
| -------------- | -------------------------------- | ----------------- |
| `--quality`    | Calidad de compresión (0-100)    | 82                |
| `--lossless`   | Activar compresión sin pérdida   | Desactivado       |
| `--max-width`  | Ancho máximo en píxeles          | Sin límite        |
| `--max-height` | Alto máximo en píxeles           | Sin límite        |
| `--overwrite`  | Sobrescribir archivos existentes | Desactivado       |
| `--recursive`  | Procesar subcarpetas             | Desactivado       |
| `--workers`    | Número de procesos paralelos     | Núcleos del CPU   |

## 📊 Rendimiento

El procesamiento paralelo permite conversiones extremadamente rápidas:

- **Antes**: Procesamiento secuencial (lento)
- **Ahora**: Procesamiento paralelo multi-núcleo (instantáneo)

La velocidad final depende del número de núcleos del CPU y el tamaño de las imágenes.

## 🔧 Características técnicas

- **Método de compresión WebP**: 6 (máxima compresión)
- **Corrección EXIF**: Automática via `ImageOps.exif_transpose()`
- **Manejo de transparencia**: Preservación automática de canales alfa
- **Redimensionado**: Algoritmo de thumbnail que mantiene proporciones
- **Concurrencia**: `ThreadPoolExecutor` para I/O paralelo

## 📝 Ejemplo de salida

```
Procesando 10 imágenes con 8 procesos paralelos...
✔ imagen1.png -> imagen1.webp
✔ imagen2.jpg -> imagen2.webp
↷ (saltado) imagen3.webp ya existe
✔ imagen4.png -> imagen4.webp

Listo. Convertidas: 9 | Saltadas: 1 | Errores: 0 | Salida: F:\to-webp\output
```

---

**Desarrollado por [rusher](https://rusher.net.ar)** 🚀
