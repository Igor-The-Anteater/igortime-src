# Mondo di Igor Soccer Stars: stemmi e mappe
- Mappe: `arc.py` Archipelagia (12 arcipelaghi inventati), `aby.py` Abyssia (negativo di Archipelagia: stesse coste, si sovrappongono), `sky.py` Hyperurania (12 galassie, un corpo celeste per squadra). `crests2.py`: i 432 stemmi. `squadre_e_nazioni.xlsx`: elenco.
- `loghi.py`: loghi delle tre confederazioni (`logo_*.svg`).
- Servono in `fn/`: `npm i @iconify-json/game-icons @iconify-json/fluent-emoji-high-contrast @fontsource/...` (font OFL e Apache-2.0).
## Crediti da mettere nel gioco
- Icone di game-icons.net, licenza CC BY 3.0 (https://creativecommons.org/licenses/by/3.0/), modificate: **citazione obbligatoria**.
- Fluent Emoji di Microsoft, licenza MIT.

## Nel gioco (dalla v77)
- `mondo_js.py` crea `rigor-prova-t3x9/mondo/`: `mondo.js` (nazioni, squadre, giocatori, posizione delle città), `c/` stemmi, `n/` scudetti delle nazionali, mappe e loghi.
- La cartella `mondo/` va pubblicata insieme a `index.html`.
