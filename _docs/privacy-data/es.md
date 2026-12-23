---
title: Dónde se guardan mis datos
description: Lo que se queda en tu dispositivo, lo que sale de él y cómo mantienes el control
order: 12
group: data
---

BiblioGenius es local primero: tu biblioteca vive en una base de datos de tu dispositivo, y la aplicación funciona sin cuenta y sin conexión. Esta página dice exactamente qué sale del dispositivo, cuándo, hacia dónde y quién puede leerlo.

## En tu dispositivo

Tus libros, estanterías, colecciones, etiquetas, ejemplares, préstamos y contactos se guardan en local. Puedes usar toda la aplicación sin conexión: añadir libros a mano, organizarlos, seguir tus lecturas.

## Lo que sale del dispositivo, y cuándo

- **Las búsquedas en catálogos externos.** Cuando escaneas un ISBN o buscas un título, la consulta sale hacia las fuentes activadas (BNF, OpenLibrary, Inventaire y otras). Esas fuentes ven, por tanto, lo que buscas. Desde la versión 1.7.1, un ISBN que empieza por 978-3, 978-84 o 978-91 se envía también a la biblioteca nacional correspondiente: la Deutsche Nationalbibliothek (DNB), la Biblioteca Nacional de España (BNE) o LIBRIS en Suecia. Solo recibe ese ISBN. Tú eliges cuáles consultar en Configuración > Fuentes de búsqueda.
- **Las portadas y los metadatos** se descargan de esas mismas fuentes y luego se quedan en tu dispositivo.
- **Las sugerencias de lectura.** Al arrancar, si tienes al menos cinco libros leídos, en curso, valorados o favoritos, la aplicación puede enviar a nuestro servidor, como máximo una vez al día por cada serie o autor, de uno a tres ISBN de tus libros (libros privados incluidos), el nombre de la serie o del autor y tus idiomas, sin ningún identificador de tu biblioteca. Hace lo mismo cuando abres la página de un autor. El servidor transmite la búsqueda a Wikidata y a Inventaire. Los envíos del arranque no requieren ninguna acción por tu parte.
- **La red wifi.** En la misma red, los demás dispositivos ven sin cifrar, aunque no estén conectados a tu biblioteca, su nombre y, si los juegos están activados, tus mejores puntuaciones. Desde la versión 1.7.0, solo leen tu catálogo compartido si activas **Configuración > Compartir y red > Red local > Mostrar mi catálogo antes de conectar**, desactivado por defecto. Entonces se les sirve sin cifrar, con sus portadas y los libros que deseas, pero sin tus libros privados, ni tus notas, valoraciones, precios o estado de lectura. Con una versión anterior de la aplicación, ese catálogo sigue siendo legible por cualquier dispositivo de la red.
- **Lo que compartes con tus contactos.** Con una biblioteca conectada, el intercambio pasa primero por un canal cifrado de extremo a extremo. En una red wifi local se hace directamente entre los dispositivos; si tu dispositivo está inscrito en nuestro servidor, unos avisos cortos y cifrados señalan además tus cambios de catálogo a través del relé. A distancia, el intercambio pasa por un relé de nuestro servidor, que no puede leer su contenido. Solo la solicitud de conexión inicial pasa por él sin cifrar: el nombre de tu biblioteca, sus identificadores y sus claves públicas.
- **La inscripción en nuestro servidor.** Las funciones en línea (intercambiar a distancia con tus contactos, seguir una biblioteca, el directorio, la cuenta cifrada) requieren inscribir el dispositivo en nuestro servidor. La aplicación te lo pregunta en la primera acción que lo necesita. Si ya usabas una de estas funciones antes de que la aplicación lo preguntara, tu acuerdo se deduce de ese uso. La inscripción envía el perfil de tu biblioteca, el modelo del dispositivo, la versión de la aplicación, una huella del dispositivo (forma resumida de un identificador que proporciona el sistema), tus seguimientos, la lista de tus libros compartidos y sus fotos de portada. La tabla de abajo dice quién puede leerlos; la página [Eliminación de datos](../data-deletion.html) explica cómo pedir su eliminación.
- **El directorio en línea**, si lo activas con "Hacer visible mi biblioteca para otras bibliotecas". Puedes exigir tu aprobación antes de que un nuevo seguidor acceda a tus libros compartidos. Tu ciudad sigue siendo una preferencia local mientras no elijas compartirla.
- **Las solicitudes de préstamo a través del directorio.** Una solicitud enviada a una biblioteca del directorio pasa por nuestro servidor. Cuando las aplicaciones de las dos bibliotecas lo permiten (versión 1.6.0 o posterior), el ISBN y el título del libro van cifrados para las dos bibliotecas: nuestro servidor no los lee, pero sigue viendo las dos bibliotecas, las fechas y la respuesta. Si no, la solicitud pasa sin cifrar: las dos bibliotecas, el ISBN y el título del libro. Caduca 30 días después de su envío, haya recibido respuesta o no, y después se elimina en un plazo de 24 horas. Se elimina antes si una de las dos bibliotecas retira su inscripción.
- **La cuenta cifrada**, si creas una. El servidor guarda tu dirección de correo electrónico, el contenido de tu biblioteca en bloques cifrados que no puede leer y la lista de los dispositivos de la cuenta (el nombre de cada dispositivo y sus claves públicas), firmada pero no cifrada. Consulta [Cuenta cifrada y varios dispositivos](../../en/docs/account-sync.html) (en inglés).

Las sugerencias del arranque y lo que ven los dispositivos de la misma wifi (nombre, puntuaciones) no requieren ninguna acción por tu parte. Lo demás solo sale después de una elección tuya. Como cualquier servidor, el nuestro ve la dirección IP de los dispositivos que lo contactan.

## Quién ve qué

| Canal | Qué pasa | En qué forma | Quién puede leerlo | Durante cuánto tiempo |
|---|---|---|---|---|
| Fuentes de búsqueda (BNF, DNB, BNE, LIBRIS, OpenLibrary, Inventaire...) | El ISBN o las palabras buscadas | Sin cifrar | Esas fuentes | Según sus propias reglas |
| Sugerencias de lectura | De uno a tres ISBN por serie o autor (libros privados incluidos), su nombre, tus idiomas | Sin cifrar, sin identificador de biblioteca | Nuestro servidor, y después Wikidata e Inventaire | ISBN recibidos y respuestas guardados 30 días como máximo, sin vínculo con tu dispositivo |
| Red wifi, dispositivo no conectado | Nombre de la biblioteca, mejores puntuaciones en los juegos; catálogo compartido y portadas solo si "Mostrar mi catálogo antes de conectar" está activado (desactivado por defecto desde la 1.7.0) | Sin cifrar | Cualquier dispositivo de la misma red | Lo que ese dispositivo conserve |
| Contactos conectados (wifi o relé) | Catálogo compartido, préstamos, mensajes | Cifrado de extremo a extremo, salvo la solicitud de conexión inicial; por wifi, el catálogo compartido solo es legible sin cifrar si así lo elegiste (fila anterior) | Tus contactos. El relé ve la solicitud de conexión inicial, y el tamaño y la hora de los demás mensajes | 7 días como máximo en el relé |
| Directorio: perfil y seguimientos | Nombre, descripción, avatar, sitio web, número de libros, ciudad si la compartes; quién sigue a quién; modelo, huella del dispositivo y versión de la aplicación | Sin cifrar | Nuestro servidor. El perfil es público si la biblioteca está en el directorio | Mientras el dispositivo esté inscrito |
| Directorio: lista de libros compartidos | ISBN, título, autor | Cifrada para tus seguidores; sin cifrar si la biblioteca está publicada sin aprobación, o si uno de tus seguidores no puede descifrarla (por ejemplo, una versión demasiado antigua de la aplicación) | Cifrada: tus seguidores. Sin cifrar: nuestro servidor, y todo el mundo si la biblioteca está publicada sin aprobación | Mientras el dispositivo esté inscrito, como máximo |
| Directorio: fotos de portada | Las portadas de tus libros compartidos | Cifradas para tus seguidores; sin cifrar si la biblioteca está publicada sin aprobación, o si uno de tus seguidores o contactos conectados no puede descifrarlas (por ejemplo, una versión demasiado antigua de la aplicación, o un contacto conectado que no usa los servicios en línea) | Cifradas: tus seguidores; nuestro servidor solo ve qué libros tienen foto, su tamaño y la fecha de envío. Sin cifrar: nuestro servidor, y todo el mundo, ya que se sirven como imágenes públicas | Mientras el dispositivo esté inscrito, como máximo |
| Directorio: solicitudes de préstamo | Las dos bibliotecas, el ISBN y el título | ISBN y título cifrados para las dos bibliotecas si sus dos aplicaciones lo permiten (1.6.0 o posterior); si no, sin cifrar | Las dos bibliotecas. Nuestro servidor: las dos bibliotecas, las fechas y la respuesta, además del ISBN y el título cuando la solicitud pasa sin cifrar | Se elimina en las 24 horas siguientes a sus 30 días |
| Cuenta cifrada | Correo electrónico; contenido de la biblioteca; lista de dispositivos | Correo sin cifrar; contenido cifrado de extremo a extremo; lista firmada, no cifrada | Correo, nombres y claves públicas de los dispositivos: nuestro servidor. Contenido: solo tú | Mientras exista la cuenta |

## Los permisos de la aplicación

Dos permisos de Android están clasificados como "peligrosos" por el sistema. Esto es para lo que sirven.

**Cámara.** El escaneo de códigos de barras para añadir un libro, y la lectura de los códigos QR de emparejamiento entre bibliotecas.

**Micrófono.** Una sola función: dictar una nota de lectura o una cita en lugar de escribirla. El botón de micrófono aparece en los campos de notas. El permiso está declarado en el manifiesto de la aplicación, pero solo se pide la primera vez que usas ese botón: si nunca dictas, la aplicación nunca te lo pide.

La aplicación no graba ningún sonido ni conserva ninguno. Solo el texto reconocido se inserta en el campo de nota. La conversión de voz a texto, en cambio, la hace el sistema operativo: la aplicación usa el reconocimiento de voz que proporciona el dispositivo. Ese tratamiento depende, por tanto, de tu dispositivo y de su configuración, y queda fuera del alcance de la aplicación. Por eso el dictado se puede desactivar: apagarlo en los Ajustes retira el botón de micrófono. Está activo por defecto, salvo en el perfil de librero.

## Una auditoría independiente

Exodus Privacy analiza los rastreadores y los permisos de las aplicaciones Android. Su informe sobre BiblioGenius es público: [ver el informe de Exodus Privacy](https://reports.exodus-privacy.eu.org/es/reports/com.bibliogenius.app/latest/).


## Elegir lo que ven los demás

Cada libro tiene una opción "Libro privado": un libro privado se queda en tu biblioteca pero nunca aparece ante los demás, ni en tu perfil público ni en las búsquedas de la red. La opción se ofrece por defecto; si no la ves, activa "Libros privados" en la configuración.

Para comprobarlo en vez de fiarte, abre **«Lo que ven las otras bibliotecas»**: esa lista es la respuesta exacta que tu dispositivo envía a una biblioteca que consulta tu catálogo, producida por el mismo código, sin ningún recálculo de fachada.

{{video:private-book}}

## Copias de seguridad

Puedes sacar tus datos cuando quieras desde **Configuración > Copia de seguridad y recuperación**: exportación portátil, exportación CSV legible en una hoja de cálculo, o archivo cifrado restaurable. Consulta [Guardar y exportar](../../en/docs/export-backup.html) (en inglés).

## Cifrado

Los intercambios con una biblioteca conectada pasan primero por un canal cifrado de extremo a extremo, por wifi como por el relé. El contenido de la cuenta cifrada y las copias completas están cifrados con una clave derivada de tu frase secreta o de tu código de recuperación: no podemos leerlos.

No están cifrados de extremo a extremo: la solicitud de conexión inicial, el catálogo compartido leído por wifi por un dispositivo no conectado (cuando lo permites, o antes de la versión 1.7.0) y la lista de libros de una biblioteca publicada sin aprobación. Las fotos de portada enviadas al directorio y las solicitudes de préstamo a través del directorio solo van cifradas en los casos descritos más arriba. La tabla "Quién ve qué" de arriba dice quién puede leerlos.

## Borrar mis datos

En el dispositivo, la configuración permite borrar tus libros o empezar de cero. Para eliminar una cuenta en línea, sigue el procedimiento descrito en la página [Eliminación de datos](../data-deletion.html).
