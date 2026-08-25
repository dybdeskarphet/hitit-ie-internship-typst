#!/usr/bin/env python3
import os
import shutil
import subprocess
import glob

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SECTIONS_DIR = os.path.join(REPO_ROOT, "sections")
TEX_DIR = os.path.join(REPO_ROOT, "tex")
TEX_SECTIONS_DIR = os.path.join(TEX_DIR, "sections")

T2L_BIN = shutil.which("t2l") or shutil.which("tylax") or "/usr/bin/t2l"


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
                f.write("\\includepdf[pages=-]{../sections/00_on_sayfalar.pdf}\n")
            print(f"✔ [t2l] Ön sayfalar bağlandı: {filename} -> {os.path.relpath(tex_path, REPO_ROOT)}")
        else:
            cmd = [T2L_BIN, "-d", "t2l", "-f", "--no-preamble", typ_path, "-o", tex_path]
            res = subprocess.run(cmd, capture_output=True, text=True)
            if res.returncode != 0:
                print(f"✖ [t2l] Hata ({filename}): {res.stderr}")
            else:
                print(f"✔ [t2l] Dönüştürüldü: {filename} -> {os.path.relpath(tex_path, REPO_ROOT)}")


def main():
    print(f"▶ Tylax ({T2L_BIN}) ile bölümler dönüştürülüyor...")
    convert_sections()
    print("✨ Bölüm dönüşümleri tamamlandı! Dosyalar 'tex/sections/' dizinine yazıldı.")


if __name__ == "__main__":
    main()
