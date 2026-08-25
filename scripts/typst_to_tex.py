#!/usr/bin/env python3
import os
import shutil
import subprocess
import glob

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SECTIONS_DIR = os.path.join(REPO_ROOT, "sections")
FONTS_DIR = os.path.join(REPO_ROOT, "fonts")
TEX_DIR = os.path.join(REPO_ROOT, "tex")
TEX_SECTIONS_DIR = os.path.join(TEX_DIR, "sections")
TEX_FONTS_DIR = os.path.join(TEX_DIR, "fonts")

T2L_BIN = shutil.which("t2l") or shutil.which("tylax") or "/usr/bin/t2l"


def copy_assets():
    # 1. 00_on_sayfalar.pdf kopyalama
    src_pdf = os.path.join(SECTIONS_DIR, "00_on_sayfalar.pdf")
    dst_pdf = os.path.join(TEX_SECTIONS_DIR, "00_on_sayfalar.pdf")
    if os.path.exists(src_pdf):
        os.makedirs(TEX_SECTIONS_DIR, exist_ok=True)
        shutil.copy2(src_pdf, dst_pdf)
        print(f"✔ PDF aktarıldı: 00_on_sayfalar.pdf -> {os.path.relpath(dst_pdf, REPO_ROOT)}")

    # 2. fonts dizinini kopyalama (XeLaTeX / Overleaf için)
    if os.path.exists(FONTS_DIR):
        os.makedirs(TEX_FONTS_DIR, exist_ok=True)
        for font_file in glob.glob(os.path.join(FONTS_DIR, "*.otf")):
            shutil.copy2(font_file, TEX_FONTS_DIR)
        print(f"✔ Fontlar aktarıldı: fonts/ -> {os.path.relpath(TEX_FONTS_DIR, REPO_ROOT)}")


def convert_sections():
    os.makedirs(TEX_SECTIONS_DIR, exist_ok=True)
    typ_files = sorted(glob.glob(os.path.join(SECTIONS_DIR, "*.typ")))

    for typ_path in typ_files:
        filename = os.path.basename(typ_path)
        base_name, _ = os.path.splitext(filename)
        tex_path = os.path.join(TEX_SECTIONS_DIR, f"{base_name}.tex")

        if filename == "00_on_sayfalar.typ":
            with open(tex_path, "w", encoding="utf-8") as f:
                f.write("% 1. Ön Kapak, 2. Birinci Sayfa, 3. İkinci Sayfa, 4. Değerlendirme Formu\n")
                f.write("\\includepdf[pages=-]{sections/00_on_sayfalar.pdf}\n")
            print(f"✔ [t2l] Ön sayfalar bağlandı: {filename} -> {os.path.relpath(tex_path, REPO_ROOT)}")
        else:
            cmd = [T2L_BIN, "-d", "t2l", "-f", "--no-preamble", typ_path, "-o", tex_path]
            res = subprocess.run(cmd, capture_output=True, text=True)
            if res.returncode != 0:
                print(f"✖ [t2l] Hata ({filename}): {res.stderr}")
            else:
                print(f"✔ [t2l] Dönüştürüldü: {filename} -> {os.path.relpath(tex_path, REPO_ROOT)}")


def main():
    print(f"▶ Tylax ({T2L_BIN}) ile bölümler ve varlıklar dönüştürülüyor...")
    copy_assets()
    convert_sections()
    print("✨ 'tex/' dizini Overleaf ve bağımsız derleme için tamamen hazırlandı!")


if __name__ == "__main__":
    main()
