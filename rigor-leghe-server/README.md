# Server delle leghe online di Igor Soccer Stars

Cloudflare Workers + Durable Objects (SQLite, compresi nel piano gratuito). Separato da Firebase e dal sito di Igor Time.

- `src/core.js`: regole (squadre, calendario, scadenze, simulazione, mercato). Nessun accesso alla rete.
- `src/index.js`: richieste e salvataggio, un oggetto per lega e uno per giocatore.

Pubblicare: `npx wrangler deploy` da questa cartella (serve l'accesso all'account Cloudflare). Poi mettere l'indirizzo in `LSRV` dentro `rigor-prova-t3x9/index.html`.

## Stato
Acceso il 25 dicembre 2026: https://igor-soccer-leghe.theigortime.workers.dev/ (account Cloudflare di Igor Time, piano gratuito).
