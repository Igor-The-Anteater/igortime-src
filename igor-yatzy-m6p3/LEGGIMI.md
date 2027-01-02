# Yatzy con Igor (pagina privata, non collegata al sito)
- motore.js: dadi (crypto, 1/6 esatto), punteggi, turni. rete.js: stanze. tavolo.js: 3D e fisica. disegni.js: Igor in frac. battute.js: frasi. conto.js: accesso facoltativo. gioco.js: pagina.
- Le stanze passano dal Worker `igor-soccer-ponte` (sorgenti nel ramo soccer-stars, rigor-ponte-server): canali Y + codice + posto. Se si cambia o spegne quel Worker, qui le stanze smettono di funzionare.
- Lo stato lo tiene chi crea la stanza; se sparisce, un altro giocatore puo' continuare. Niente Firestore, nessuna regola nuova.
- Quando si cambia un file alzare il suo ?v= in chi lo carica (cache di 4 ore).
