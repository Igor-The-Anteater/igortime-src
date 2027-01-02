# Igor Football Club per Android

Il gioco sta tutto dentro l'app (cartella web copiata in `app/src/main/assets/gioco`), niente pagina in rete.
Una sola classe, `MainActivity.java`, senza librerie esterne. Target API 36, minimo Android 8 (API 26). Solo il permesso Internet.

## Costruire
1. `python3 prepara.py ../../rigor-prova-t3x9` copia il gioco e mette Firebase in locale.
2. `gradle :app:assembleDebug` (prova) oppure `gradle :app:bundleRelease` (pacchetto per Google Play).

Su GitHub lo fa da solo il flusso "Android · Igor Football Club" a ogni modifica: APK di prova e AAB **non firmato** fra gli allegati del flusso.

## Firma (da fare una volta, a mano, mai nel repository)
`keytool -genkeypair -v -keystore igor-upload.jks -alias igor -keyalg RSA -keysize 4096 -validity 10000`, poi le variabili `IFC_KEYSTORE`, `IFC_STORE_PASS`, `IFC_KEY_ALIAS`, `IFC_KEY_PASS`.

## Scelte
- L'app risponde all'indirizzo `https://igortime.com/igor-football-club-app-v94-k4t8/`: server delle leghe, ponte e account lo accettano già, e i link d'invito aprono la versione web. Cambiando cartella web, cambiare `DIR` in `MainActivity.java`. I salvataggi dipendono solo da `igortime.com`, quindi non si perdono.
- Accesso con Google: non funziona dentro le pagine delle app (lo blocca Google). Nell'app resta email e password.
- `applicationId` (`com.igortime.footballclub`) diventa definitivo alla prima pubblicazione.
