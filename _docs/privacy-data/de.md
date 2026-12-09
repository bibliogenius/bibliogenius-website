---
title: Wo meine Daten gespeichert sind
description: Was auf Ihrem Gerät bleibt, was es verlässt und wie Sie die Kontrolle behalten
order: 12
group: data
---

BiblioGenius ist local-first: Ihre Bibliothek liegt in einer Datenbank auf Ihrem Gerät, und die App funktioniert ohne Konto und ohne Verbindung. Was das Gerät verlässt, verlässt es, weil Sie es verlangt haben, und diese Seite sagt genau was, wann und wohin.

## Auf Ihrem Gerät

Ihre Bücher, Regale, Sammlungen, Schlagwörter, Exemplare, Ausleihen und Kontakte liegen lokal. Sie können die gesamte App offline nutzen: Bücher von Hand erfassen, ordnen, Ihre Lektüre verfolgen.

## Was das Gerät verlässt, und wann

- **Die Suchen in externen Katalogen.** Wenn Sie eine ISBN scannen oder nach einem Titel suchen, geht die Anfrage an die aktivierten Quellen (BNF, OpenLibrary, Inventaire und weitere). Diese Quellen sehen also, wonach Sie suchen. Welche abgefragt werden, bestimmen Sie unter Einstellungen > Suchquellen.
- **Cover und Metadaten** werden von denselben Quellen geladen und bleiben danach auf Ihrem Gerät.
- **Das Teilen mit Ihren Kontakten.** Wenn eine verbundene Bibliothek Ihren Katalog durchsieht, antwortet Ihr Gerät ihr direkt, Ende-zu-Ende verschlüsselt. Im lokalen WLAN verlässt der Austausch dieses Netz nicht. Aus der Ferne läuft er über ein Relais, das ausschließlich verschlüsselte Daten sieht.
- **Das Online-Verzeichnis**, wenn Sie es mit "Meine Bibliothek für andere Bibliotheken sichtbar machen" einschalten. Sie können Ihre Zustimmung verlangen, bevor ein neuer Follower Ihre geteilten Bücher erreicht. Ihre Stadt bleibt eine lokale Einstellung, solange Sie sie nicht teilen möchten.
- **Das verschlüsselte Konto**, wenn Sie eines anlegen. Der Server speichert dann nur verschlüsselte Blöcke, für ihn unlesbar. Siehe [Verschlüsseltes Konto und mehrere Geräte](../../en/docs/account-sync.html) (auf Englisch).

Nichts davon wird für Sie eingeschaltet.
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

Der Austausch zwischen Bibliotheken ist Ende-zu-Ende verschlüsselt. Das verschlüsselte Konto und die vollständigen Sicherungen ebenfalls, mit einem Schlüssel aus Ihrer Passphrase: Wir haben keine technische Möglichkeit, Ihre Daten zu lesen.

## Meine Daten löschen

Auf dem Gerät können Sie in den Einstellungen Ihre Bücher löschen oder ganz von vorn anfangen. Für die Löschung eines Online-Kontos folgen Sie dem Ablauf auf der Seite [Datenlöschung](../data-deletion.html).
