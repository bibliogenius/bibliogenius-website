---
title: Where is my data stored
description: BiblioGenius is local first: your library lives on your device, and this page states exactly what leaves it, when, and where it goes.
order: 12
group: data
---

BiblioGenius is local-first: your library lives in a database on your device, and the app works with no account and no connection. This page says exactly what leaves the device, when, where to, and who can read it.

## On your device

Your books, shelves, collections, tags, copies, loans and contacts are stored locally. You can use the whole app offline: add books by hand, organize them, track your reading.

## What leaves the device, and when

- **Searches in external catalogues.** When you scan an ISBN or search for a title, the query goes out to the enabled sources (BnF, OpenLibrary, Inventaire and others). Those sources therefore see what you are looking for. Since version 1.7.1, an ISBN starting with 978-3, 978-84 or 978-91 is also sent to the corresponding national library: the Deutsche Nationalbibliothek (DNB), the Biblioteca Nacional de España (BNE) or LIBRIS in Sweden. It receives nothing but that ISBN. You choose which ones to query in Settings > Search sources.
- **Covers and metadata** are downloaded from those same sources, then kept on your device.
- **Reading suggestions.** At start-up, if you have at least five books read, in progress, rated or in your favourites, the app may send our server, at most once a day for each series or author, one to three ISBNs of your books (private books included), the series or author name and your languages, without any identifier of your library. It does the same when you open an author's page. The server passes the lookup on to Wikidata and Inventaire. The start-up requests need no action on your part.
- **The Wi-Fi network.** On the same network, other devices can see, unencrypted, even if they are not connected to your library, its name and, if games are turned on, your best scores. Since version 1.7.0, they can only read your shared catalogue if you turn on **Settings > Sharing and network > Local network > Show my catalogue before connecting**, off by default. It is then served to them unencrypted, with its covers and the books you wish for, but without your private books, and without your notes, ratings, prices or reading status. With an older version of the app, that catalogue stays readable by any device on the network.
- **Sharing with your contacts.** With a connected library, the exchange goes first through an end-to-end encrypted channel. On a local Wi-Fi network it happens directly between the devices; if your device is registered on our server, short encrypted notices also report your catalogue changes through the relay. Remotely, the exchange goes through a relay on our server, which cannot read its content. Only the initial connection request goes through it unencrypted: your library's name, its identifiers and its public keys.
- **Registering on our server.** The online features (exchanging with your contacts at a distance, following a library, the directory, the encrypted account) need the device to be registered on our server. The app asks you at the first action that needs it. If you already used one of these features before the app asked, your agreement is inferred from that use. Registration sends your library's profile, the device model, the app version, a device fingerprint (a hashed form of an identifier provided by the system), your follows, the list of your shared books and their cover photos. The table below says who can read them; the [Data deletion](../data-deletion.html) page explains how to ask for their deletion.
- **The online directory**, if you enable "Make me visible to other libraries". You can require your approval before a new follower reaches your shared books. Your city stays a local preference until you choose to share it.
- **Borrow requests through the directory.** A request sent to a library of the directory goes through our server. When the apps of both libraries support it (version 1.6.0 or later), the ISBN and the title of the book are encrypted for both libraries: our server does not read them, but it still sees both libraries, the dates and the answer. Otherwise the request goes through unencrypted: both libraries, the ISBN and the title of the book. It expires 30 days after it was sent, whether or not it was answered, then it is deleted within 24 hours. It is deleted sooner if either library withdraws its registration.
- **The encrypted account**, if you create one. The server stores your email address, the content of your library as encrypted blocks it cannot read, and the list of the account's devices (each device's name and public keys), signed but not encrypted. See [Encrypted account and multiple devices](account-sync.html).

Start-up suggestions and what devices on the same Wi-Fi can see (name, scores) need no action on your part. Everything else only leaves after a choice you make. Like any server, ours sees the IP address of the devices that contact it.

## Who sees what

| Channel | What goes through | In what form | Who can read it | For how long |
|---|---|---|---|---|
| Search sources (BnF, DNB, BNE, LIBRIS, OpenLibrary, Inventaire...) | The ISBN or the words searched | Unencrypted | Those sources | Under their own rules |
| Reading suggestions | One to three ISBNs per series or author (private books included), its name, your languages | Unencrypted, without a library identifier | Our server, then Wikidata and Inventaire | ISBNs received and answers kept 30 days at most, not linked to your device |
| Wi-Fi network, device not connected to you | Library name, best game scores; shared catalogue and covers only if "Show my catalogue before connecting" is on (off by default since 1.7.0) | Unencrypted | Any device on the same network | Whatever that device keeps |
| Connected contacts (Wi-Fi or relay) | Shared catalogue, loans, messages | End-to-end encrypted, except the initial connection request; on Wi-Fi, the shared catalogue is readable unencrypted only if you chose so (row above) | Your contacts. The relay sees the initial connection request, and the size and time of other messages | 7 days at most on the relay |
| Directory: profile and follows | Name, description, avatar, website, number of books, city if you share it; who follows whom; device model, device fingerprint and app version | Unencrypted | Our server. The profile is public if the library is in the directory | As long as the device is registered |
| Directory: list of shared books | ISBN, title, author | Encrypted for your followers; unencrypted if the library is published without approval, or if one of your followers cannot decrypt it (an app version that is too old, for example) | Encrypted: your followers. Unencrypted: our server, and everyone if the library is published without approval | As long as the device is registered, at most |
| Directory: cover photos | The covers of your shared books | Encrypted for your followers; unencrypted if the library is published without approval, or if one of your followers or connected contacts cannot decrypt them (an app version that is too old, or a connected contact who does not use the online services, for example) | Encrypted: your followers; our server only sees which books have a photo, their size and when they were sent. Unencrypted: our server, and everyone, as they are served as public images | As long as the device is registered, at most |
| Directory: borrow requests | Both libraries, the ISBN and the title | ISBN and title encrypted for both libraries if both their apps support it (1.6.0 or later); otherwise unencrypted | Both libraries. Our server: both libraries, the dates and the answer, plus the ISBN and the title when the request goes through unencrypted | Deleted within 24 hours after its 30 days |
| Encrypted account | Email address; content of the library; list of devices | Email unencrypted; content end-to-end encrypted; list signed, not encrypted | Email, device names and public keys: our server. Content: you alone | As long as the account exists |

## The app's permissions

Two Android permissions are classified as "dangerous" by the system. Here is what they are for.

**Camera.** Scanning barcodes to add a book, and reading the pairing QR codes between libraries.

**Microphone.** One function only: dictating a reading note or a quote instead of typing it. The microphone button appears in note fields. The permission is declared in the app manifest, but it is only requested the first time you use that button: if you never dictate, the app never asks.

The app records no audio and keeps none. Only the recognized text is inserted into the note field. Turning speech into text, however, is done by the operating system: the app uses the speech recognition the device provides. That processing therefore depends on your device and its settings, and it is outside the app's hands. This is why dictation can be switched off: turning it off in the settings removes the microphone button. It is on by default, except on the bookseller profile.

## An independent audit

Exodus Privacy analyses the trackers and permissions of Android apps. Its report on BiblioGenius is public: [see the Exodus Privacy report](https://reports.exodus-privacy.eu.org/en/reports/com.bibliogenius.app/latest/).


## Choosing what others see

Each book has a "Private book" option: a private book stays in your library but never shows up to others, neither on your public profile nor in network searches. The option is offered by default; if you do not see it, enable "Private books" in the settings.

To check rather than trust, open **"What other libraries see"**: this list is the exact answer your device sends to a library browsing your catalogue, produced by the same code, with no cosmetic recomputation.

{{video:private-book}}

## Backups

You can take your data out at any time from **Settings > Backup and recovery**: portable export, CSV export readable in a spreadsheet, or a restorable encrypted archive. See [Exporting and backing up](export-backup.html).

## Encryption

Exchanges with a connected library go first through an end-to-end encrypted channel, on Wi-Fi as through the relay. The content of the encrypted account and full backups are encrypted with a key derived from your passphrase or your recovery code: we cannot read them.

Not end-to-end encrypted: the initial connection request, the shared catalogue read on Wi-Fi by a device that is not connected to you (when you allow it, or before version 1.7.0), and the book list of a library published without approval. Cover photos sent to the directory and borrow requests made through the directory are encrypted only in the cases described above. The "Who sees what" table above says who can read them.

## Deleting my data

On the device, the settings let you erase your books or start over. To delete an online account, follow the procedure on the [Data deletion](../data-deletion.html) page.
