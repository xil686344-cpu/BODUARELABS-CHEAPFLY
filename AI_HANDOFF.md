"""CHEAPFLY — consegne per la prossima IA."""

PC (`pc/cheapfly/`): airports (gruppi MIL/ROM/LON/PAR) + providers (Ryanair
farefinder senza chiavi, Amadeus test con chiavi env) + tricks (puri: scali,
vicini, date, separati) + watch (obiettivi locali) + cli
(anywhere/search/tricks/watch). Test con fetch finti, mai rete in CI.

Mobile: Android + iOS chiamano DAVVERO il farefinder (stesso endpoint,
parse difensivo, errori onesti). Manifest con INTERNET.

Docs: WHERE_DATA (onestà fonti, niente hidden-city, niente scraping),
TRICKS (6 trucchetti leciti), MOBILE. Da fare: cache prezzi, grafico
storico, alert push reali. Mai promettere prezzi garantiti.
