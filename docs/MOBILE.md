# CHEAPFLY — note mobile

Android e iOS fanno la vera chiamata al FareFinder Ryanair (stesso endpoint
del PC, `providers.ryanair_anywhere`, niente chiavi, niente account).

## Android (Android Studio)

1. Apri `android/`, lascia scaricare Gradle (serve rete per le dipendenze).
2. Collega un telefono, premi Run, concedi nulla di speciale.
3. Scrivi MIL, premi il pulsante: arrivano le mete reali o un errore onesto.

## iOS (Xcode 15+, iOS 17+)

1. Crea un progetto e trascina `Cheapfly/*.swift` (serve `NSAppTransportSecurity`
   default: l'endpoint è HTTPS, nessun settaggio).
2. Esegui su iPhone vero (il simulatore va bene per provare, ma la prova
   vera è in 4G, non in Wi-Fi ufficio).
3. Senza rete o se Ryanair cambia l'API: messaggio chiaro, mai liste finte.
