# Basket TV

App per vedere le prossime partite di:
- **LBA**, con focus su Treviso (calendario, risultati, orari)
- **Eurolega**, solo squadre italiane (Olimpia Milano, Virtus Bologna)
- **NBA** su Prime Video, con filtro weekend

Orari in ora italiana. Dati in `www/data.json`.

## Installare sul telefono

**Android (APK)**: vai su *Releases*, scarica `basket-tv.apk`, aprilo (consenti "origini sconosciute"). Le release nascono con un tag: `git tag v1.0.0 && git push --tags`, oppure lancia a mano *Actions → Build APK Android* e scarica l'artifact.

**iPhone / Android (web app)**: attiva GitHub Pages (*Settings → Pages → Source: GitHub Actions*), apri l'indirizzo dal telefono e scegli *Aggiungi a Home*.

## Aggiornamento automatico dai siti

L'app legge le fonti elencate in `www/sources.json` e si aggiorna **2 volte al giorno** (alle 06:30 e 18:30, ora italiana, configurabile in `slots`). Il controllo avviene quando l'app viene aperta o torna in primo piano: se dall'ultimo slot non ha ancora aggiornato con successo, scarica le fonti. Il pulsante **Aggiorna** forza subito il download. Sotto il titolo, "Fonti" mostra stato e orario di ogni fonte.

- Se una fonte non risponde, restano i dati già scaricati e quelli di `www/data.json`.
- **Treviso**: fonte attiva, il calendario pubblico Google Calendar del club (formato iCal). Aggiorna orari, date, sede e, se il titolo dell'evento contiene il punteggio, i risultati.
- **Eurolega** e **NBA Prime Video**: nessun feed pubblico verificato, quindi fonti disattivate. Per attivarle metti in `sources.json` `url`, `path` (percorso dell'elenco nel JSON), `map` (campo app → percorso nel JSON: `data`, `ora`, ...) ed `enabled: true`. Il risultato sostituisce l'intero elenco.
- **CORS**: nell'APK Android le richieste passano dal layer nativo (CapacitorHttp) e funzionano. Nella web app il browser può bloccare i siti che non permettono richieste da altre origini: in tal caso compila `proxy` (es. `https://tuo-proxy/?url={url}`).
- L'app non può aggiornarsi da chiusa: l'aggiornamento parte all'apertura.

## Aggiornare i dati base a mano

Modifica `www/data.json` (campo `aggiornato` incluso), commit e push: la web app si aggiorna da sola. Per l'APK, nuovo tag (`v1.0.1`...).

## Limiti noti
- NBA: solo le partite Prime Video già annunciate (17 su 26 in prima serata). Elenco Sky/NOW non incluso.
- Risultati Eurolega non inclusi.
- APK debug firmato con chiave di debug, solo per uso personale. Primo build non testato.
