# CHEAPFLY — da dove vengono i prezzi (leggere prima di fidarsi)

## Ryanair: vero, senza chiavi, solo low-cost

`ryanair_anywhere()` chiama il FareFinder pubblico di Ryanair: le mete
più economiche da un aeroporto, prezzi veri del sito. Non serve nessuna
chiave. È un endpoint **non documentato**: se Ryanair lo cambia, CHEAPFLY
fallisce con un errore chiaro, mai numeri inventati.
Copre solo il network Ryanair (perfetto per i lowbudget, inutile per
le tradizionali).

## Amadeus: tutte le compagnie, chiavi gratis, ambiente test

`amadeus_search()` usa l'ambiente **test** di Amadeus (developers.amadeus.com,
registrazione gratis): stesse API del produzione, dati di test. Servono
`AMADEUS_KEY` + `AMADEUS_SECRET` nell'environment. Senza chiavi il comando
`search` lo dice e ti manda su `anywhere`. Per prezzi di produzione serve
un account Amadeus produzione (a pagamento): il codice è identico, cambia
solo l'host.

## Cosa NON c'è (di proposito)

- **Hidden-city / skiplagging**: vietato dalle compagnie (rischi il ban
  e la cancellazione del ritorno). Non implementato, non documentato come
  usarlo: i trucchi sotto sono tutti leciti.
- **Scraping di Google Flights / Skyscanner**: niente API pubbliche,
  il scraping rompe i ToS e si rompe ogni settimana. No.
- **Prezzi garantiti**: i prezzi cambiano di continuo; CHEAPFLY fotografa
  il momento e ti dice quando l'ha visto. Se alla cassa è diverso, è normale.

## Mobile

Android e iOS chiamano davvero il FareFinder Ryanair (stesso endpoint del
PC, niente chiavi). Senza rete mostrano l'errore, mai liste finte.
