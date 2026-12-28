# Eurojackpot PWA

Aplicație web progresivă (PWA) pentru analizarea extragerilor Eurojackpot, generarea de combinații și vizualizarea statisticilor istorice.

**Demo:** https://vasilacheionut.github.io/eurojackpot-pwa-clean/

## Funcționalități

- Istoric complet al extragerilor, încărcat din `draws.json`
- Filtrare după an, diferențe numerice, paritate, valori mici/mari și alte criterii
- Generator de combinații în format 5 din 50 + 2 din 12
- Istoric al combinațiilor generate
- Matrice interactivă pentru numerele 1–50
- Statistici despre extrageri și distribuția numerelor
- Vizualizarea datelor JSON direct în aplicație
- Tema deschisă/întunecată și opțiune pentru zoom
- Instalare ca aplicație PWA
- Funcționare offline prin Service Worker și cache local

## Structura proiectului

- `index.html` — structura paginii și interfața aplicației
- `styles.css` — stiluri, layout și tema aplicației
- `app.js` — logica pentru filtre, statistici, generator și PWA
- `draws.json` — datele extragerilor Eurojackpot
- `years-dates.json` — anii și datele extragerilor disponibile
- `manifest.json` — configurarea PWA
- `sw.js` — Service Worker pentru cache și utilizare offline
- `scraper.py` — colectarea datelor extragerilor cu Playwright
- `validate_draws.py` — validarea integrității și formatului datelor
- `generate_icons.py` — generarea iconurilor PWA

## Rulare locală

Aplicația este construită fără un framework sau un pas de compilare. Poți servi fișierele cu orice server HTTP static.

```bash
python -m http.server 8000
```

Apoi deschide:

```text
http://localhost:8000
```

## Actualizarea extragerilor

Rulează scraper-ul într-un mediu Python cu Playwright instalat:

```bash
python -m pip install playwright
playwright install chromium
python scraper.py
```

Opțiuni disponibile:

```bash
python scraper.py --years 2026
python scraper.py --years 2026-2022
```

Dacă variabila `YEARS_RANGE` este setată, poate fi folosită în locul argumentului `--years`:

```bash
YEARS_RANGE=2026-2022 python scraper.py
```

După colectare, validează datele:

```bash
python validate_draws.py
```

## Automatizări GitHub Actions

- **Eurojackpot Scraper** rulează automat miercurea și sâmbăta la 06:00 UTC, poate fi lansat manual și actualizează `draws.json` și `years-dates.json`.
- **Generate PWA Icons** poate fi lansat manual pentru regenerarea iconurilor `icon-192.png` și `icon-512.png`.

## Generarea iconurilor

```bash
python generate_icons.py
```

Scriptul generează iconurile de 192 × 192 și 512 × 512 pixeli.

## Formatul datelor

Fiecare extragere din `draws.json` folosește următoarea structură:

```json
{
  "year": 2026,
  "date": "13.03.2026",
  "mainNumbers": [7, 14, 21, 35, 48],
  "euroNumbers": [3, 9]
}
```

Validatorul verifică:

- formatul și validitatea datei;
- corespondența anului cu anul din dată;
- 5 numere principale unice în intervalul 1–50;
- 2 numere Euro unice în intervalul 1–12;
- duplicatele și extragerile repetate consecutiv.

## Publicare

Proiectul poate fi găzduit oriunde ca site static. Configurația curentă este disponibilă prin GitHub Pages la adresa indicată mai sus.
