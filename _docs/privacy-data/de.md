---
title: Wo meine Daten gespeichert sind
description: Was auf Ihrem Gerät bleibt, was es verlässt und wie Sie die Kontrolle behalten
order: 12
group: data
---

BiblioGenius ist local-first: Ihre Bibliothek liegt in einer Datenbank auf Ihrem Gerät, und die App funktioniert ohne Konto und ohne Verbindung. Diese Seite sagt genau, was das Gerät verlässt, wann, wohin und wer es lesen kann.

## Auf Ihrem Gerät

Ihre Bücher, Regale, Sammlungen, Schlagwörter, Exemplare, Ausleihen und Kontakte liegen lokal. Sie können die gesamte App offline nutzen: Bücher von Hand erfassen, ordnen, Ihre Lektüre verfolgen.

## Was das Gerät verlässt, und wann

- **Die Suchen in externen Katalogen.** Wenn Sie eine ISBN scannen oder nach einem Titel suchen, geht die Anfrage an die aktivierten Quellen (BNF, OpenLibrary, Inventaire und weitere). Diese Quellen sehen also, wonach Sie suchen. Seit Version 1.7.1 wird eine ISBN, die mit 978-3, 978-84 oder 978-91 beginnt, auch an die jeweilige Nationalbibliothek gesendet: die Deutsche Nationalbibliothek (DNB), die Biblioteca Nacional de España (BNE) oder LIBRIS in Schweden. Sie erhält nur diese ISBN. Welche abgefragt werden, bestimmen Sie unter Einstellungen > Suchquellen.
- **Cover und Metadaten** werden von denselben Quellen geladen und bleiben danach auf Ihrem Gerät.
- **Die Lesevorschläge.** Beim Start kann die App, wenn Sie mindestens fünf gelesene, angefangene, bewertete oder favorisierte Bücher haben, höchstens einmal am Tag pro Reihe oder Autor an unseren Server senden: ein bis drei ISBN Ihrer Bücher (private Bücher eingeschlossen), den Namen der Reihe oder des Autors und Ihre Sprachen, ohne Kennung Ihrer Bibliothek. Dasselbe geschieht, wenn Sie die Seite eines Autors öffnen. Der Server gibt die Suche an Wikidata und Inventaire weiter. Die Anfragen beim Start brauchen keine Handlung von Ihnen.
- **Das WLAN.** Im selben Netz sehen andere Geräte unverschlüsselt, auch wenn sie nicht mit Ihrer Bibliothek verbunden sind, ihren Namen und, wenn die Spiele eingeschaltet sind, Ihre besten Ergebnisse. Seit Version 1.7.0 lesen sie Ihren geteilten Katalog nur, wenn Sie **Einstellungen > Teilen und Netzwerk > Lokales Netzwerk > Meinen Katalog vor dem Verbinden zeigen** einschalten, standardmäßig aus. Er wird ihnen dann unverschlüsselt geliefert, mit seinen Covern und den Büchern, die Sie sich wünschen, aber ohne Ihre privaten Bücher und ohne Ihre Notizen, Bewertungen, Preise oder Ihren Lesestatus. Mit einer älteren Version der App bleibt dieser Katalog für jedes Gerät im Netz lesbar.
- **Das Teilen mit Ihren Kontakten.** Mit einer verbundenen Bibliothek läuft der Austausch zuerst über einen Ende-zu-Ende verschlüsselten Kanal. Im lokalen WLAN geschieht er direkt zwischen den Geräten; ist Ihr Gerät auf unserem Server angemeldet, melden kurze verschlüsselte Hinweise Ihre Katalogänderungen zusätzlich über das Relais. Aus der Ferne läuft der Austausch über ein Relais unseres Servers, das seinen Inhalt nicht lesen kann. Nur die erste Verbindungsanfrage läuft unverschlüsselt darüber: der Name Ihrer Bibliothek, ihre Kennungen und ihre öffentlichen Schlüssel.
- **Die Anmeldung auf unserem Server.** Die Online-Funktionen (Austausch mit Ihren Kontakten aus der Ferne, einer Bibliothek folgen, das Verzeichnis, das verschlüsselte Konto) erfordern, dass das Gerät auf unserem Server angemeldet wird. Die App fragt Sie bei der ersten Aktion, die das braucht. Haben Sie eine dieser Funktionen schon genutzt, bevor die App gefragt hat, wird Ihre Zustimmung aus dieser Nutzung abgeleitet. Die Anmeldung sendet das Profil Ihrer Bibliothek, das Gerätemodell, die App-Version, einen Gerätefingerabdruck (eine gehashte Form einer vom System bereitgestellten Kennung), Ihre Abonnements, die Liste Ihrer geteilten Bücher und deren Coverfotos. Die Tabelle unten sagt, wer sie lesen kann; die Seite [Datenlöschung](../data-deletion.html) erklärt, wie Sie ihre Löschung verlangen.
- **Das Online-Verzeichnis**, wenn Sie es mit "Meine Bibliothek für andere Bibliotheken sichtbar machen" einschalten. Sie können Ihre Zustimmung verlangen, bevor ein neuer Follower Ihre geteilten Bücher erreicht. Ihre Stadt bleibt eine lokale Einstellung, solange Sie sie nicht teilen möchten.
- **Ausleihanfragen über das Verzeichnis.** Eine Anfrage an eine Bibliothek des Verzeichnisses läuft über unseren Server. Wenn die Apps beider Bibliotheken es unterstützen (Version 1.6.0 oder neuer), sind die ISBN und der Titel des Buches für beide Bibliotheken verschlüsselt: Unser Server liest sie nicht, sieht aber weiterhin beide Bibliotheken, die Daten und die Antwort. Andernfalls läuft die Anfrage unverschlüsselt: beide Bibliotheken, die ISBN und der Titel des Buches. Sie läuft 30 Tage nach dem Senden ab, ob sie beantwortet wurde oder nicht, danach wird sie innerhalb von 24 Stunden gelöscht. Sie wird früher gelöscht, wenn eine der beiden Bibliotheken ihre Anmeldung zurückzieht.
- **Das verschlüsselte Konto**, wenn Sie eines anlegen. Der Server speichert Ihre E-Mail-Adresse, den Inhalt Ihrer Bibliothek in verschlüsselten Blöcken, die er nicht lesen kann, und die Liste der Geräte des Kontos (den Namen jedes Geräts und seine öffentlichen Schlüssel), signiert, aber nicht verschlüsselt. Siehe [Verschlüsseltes Konto und mehrere Geräte](../../en/docs/account-sync.html) (auf Englisch).

Die Vorschläge beim Start und das, was Geräte im selben WLAN sehen (Name, Ergebnisse), brauchen keine Handlung von Ihnen. Alles andere geht erst nach einer Entscheidung von Ihnen hinaus. Wie jeder Server sieht unserer die IP-Adresse der Geräte, die ihn kontaktieren.

## Wer sieht was

| Kanal | Was übertragen wird | In welcher Form | Wer es lesen kann | Wie lange |
|---|---|---|---|---|
| Suchquellen (BNF, DNB, BNE, LIBRIS, OpenLibrary, Inventaire...) | Die ISBN oder die Suchbegriffe | Unverschlüsselt | Diese Quellen | Nach deren eigenen Regeln |
| Lesevorschläge | Ein bis drei ISBN pro Reihe oder Autor (private Bücher eingeschlossen), deren Name, Ihre Sprachen | Unverschlüsselt, ohne Bibliothekskennung | Unser Server, danach Wikidata und Inventaire | Empfangene ISBN und Antworten höchstens 30 Tage gespeichert, ohne Bezug zu Ihrem Gerät |
| WLAN, nicht verbundenes Gerät | Name der Bibliothek, beste Spielergebnisse; geteilter Katalog und Cover nur, wenn "Meinen Katalog vor dem Verbinden zeigen" eingeschaltet ist (seit 1.7.0 standardmäßig aus) | Unverschlüsselt | Jedes Gerät im selben Netz | Was dieses Gerät davon behält |
| Verbundene Kontakte (WLAN oder Relais) | Geteilter Katalog, Ausleihen, Nachrichten | Ende-zu-Ende verschlüsselt, außer der ersten Verbindungsanfrage; im WLAN ist der geteilte Katalog nur unverschlüsselt lesbar, wenn Sie es gewählt haben (Zeile darüber) | Ihre Kontakte. Das Relais sieht die erste Verbindungsanfrage sowie Größe und Uhrzeit der übrigen Nachrichten | Höchstens 7 Tage auf dem Relais |
| Verzeichnis: Profil und Abonnements | Name, Beschreibung, Avatar, Website, Anzahl der Bücher, Stadt, wenn Sie sie teilen; wer wem folgt; Gerätemodell, Gerätefingerabdruck und App-Version | Unverschlüsselt | Unser Server. Das Profil ist öffentlich, wenn die Bibliothek im Verzeichnis steht | Solange das Gerät angemeldet ist |
| Verzeichnis: Liste der geteilten Bücher | ISBN, Titel, Autor | Für Ihre Follower verschlüsselt; unverschlüsselt, wenn die Bibliothek ohne Zustimmung veröffentlicht ist oder einer Ihrer Follower sie nicht entschlüsseln kann (zum Beispiel mit einer zu alten App-Version) | Verschlüsselt: Ihre Follower. Unverschlüsselt: unser Server, und alle, wenn die Bibliothek ohne Zustimmung veröffentlicht ist | Höchstens solange das Gerät angemeldet ist |
| Verzeichnis: Coverfotos | Die Cover Ihrer geteilten Bücher | Für Ihre Follower verschlüsselt; unverschlüsselt, wenn die Bibliothek ohne Zustimmung veröffentlicht ist oder einer Ihrer Follower oder verbundenen Kontakte sie nicht entschlüsseln kann (zum Beispiel mit einer zu alten App-Version oder als verbundener Kontakt, der die Online-Dienste nicht nutzt) | Verschlüsselt: Ihre Follower; unser Server sieht nur, welche Bücher ein Foto haben, deren Größe und das Sendedatum. Unverschlüsselt: unser Server, und alle, da sie als öffentliche Bilder ausgeliefert werden | Höchstens solange das Gerät angemeldet ist |
| Verzeichnis: Ausleihanfragen | Beide Bibliotheken, die ISBN und der Titel | ISBN und Titel für beide Bibliotheken verschlüsselt, wenn beide Apps es unterstützen (1.6.0 oder neuer); sonst unverschlüsselt | Beide Bibliotheken. Unser Server: beide Bibliotheken, die Daten und die Antwort, dazu ISBN und Titel, wenn die Anfrage unverschlüsselt läuft | Innerhalb von 24 Stunden nach den 30 Tagen gelöscht |
| Verschlüsseltes Konto | E-Mail-Adresse; Inhalt der Bibliothek; Geräteliste | E-Mail unverschlüsselt; Inhalt Ende-zu-Ende verschlüsselt; Liste signiert, nicht verschlüsselt | E-Mail, Gerätenamen und öffentliche Schlüssel: unser Server. Inhalt: nur Sie | Solange das Konto besteht |

## Die Berechtigungen der App

Zwei Android-Berechtigungen gelten dem System als "gefährlich". Wofür sie da sind:

**Kamera.** Das Scannen von Barcodes, um ein Buch zu erfassen, und das Lesen der QR-Codes zum Koppeln von Bibliotheken.

**Mikrofon.** Nur eine einzige Funktion: eine Lesenotiz oder ein Zitat diktieren, statt es zu tippen. Die Mikrofon-Schaltfläche erscheint in den Notizfeldern. Die Berechtigung steht im Manifest der App, angefragt wird sie aber erst bei der ersten Nutzung dieser Schaltfläche: Wer nie diktiert, wird nie gefragt.

Die App zeichnet keinen Ton auf und speichert keinen. Nur der erkannte Text landet im Notizfeld. Die Umwandlung von Sprache in Text übernimmt dagegen das Betriebssystem: Die App nutzt die Spracherkennung, die das Gerät bereitstellt. Diese Verarbeitung hängt somit von Ihrem Gerät und dessen Einstellungen ab und liegt außerhalb der App. Deshalb lässt sich das Diktat abschalten: Ausschalten in den Einstellungen entfernt die Mikrofon-Schaltfläche. Standardmäßig ist es aktiv, außer im Buchhändler-Profil.

## Eine unabhängige Prüfung

Exodus Privacy untersucht Tracker und Berechtigungen von Android-Apps. Der Bericht zu BiblioGenius ist öffentlich: [zum Bericht von Exodus Privacy](https://reports.exodus-privacy.eu.org/de/reports/com.bibliogenius.app/latest/).


## Bestimmen, was andere sehen

Jedes Buch hat die Option "Privates Buch": Ein privates Buch bleibt in Ihrer Bibliothek, taucht aber nie bei anderen auf, weder in Ihrem öffentlichen Profil noch in den Suchen im Netzwerk. Die Option wird standardmäßig angeboten; wenn Sie sie nicht sehen, aktivieren Sie "Private Bücher" in den Einstellungen.

Um es zu prüfen statt zu glauben, öffnen Sie **„Was andere Bibliotheken sehen“**: Diese Liste ist genau die Antwort, die Ihr Gerät einer Bibliothek schickt, die Ihren Katalog durchsieht, erzeugt vom selben Code, ohne kosmetische Neuberechnung.

{{video:private-book}}

## Sicherungen

Sie können Ihre Daten jederzeit unter **Einstellungen > Sicherung und Wiederherstellung** herausholen: portabler Export, CSV-Export für die Tabellenkalkulation oder ein wiederherstellbares verschlüsseltes Archiv. Siehe [Sichern und exportieren](../../en/docs/export-backup.html) (auf Englisch).

## Verschlüsselung

Der Austausch mit einer verbundenen Bibliothek läuft zuerst über einen Ende-zu-Ende verschlüsselten Kanal, im WLAN wie über das Relais. Der Inhalt des verschlüsselten Kontos und die vollständigen Sicherungen sind mit einem Schlüssel aus Ihrer Passphrase oder Ihrem Wiederherstellungscode verschlüsselt: Wir können sie nicht lesen.

Nicht Ende-zu-Ende verschlüsselt sind: die erste Verbindungsanfrage, der geteilte Katalog, den ein nicht verbundenes Gerät im WLAN liest (wenn Sie es erlauben, oder vor Version 1.7.0), und die Bücherliste einer Bibliothek, die ohne Zustimmung veröffentlicht ist. An das Verzeichnis gesendete Coverfotos und Ausleihanfragen über das Verzeichnis sind nur in den oben beschriebenen Fällen verschlüsselt. Die Tabelle "Wer sieht was" oben sagt, wer sie lesen kann.

## Meine Daten löschen

Auf dem Gerät können Sie in den Einstellungen Ihre Bücher löschen oder ganz von vorn anfangen. Für die Löschung eines Online-Kontos folgen Sie dem Ablauf auf der Seite [Datenlöschung](../data-deletion.html).
