# Basket TV

App per vedere le prossime partite di:
- **LBA**, con focus su Treviso (calendario, risultati, orari)
- **Eurolega**, solo squadre italiane (Olimpia Milano, Virtus Bologna)
- **NBA** su Prime Video, con filtro weekend

Orari in ora italiana. Dati in `www/data.json`.

## Installare sul telefono

**Android (APK)**: vai su *Releases*, scarica `basket-tv.apk`, aprilo (consenti "origini sconosciute"). Le release nascono con un tag: `git tag v1.0.0 && git push --tags`, oppure lancia a mano *Actions → Build APK Android* e scarica l'artifact.

**iPhone / Android (web app)**: attiva GitHub Pages (*Settings → Pages → Source: GitHub Actions*), apri l'indirizzo dal telefono e scegli *Aggiungi a Home*.

## Aggiornare i dati

Modifica `www/data.json` (campo `aggiornato` incluso), commit e push: la web app si aggiorna da sola. Per l'APK, nuovo tag (`v1.0.1`...).

## Limiti noti
- NBA: solo le partite Prime Video già annunciate (17 su 26 in prima serata). Elenco Sky/NOW non incluso.
- Risultati Eurolega non inclusi.
- APK debug firmato con chiave di debug, solo per uso personale. Primo build non testato.
