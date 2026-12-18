# Google Play Data Safety – Arbeitsentwurf
Nicht einreichen, bevor die ausgelieferte Android-App einschließlich Wrapper und SDKs geprüft wurde.

| Daten | Bekannter Web-Code | Vor Einreichung |
|---|---|---|
| Nutzer-ID | Firebase pseudonyme UID | Erhebung, Zweck, Aufbewahrung und Löschung bestätigen |
| Spielername | Freiwilliger Name im Duell | Kategorie und Pflicht/Freiwilligkeit prüfen |
| Spielaktivität | Fortschritt, Fehler, Hinweise, Zeit, Punkte im Duell | Kategorie App-Aktivität prüfen |
| IP und Verbindungsdaten | Hosting und Firebase | Anbieterprotokolle, Zwecke und Fristen prüfen |
| Lokaler Fortschritt | Browser localStorage | Prüfen, ob Android-Backup oder SDKs Daten übertragen |
| Werbung, Analyse, Absturzberichte | Keine bestätigte Erhebung im geprüften Web-Code | Android-Binary und Netzwerkverkehr prüfen |

Firebase ist nicht allein wegen pseudonymer Anmeldung anonym. Weitergabe im Sinne von Google Play anhand der tatsächlichen Empfänger und Dienstleisterausnahmen prüfen. Transportverschlüsselung praktisch verifizieren. Löschfragen vollständig beantworten. Bei anwendbarer Kontolöschpflicht öffentlichen Löschweg und In-App-Weg bereitstellen; alle zugehörigen Daten erfassen, nicht nur Auth-UID.

Quellen: https://support.google.com/googleplay/android-developer/answer/10144311
https://support.google.com/googleplay/android-developer/answer/13327111
