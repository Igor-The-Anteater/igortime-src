# Igor Football Club: informativa privacy (BOZZA, non pubblicata)

*Da far controllare prima della pubblicazione. Le parti fra [parentesi quadre] vanno completate.*

**Titolare:** [nome e indirizzo di chi pubblica l'app]. Contatto: theigortime@gmail.com
**In vigore dal:** [data]

## In breve
Si gioca senza registrarsi. Non c'è pubblicità, non ci sono strumenti di statistica e non vendiamo dati. L'app chiede ad Android solo il permesso di usare internet.

## Che cosa resta sul dispositivo
Impostazioni, comandi, medaglie, carriere, coppe, nomi cambiati, codici delle stanze e delle leghe. Si cancellano togliendo l'app o svuotandone i dati. Se il backup di Android è attivo, una copia può stare nell'account Google di chi gioca.

## Che cosa esce dal dispositivo, e quando
| Quando | Dati | Chi li riceve | Perché |
|---|---|---|---|
| Crei un profilo (facoltativo) | email, password (gestita da Google, noi non la vediamo), nickname, salvataggi | Google Firebase [confermare la regione del database] | ritrovare i salvataggi su un altro dispositivo |
| Entri in una lega online | nome scelto, codice segreto della lega, squadra, risultati e statistiche, scambi | nostro server su Cloudflare | far funzionare la lega; il nome e i risultati li vedono gli altri della lega |
| Giochi online con un amico | indirizzo IP, nome scelto, dati della partita | l'amico; PeerJS per trovarsi; server STUN di Google e Cloudflare; se il collegamento diretto non riesce, ponte PeerJS o nostro ponte su Cloudflare | collegare i due dispositivi |
| Usi "Passa i salvataggi" | indirizzo IP, salvataggi | l'altro dispositivo, con gli stessi servizi di collegamento | copiare i salvataggi |

Come ogni servizio in rete, questi fornitori vedono l'indirizzo IP e possono tenerne traccia per sicurezza, secondo le loro informative: Google, Cloudflare, PeerJS. Alcuni possono trattare dati fuori dall'Unione europea [completare con le garanzie previste].

## Base giuridica
Fornire il servizio richiesto (profilo, leghe, partite online) e proteggerlo dagli abusi [da confermare].

## Per quanto tempo
- Profilo e salvataggi: finché chi gioca non chiede di cancellarli.
- Leghe: [oggi restano senza scadenza: decidere un termine, per esempio 12 mesi dall'ultima partita].
- Partite online: il ponte trasmette e non conserva [da confermare].

## Cancellare i dati
- Dati di gioco: dal Profilo, dentro il gioco.
- Profilo intero: scrivendo a theigortime@gmail.com dall'indirizzo del profilo. [Google Play chiede anche un comando dentro l'app e una pagina web: ancora da fare.]

## Età
Il profilo è per chi ha almeno 14 anni.

## Diritti
Accesso, correzione, cancellazione, limitazione, portabilità e opposizione, scrivendo a theigortime@gmail.com. Si può anche fare reclamo al Garante per la protezione dei dati personali.

---

# Privacy notice (DRAFT, English summary)
No sign-up is needed to play. There are no ads, no analytics, and we do not sell data. The app only asks for internet access. Settings and saves stay on the device. If you create a profile, your email, nickname and saves are stored on Google Firebase. Online leagues store your chosen name, team, results and league code on our Cloudflare server. Online matches and save transfers connect two devices: the other player and the connection services (PeerJS, Google, Cloudflare) can see your IP address. Game data can be deleted from the Profile screen; to delete the whole profile, write to theigortime@gmail.com. Profiles are for people aged 14 or over.

# Per il modulo "Sicurezza dei dati" di Google Play
- Raccolti: email e nome/nickname (facoltativi), contenuti di gioco (salvataggi, risultati). Indirizzo IP trattato per il collegamento [verificare come dichiararlo].
- Non raccolti: posizione, contatti, foto, microfono, identificativi pubblicitari.
- Cifrati in viaggio: sì. Condivisi per pubblicità: no.
- Cancellazione: su richiesta; manca ancora il comando nell'app.
