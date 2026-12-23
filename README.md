# reklama-tiktok-dla-ashesofthecrown.eu

Pionowy film reklamowy (21 s, 1080×1920, 30 FPS) dla serwera [Ashes of the Crown](https://ashesofthecrown.eu).
Projekt społeczności, niezwiązany z Warhorse Studios.

## Gotowe pliki

- `wideo/ashes_tiktok_proba_v1.mp4`: wersja próbna 1, pełna jakość
- `wideo/ashes_tiktok_proba_v1_discord.mp4`: ta sama wersja w 720×1280
- `wideo/ashes_tiktok_powiadomienia_v1.mp4`: „Gdyby w 1403 były powiadomienia” (26 s, humor), budowanie: `./powiadomienia/build.sh`

## Budowanie

Wymagania: Python 3 (Pillow, numpy), Node.js (Playwright z Chromium), ffmpeg.

```bash
./build.sh ashes_tiktok_v2
```

| Plik | Zadanie |
|---|---|
| `prep.py` | wycina kadry z grafik w `site/` |
| `page.py` | sceny, napisy, animacje i czasy |
| `audio.py` | generuje dźwięk |
| `render.js` | renderuje 630 klatek |

## Do zrobienia

- Podmienić klipy 640×360 na nagrania 1440p bez HUD, najpierw szarżę Kumanów i wystrzał armaty.
- Przed publikacją sprawdzić rekord graczy (387) i status machin oblężniczych (w testach).

Grafiki w `site/` pochodzą ze strony serwera, fonty z Google Fonts.
