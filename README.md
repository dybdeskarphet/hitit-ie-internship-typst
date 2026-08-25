# Hitit Üniversitesi Endüstri Mühendisliği 1. Staj Defteri Şablonu

Hitit Üniversitesi Endüstri Mühendisliği Bölümü 1. Staj kılavuzuna uygun olarak hazırlanmış Typst staj defteri şablonu.

## Gereksinimler

- [Typst](https://github.com/typst/typst)
- Make (isteğe bağlı)

## Kullanım

Belgeyi derlemek için:

```bash
make
# veya
typst compile --font-path fonts main.typ main.pdf
```

Canlı izleme ve otomatik derleme için:

```bash
make watch
# veya
typst watch --font-path fonts main.typ main.pdf
```

## Proje Yapısı

- `main.typ`: Ana belge yapılandırması ve bölüm sıralaması.
- `sections/`: 13 zorunlu staj bölümü ve ekler dosyaları (`.typ`).
- `sections/00_on_sayfalar.pdf`: Resmi kapak, onay ve değerlendirme sayfaları.
- `fonts/`: TeX Gyre Termes yazı tipleri.

## Lisans

Bu proje [MIT](LICENSE) lisansı altında sunulmaktadır.

---

# Hitit University Industrial Engineering 1st Internship Report Template

Typst internship report template formatted according to the Hitit University Industrial Engineering Department internship guidelines.

## Requirements

- [Typst](https://github.com/typst/typst)
- Make (optional)

## Usage

To compile the document:

```bash
make
# or
typst compile --font-path fonts main.typ main.pdf
```

For live watch mode:

```bash
make watch
# or
typst watch --font-path fonts main.typ main.pdf
```

## Project Structure

- `main.typ`: Main entry point and page setup.
- `sections/`: 13 mandatory internship sections and appendices (`.typ`).
- `sections/00_on_sayfalar.pdf`: Official cover, approval, and evaluation pages.
- `fonts/`: TeX Gyre Termes fonts.

## License

This project is licensed under the [MIT](LICENSE) License.
