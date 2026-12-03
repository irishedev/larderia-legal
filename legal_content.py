"""Source text for the legal pages. Edit here, then run `python3 generate_pages.py`.

Do not edit the generated HTML by hand: the next generation overwrites it.
Each page is {"html_lang", "title", "updated", "sections": [{"heading", "blocks"}]}.
Blocks: P(html), UL([item_html, ...]), OL([item_html, ...]), CTA(label, subject).
Placeholders: {privacy_url}, {delete_data_url}.
"""

from __future__ import annotations

EMAIL = "support@cairn-studio.com"
MAILTO = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'
CONTAINER = "<code>iCloud.com.cairnstudio.larderia</code>"


def P(html: str) -> dict:
    return {"type": "p", "html": f"<p>{html}</p>"}


def UL(items: list[str]) -> dict:
    return {"type": "ul", "items": items}


def OL(items: list[str]) -> dict:
    return {"type": "ol", "items": items}


def S(heading: str, *blocks: dict) -> dict:
    return {"heading": heading, "blocks": list(blocks)}


def CTA(label: str, subject: str) -> dict:
    return {
        "type": "p",
        "html": f'<p><a class="cta" href="mailto:{EMAIL}?subject={subject}">{label}</a></p>',
    }


PRIVACY_PAGES: dict[str, dict] = {}
DELETE_DATA_PAGES: dict[str, dict] = {}

# --------------------------------------------------------------------------
# English (source; translations below follow it section by section)
# --------------------------------------------------------------------------

PRIVACY_PAGES["en"] = {
    "html_lang": "en",
    "title": "Larderia Privacy Policy",
    "updated": "Last updated: December 2, 2026",
    "sections": [
        S(
            "Overview",
            P("Cairn Studio (“we”, “us”) operates the Larderia mobile app. Larderia helps households track food inventory. Your inventory is stored on your device. Larderia has no accounts and no Cairn Studio cloud. You can optionally copy a snapshot of your on-device data to your iCloud Drive so you can restore it on another of your devices."),
            P(f"Contact: {MAILTO}"),
        ),
        S(
            "Data the app stores on your device",
            P("Cairn Studio does not collect your data: nothing you enter in Larderia is sent to us. The app keeps the following on your device. A few optional features send specific information to other services, as noted below."),
            UL([
                "<strong>Inventory data</strong> — items, quantities, storage locations, consumption and waste logs, prices, categories, allergens, nutrition preferences, and item photos you add. This stays on your device unless you export a backup file or turn on iCloud backup.",
                "<strong>Household data</strong> — household name, address (if you provide it), and the people you add to your household on this device.",
                "<strong>Camera (optional)</strong> — used only to scan barcodes, read nutrition labels, and read store receipts. Images, and receipt PDFs you choose, are processed on your device and are not kept or sent anywhere.",
                "<strong>Product images</strong> — when you scan a barcode, a product thumbnail from Open Food Facts may be saved on your device with the item. It is included in a backup you export and in your iCloud backup if you turn those on. We do not store it on our servers.",
                "<strong>Notifications</strong> — reminders are scheduled on your device. We do not use a cloud messaging service.",
                "<strong>Health data (optional)</strong> — if you turn it on, nutrition from the meals you log is written to Apple Health or Health Connect on your device.",
                "<strong>Location and address lookup (optional)</strong> — used only to help set your household address when you choose to. When you search for an address or use your current location, the address text or your position is sent to your phone’s built-in geocoding service (Apple on iPhone, Google on Android) to find matching addresses. We do not receive it.",
            ]),
        ),
        S(
            "How the app uses your data",
            P("Your data is used on your device to provide inventory tracking, reports, reminders, and optional health export. We do not receive it and we do not sell personal information."),
        ),
        S(
            "Where data is stored",
            UL([
                "<strong>On this device</strong> — inventory and settings are stored in the app on your phone. Your operating system may include app data in device backups (for example iCloud Backup or Android Auto Backup).",
                f"<strong>iCloud Drive (optional, iPhone)</strong> — if you turn on iCloud backup in Settings, Larderia keeps one snapshot of your data, including item photos, in its private iCloud container {CONTAINER}. A new install can restore it automatically, and you can also restore it from Settings. Apple stores it under your Apple ID; we cannot access it. You can turn the setting off at any time.",
                "<strong>Backups you export</strong> — if you export a backup from Settings, that file is yours to store or share. We do not receive a copy unless you email it to us.",
            ]),
        ),
        S(
            "Crash reports, diagnostics, and analytics",
            P("Larderia contains no crash reporting, performance tracing, or analytics. If the app crashes, your device maker may collect a crash log according to your system settings."),
        ),
        S(
            "Third-party services",
            UL([
                "<strong>Open Food Facts</strong> — barcode product lookups. Only the barcode number is sent to look up product information; your inventory is not.",
                "<strong>Your phone’s geocoding service</strong> — address lookups, as described above.",
            ]),
        ),
        S(
            "Data retention and deletion",
            P("Data on your device stays until you uninstall the app or clear its storage. An iCloud backup stays in your iCloud until you delete it, and nutrition written to Apple Health or Health Connect stays there until you delete it in that app."),
            P(f'See <a href="{{delete_data_url}}">how to delete your data</a>, or email {MAILTO}.'),
        ),
        S(
            "Children’s privacy",
            P("Larderia is not directed to children under 13. We do not knowingly collect personal information from children under 13."),
        ),
        S(
            "Changes",
            P("We may update this policy from time to time. The “Last updated” date at the top of this page changes when we do."),
        ),
        S(
            "Contact",
            P(f"Questions about this policy: {MAILTO}"),
        ),
    ],
}

DELETE_DATA_PAGES["en"] = {
    "html_lang": "en",
    "title": "Delete your Larderia data",
    "updated": "Last updated: November 17, 2026",
    "sections": [
        S(
            "There is no account to delete",
            P("Larderia does not have accounts, and Cairn Studio does not hold a copy of your inventory. Everything is on your device, plus any backup you chose to make. You delete it yourself as described below."),
        ),
        S(
            "On your device",
            OL([
                "If you want to keep a copy, export a backup first: <strong>Settings</strong> → <strong>Back up &amp; restore</strong>.",
                "Uninstall Larderia, or clear its storage in your phone’s settings (Android).",
            ]),
            P("This removes your inventory, household, meal log, photos, and settings from the device."),
        ),
        S(
            "iCloud backup (iPhone)",
            P("If you turned on iCloud backup, a copy stays in your iCloud after you uninstall the app. To delete it:"),
            OL([
                "In Larderia, turn off <strong>iCloud backup</strong> in Settings (if the app is still installed).",
                "Open the iPhone <strong>Settings</strong> app → your name → <strong>iCloud</strong> → <strong>Manage Account Storage</strong>.",
                "Choose <strong>Larderia</strong> and tap <strong>Delete Data from iCloud</strong>.",
            ]),
        ),
        S(
            "Apple Health and Health Connect",
            P("If you turned on health export, nutrition from your meals was written to Apple Health or Health Connect. Uninstalling Larderia does not remove it. Delete it in the Health app (Apple Health) or in Health Connect."),
        ),
        S(
            "Backup files",
            P("Backup files you exported are yours. Delete them wherever you saved or shared them."),
        ),
        S(
            "Need help?",
            P("Email us and we will walk you through it. We do not have your data, so there is nothing to delete on our side unless you emailed us a backup file; we delete those on request."),
            CTA(f"Email {EMAIL}", "Larderia%20data%20deletion"),
            P('See our <a href="{privacy_url}">Privacy Policy</a> for how Larderia handles data.'),
        ),
    ],
}

# --------------------------------------------------------------------------
# Deutsch
# --------------------------------------------------------------------------

PRIVACY_PAGES["de"] = {
    "html_lang": "de",
    "title": "Larderia Datenschutzerklärung",
    "updated": "Zuletzt aktualisiert: 2. Dezember 2026",
    "sections": [
        S(
            "Überblick",
            P("Cairn Studio („wir“, „uns“) betreibt die mobile App Larderia. Larderia hilft Haushalten, ihre Lebensmittelvorräte zu verwalten. Dein Vorrat wird auf deinem Gerät gespeichert. Larderia hat keine Konten und keine Cairn-Studio-Cloud. Optional kannst du eine Kopie deiner Gerätedaten in deinem iCloud Drive ablegen, um sie auf einem anderen deiner Geräte wiederherzustellen."),
            P(f"Kontakt: {MAILTO}"),
        ),
        S(
            "Daten, die die App auf deinem Gerät speichert",
            P("Cairn Studio erfasst deine Daten nicht: Nichts, was du in Larderia eingibst, wird an uns gesendet. Die App speichert Folgendes auf deinem Gerät. Einige optionale Funktionen senden bestimmte Angaben an andere Dienste, wie unten beschrieben."),
            UL([
                "<strong>Vorratsdaten</strong> – Artikel, Mengen, Lagerorte, Verbrauchs- und Abfallprotokolle, Preise, Kategorien, Allergene, Ernährungsvorlieben und Fotos, die du hinzufügst. Sie bleiben auf deinem Gerät, sofern du keine Sicherungsdatei exportierst oder das iCloud-Backup einschaltest.",
                "<strong>Haushaltsdaten</strong> – Name des Haushalts, Adresse (falls angegeben) und die Personen, die du auf diesem Gerät zu deinem Haushalt hinzufügst.",
                "<strong>Kamera (optional)</strong> – nur zum Scannen von Barcodes, zum Lesen von Nährwerttabellen und zum Lesen von Kassenbons. Bilder und Kassenbon-PDFs, die du auswählst, werden auf deinem Gerät verarbeitet und weder gespeichert noch weitergegeben.",
                "<strong>Produktbilder</strong> – wenn du einen Barcode scannst, kann ein Produktbild von Open Food Facts mit dem Artikel auf deinem Gerät gespeichert werden. Es ist in exportierten Sicherungen und im iCloud-Backup enthalten, wenn du diese nutzt. Wir speichern es nicht auf unseren Servern.",
                "<strong>Benachrichtigungen</strong> – Erinnerungen werden auf deinem Gerät geplant. Wir nutzen keinen Cloud-Benachrichtigungsdienst.",
                "<strong>Gesundheitsdaten (optional)</strong> – wenn du es einschaltest, werden die Nährwerte deiner protokollierten Mahlzeiten in Apple Health oder Health Connect auf deinem Gerät geschrieben.",
                "<strong>Standort und Adresssuche (optional)</strong> – nur, um auf Wunsch die Adresse deines Haushalts festzulegen. Wenn du nach einer Adresse suchst oder deinen aktuellen Standort verwendest, wird der Adresstext oder deine Position an den integrierten Geokodierungsdienst deines Telefons gesendet (Apple auf dem iPhone, Google auf Android), um passende Adressen zu finden. Wir erhalten diese Daten nicht.",
            ]),
        ),
        S(
            "Wie die App deine Daten verwendet",
            P("Deine Daten werden auf deinem Gerät für die Vorratsverwaltung, Berichte, Erinnerungen und den optionalen Gesundheitsexport verwendet. Wir erhalten sie nicht und verkaufen keine personenbezogenen Daten."),
        ),
        S(
            "Wo Daten gespeichert werden",
            UL([
                "<strong>Auf diesem Gerät</strong> – Vorrat und Einstellungen werden in der App auf deinem Telefon gespeichert. Dein Betriebssystem kann App-Daten in Gerätesicherungen aufnehmen (zum Beispiel iCloud-Backup oder Android Auto Backup).",
                f"<strong>iCloud Drive (optional, iPhone)</strong> – wenn du in den Einstellungen das iCloud-Backup einschaltest, speichert Larderia eine Kopie deiner Daten einschließlich der Fotos in seinem privaten iCloud-Container {CONTAINER}. Eine neue Installation kann sie automatisch wiederherstellen; du kannst sie auch in den Einstellungen wiederherstellen. Apple speichert sie unter deiner Apple-ID; wir haben keinen Zugriff. Du kannst die Einstellung jederzeit ausschalten.",
                "<strong>Exportierte Sicherungen</strong> – wenn du in den Einstellungen eine Sicherung exportierst, gehört die Datei dir. Wir erhalten keine Kopie, es sei denn, du schickst sie uns per E-Mail.",
            ]),
        ),
        S(
            "Absturzberichte, Diagnose und Analyse",
            P("Larderia enthält keine Absturzberichte, keine Leistungsmessung und keine Analyse. Wenn die App abstürzt, kann der Hersteller deines Geräts je nach Systemeinstellungen ein Absturzprotokoll erfassen."),
        ),
        S(
            "Dienste Dritter",
            UL([
                "<strong>Open Food Facts</strong> – Produktsuche per Barcode. Gesendet wird nur die Barcode-Nummer, nicht dein Vorrat.",
                "<strong>Geokodierungsdienst deines Telefons</strong> – Adresssuche, wie oben beschrieben.",
            ]),
        ),
        S(
            "Aufbewahrung und Löschung",
            P("Daten auf deinem Gerät bleiben erhalten, bis du die App deinstallierst oder ihren Speicher löschst. Ein iCloud-Backup bleibt in deiner iCloud, bis du es löschst, und Nährwerte in Apple Health oder Health Connect bleiben dort, bis du sie in dieser App löschst."),
            P(f'Siehe <a href="{{delete_data_url}}">So löschst du deine Daten</a> oder schreib an {MAILTO}.'),
        ),
        S(
            "Datenschutz für Kinder",
            P("Larderia richtet sich nicht an Kinder unter 13 Jahren. Wir erfassen wissentlich keine personenbezogenen Daten von Kindern unter 13 Jahren."),
        ),
        S(
            "Änderungen",
            P("Wir können diese Erklärung von Zeit zu Zeit aktualisieren. Das Datum „Zuletzt aktualisiert“ oben auf dieser Seite ändert sich dann."),
        ),
        S(
            "Kontakt",
            P(f"Fragen zu dieser Erklärung: {MAILTO}"),
        ),
    ],
}

DELETE_DATA_PAGES["de"] = {
    "html_lang": "de",
    "title": "Deine Larderia-Daten löschen",
    "updated": "Zuletzt aktualisiert: 17. November 2026",
    "sections": [
        S(
            "Es gibt kein Konto zu löschen",
            P("Larderia hat keine Konten, und Cairn Studio besitzt keine Kopie deines Vorrats. Alles liegt auf deinem Gerät, dazu jede Sicherung, die du selbst angelegt hast. Du löschst es selbst, wie unten beschrieben."),
        ),
        S(
            "Auf deinem Gerät",
            OL([
                "Wenn du eine Kopie behalten möchtest, exportiere zuerst eine Sicherung: <strong>Einstellungen</strong> → <strong>Sichern &amp; wiederherstellen</strong>.",
                "Deinstalliere Larderia oder lösche den App-Speicher in den Einstellungen deines Telefons (Android).",
            ]),
            P("Damit werden Vorrat, Haushalt, Mahlzeitenprotokoll, Fotos und Einstellungen vom Gerät entfernt."),
        ),
        S(
            "iCloud-Backup (iPhone)",
            P("Wenn du das iCloud-Backup eingeschaltet hast, bleibt nach der Deinstallation eine Kopie in deiner iCloud. So löschst du sie:"),
            OL([
                "Schalte in Larderia unter Einstellungen das <strong>iCloud-Backup</strong> aus (falls die App noch installiert ist).",
                "Öffne auf dem iPhone die App <strong>Einstellungen</strong> → dein Name → <strong>iCloud</strong> → <strong>Accountspeicher verwalten</strong>.",
                "Wähle <strong>Larderia</strong> und tippe auf <strong>Daten aus iCloud löschen</strong>.",
            ]),
        ),
        S(
            "Apple Health und Health Connect",
            P("Wenn du den Gesundheitsexport eingeschaltet hast, wurden Nährwerte deiner Mahlzeiten in Apple Health oder Health Connect geschrieben. Die Deinstallation von Larderia entfernt sie nicht. Lösche sie in der Health-App (Apple Health) oder in Health Connect."),
        ),
        S(
            "Sicherungsdateien",
            P("Exportierte Sicherungsdateien gehören dir. Lösche sie dort, wo du sie gespeichert oder geteilt hast."),
        ),
        S(
            "Brauchst du Hilfe?",
            P("Schreib uns, und wir helfen dir. Wir haben deine Daten nicht, also gibt es bei uns nichts zu löschen – es sei denn, du hast uns eine Sicherungsdatei geschickt; diese löschen wir auf Anfrage."),
            CTA(f"E-Mail an {EMAIL}", "Larderia%20Datenl%C3%B6schung"),
            P('In unserer <a href="{privacy_url}">Datenschutzerklärung</a> steht, wie Larderia mit Daten umgeht.'),
        ),
    ],
}

# --------------------------------------------------------------------------
# Español
# --------------------------------------------------------------------------

PRIVACY_PAGES["es"] = {
    "html_lang": "es",
    "title": "Política de privacidad de Larderia",
    "updated": "Última actualización: 2 de diciembre de 2026",
    "sections": [
        S(
            "Resumen",
            P("Cairn Studio («nosotros») gestiona la app móvil Larderia. Larderia ayuda a los hogares a llevar el control de su despensa. Tu inventario se guarda en tu dispositivo. Larderia no tiene cuentas ni una nube de Cairn Studio. Si quieres, puedes guardar una copia de los datos del dispositivo en tu iCloud Drive para restaurarla en otro de tus dispositivos."),
            P(f"Contacto: {MAILTO}"),
        ),
        S(
            "Datos que la app guarda en tu dispositivo",
            P("Cairn Studio no recopila tus datos: nada de lo que introduces en Larderia se nos envía. La app guarda lo siguiente en tu dispositivo. Algunas funciones opcionales envían información concreta a otros servicios, como se indica más abajo."),
            UL([
                "<strong>Datos del inventario</strong>: artículos, cantidades, ubicaciones, registros de consumo y desperdicio, precios, categorías, alérgenos, preferencias de nutrición y las fotos que añadas. Se quedan en tu dispositivo salvo que exportes una copia de seguridad o actives la copia de seguridad en iCloud.",
                "<strong>Datos del hogar</strong>: nombre del hogar, dirección (si la indicas) y las personas que añades a tu hogar en este dispositivo.",
                "<strong>Cámara (opcional)</strong>: solo para escanear códigos de barras, leer etiquetas nutricionales y leer tickets de compra. Las imágenes y los PDF de tickets que elijas se procesan en tu dispositivo y no se guardan ni se envían a ningún sitio.",
                "<strong>Imágenes de productos</strong>: al escanear un código de barras, puede guardarse en tu dispositivo una miniatura del producto de Open Food Facts junto al artículo. Se incluye en las copias de seguridad que exportes y en la copia de seguridad en iCloud si las usas. No la guardamos en nuestros servidores.",
                "<strong>Notificaciones</strong>: los recordatorios se programan en tu dispositivo. No usamos ningún servicio de mensajería en la nube.",
                "<strong>Datos de salud (opcional)</strong>: si lo activas, la información nutricional de las comidas que registras se escribe en Apple Salud o Health Connect en tu dispositivo.",
                "<strong>Ubicación y búsqueda de direcciones (opcional)</strong>: solo para ayudarte a fijar la dirección del hogar cuando tú lo eliges. Al buscar una dirección o usar tu ubicación actual, el texto de la dirección o tu posición se envía al servicio de geocodificación integrado en tu teléfono (Apple en iPhone, Google en Android) para encontrar direcciones. Nosotros no lo recibimos.",
            ]),
        ),
        S(
            "Cómo usa la app tus datos",
            P("Tus datos se usan en tu dispositivo para el control del inventario, los informes, los recordatorios y la exportación opcional de salud. No los recibimos y no vendemos información personal."),
        ),
        S(
            "Dónde se guardan los datos",
            UL([
                "<strong>En este dispositivo</strong>: el inventario y los ajustes se guardan en la app de tu teléfono. Tu sistema operativo puede incluir los datos de la app en las copias de seguridad del dispositivo (por ejemplo, copia de seguridad de iCloud o copia de seguridad automática de Android).",
                f"<strong>iCloud Drive (opcional, iPhone)</strong>: si activas la copia de seguridad en iCloud en Ajustes, Larderia guarda una copia de tus datos, fotos incluidas, en su contenedor privado de iCloud {CONTAINER}. Una instalación nueva puede restaurarla automáticamente, y también puedes restaurarla desde Ajustes. Apple la guarda en tu ID de Apple; nosotros no tenemos acceso. Puedes desactivarla cuando quieras.",
                "<strong>Copias de seguridad que exportas</strong>: si exportas una copia desde Ajustes, el archivo es tuyo para guardarlo o compartirlo. No recibimos una copia salvo que nos la envíes por correo.",
            ]),
        ),
        S(
            "Informes de fallos, diagnóstico y analítica",
            P("Larderia no incluye informes de fallos, mediciones de rendimiento ni analítica. Si la app falla, el fabricante de tu dispositivo puede recoger un registro del fallo según tus ajustes del sistema."),
        ),
        S(
            "Servicios de terceros",
            UL([
                "<strong>Open Food Facts</strong>: búsqueda de productos por código de barras. Solo se envía el número del código de barras, no tu inventario.",
                "<strong>Servicio de geocodificación de tu teléfono</strong>: búsqueda de direcciones, como se describe arriba.",
            ]),
        ),
        S(
            "Conservación y eliminación",
            P("Los datos de tu dispositivo se conservan hasta que desinstales la app o borres su almacenamiento. La copia de seguridad en iCloud permanece en tu iCloud hasta que la elimines, y la información nutricional escrita en Apple Salud o Health Connect permanece allí hasta que la borres en esa app."),
            P(f'Consulta <a href="{{delete_data_url}}">cómo eliminar tus datos</a> o escribe a {MAILTO}.'),
        ),
        S(
            "Privacidad de los niños",
            P("Larderia no está dirigida a menores de 13 años. No recopilamos a sabiendas información personal de menores de 13 años."),
        ),
        S(
            "Cambios",
            P("Podemos actualizar esta política de vez en cuando. La fecha de «Última actualización» al principio de esta página cambiará cuando lo hagamos."),
        ),
        S(
            "Contacto",
            P(f"Preguntas sobre esta política: {MAILTO}"),
        ),
    ],
}

DELETE_DATA_PAGES["es"] = {
    "html_lang": "es",
    "title": "Eliminar tus datos de Larderia",
    "updated": "Última actualización: 17 de noviembre de 2026",
    "sections": [
        S(
            "No hay ninguna cuenta que eliminar",
            P("Larderia no tiene cuentas y Cairn Studio no guarda ninguna copia de tu inventario. Todo está en tu dispositivo, más las copias de seguridad que hayas decidido hacer. Lo eliminas tú, como se explica a continuación."),
        ),
        S(
            "En tu dispositivo",
            OL([
                "Si quieres conservar una copia, exporta primero una copia de seguridad: <strong>Ajustes</strong> → <strong>Copia de seguridad y restauración</strong>.",
                "Desinstala Larderia o borra su almacenamiento en los ajustes del teléfono (Android).",
            ]),
            P("Así se eliminan del dispositivo el inventario, el hogar, el registro de comidas, las fotos y los ajustes."),
        ),
        S(
            "Copia de seguridad en iCloud (iPhone)",
            P("Si activaste la copia de seguridad en iCloud, queda una copia en tu iCloud después de desinstalar la app. Para eliminarla:"),
            OL([
                "En Larderia, desactiva <strong>Copia de seguridad en iCloud</strong> en Ajustes (si la app sigue instalada).",
                "Abre la app <strong>Ajustes</strong> del iPhone → tu nombre → <strong>iCloud</strong> → <strong>Gestionar almacenamiento de la cuenta</strong>.",
                "Elige <strong>Larderia</strong> y toca <strong>Eliminar datos de iCloud</strong>.",
            ]),
        ),
        S(
            "Apple Salud y Health Connect",
            P("Si activaste la exportación de salud, la información nutricional de tus comidas se escribió en Apple Salud o Health Connect. Desinstalar Larderia no la elimina. Bórrala en la app Salud (Apple Salud) o en Health Connect."),
        ),
        S(
            "Archivos de copia de seguridad",
            P("Los archivos de copia de seguridad que exportaste son tuyos. Elimínalos allí donde los guardaste o compartiste."),
        ),
        S(
            "¿Necesitas ayuda?",
            P("Escríbenos y te guiamos. No tenemos tus datos, así que no hay nada que eliminar por nuestra parte, salvo que nos hayas enviado un archivo de copia de seguridad; esos los eliminamos si lo pides."),
            CTA(f"Escribir a {EMAIL}", "Larderia%20eliminar%20datos"),
            P('Consulta nuestra <a href="{privacy_url}">Política de privacidad</a> para saber cómo trata Larderia los datos.'),
        ),
    ],
}

# --------------------------------------------------------------------------
# Français
# --------------------------------------------------------------------------

PRIVACY_PAGES["fr"] = {
    "html_lang": "fr",
    "title": "Politique de confidentialité de Larderia",
    "updated": "Dernière mise à jour : 2 décembre 2026",
    "sections": [
        S(
            "Présentation",
            P("Cairn Studio (« nous ») édite l’application mobile Larderia. Larderia aide les foyers à suivre leurs provisions. Votre inventaire est stocké sur votre appareil. Larderia n’a ni compte ni cloud Cairn Studio. Vous pouvez, si vous le souhaitez, copier les données de votre appareil dans votre iCloud Drive pour les restaurer sur un autre de vos appareils."),
            P(f"Contact : {MAILTO}"),
        ),
        S(
            "Données que l’app stocke sur votre appareil",
            P("Cairn Studio ne collecte pas vos données : rien de ce que vous saisissez dans Larderia ne nous est envoyé. L’app conserve les éléments suivants sur votre appareil. Quelques fonctions facultatives envoient des informations précises à d’autres services, comme indiqué ci-dessous."),
            UL([
                "<strong>Données d’inventaire</strong> : articles, quantités, emplacements, journaux de consommation et de gaspillage, prix, catégories, allergènes, préférences nutritionnelles et photos que vous ajoutez. Elles restent sur votre appareil, sauf si vous exportez une sauvegarde ou activez la sauvegarde iCloud.",
                "<strong>Données du foyer</strong> : nom du foyer, adresse (si vous l’indiquez) et les personnes que vous ajoutez à votre foyer sur cet appareil.",
                "<strong>Appareil photo (facultatif)</strong> : uniquement pour scanner les codes-barres, lire les étiquettes nutritionnelles et lire les tickets de caisse. Les images, et les PDF de tickets que vous choisissez, sont traités sur votre appareil et ne sont ni conservés ni envoyés ailleurs.",
                "<strong>Images de produits</strong> : lorsque vous scannez un code-barres, une vignette du produit provenant d’Open Food Facts peut être enregistrée sur votre appareil avec l’article. Elle est incluse dans les sauvegardes que vous exportez et dans la sauvegarde iCloud si vous les utilisez. Nous ne la stockons pas sur nos serveurs.",
                "<strong>Notifications</strong> : les rappels sont programmés sur votre appareil. Nous n’utilisons aucun service de messagerie dans le cloud.",
                "<strong>Données de santé (facultatif)</strong> : si vous l’activez, les valeurs nutritionnelles des repas que vous enregistrez sont écrites dans Apple Santé ou Health Connect sur votre appareil.",
                "<strong>Localisation et recherche d’adresse (facultatif)</strong> : uniquement pour vous aider à définir l’adresse du foyer quand vous le choisissez. Lorsque vous recherchez une adresse ou utilisez votre position actuelle, le texte de l’adresse ou votre position est envoyé au service de géocodage intégré à votre téléphone (Apple sur iPhone, Google sur Android) pour trouver les adresses correspondantes. Nous ne le recevons pas.",
            ]),
        ),
        S(
            "Utilisation de vos données par l’app",
            P("Vos données sont utilisées sur votre appareil pour le suivi de l’inventaire, les rapports, les rappels et l’export santé facultatif. Nous ne les recevons pas et ne vendons aucune information personnelle."),
        ),
        S(
            "Où les données sont stockées",
            UL([
                "<strong>Sur cet appareil</strong> : l’inventaire et les réglages sont stockés dans l’application sur votre téléphone. Votre système peut inclure les données de l’application dans les sauvegardes de l’appareil (par exemple la sauvegarde iCloud ou la sauvegarde automatique d’Android).",
                f"<strong>iCloud Drive (facultatif, iPhone)</strong> : si vous activez la sauvegarde iCloud dans les Réglages, Larderia conserve une copie de vos données, photos comprises, dans son conteneur iCloud privé {CONTAINER}. Une nouvelle installation peut la restaurer automatiquement, et vous pouvez aussi la restaurer depuis les Réglages. Apple la stocke sous votre identifiant Apple ; nous n’y avons pas accès. Vous pouvez désactiver ce réglage à tout moment.",
                "<strong>Sauvegardes exportées</strong> : si vous exportez une sauvegarde depuis les Réglages, le fichier vous appartient. Nous n’en recevons pas de copie, sauf si vous nous l’envoyez par e-mail.",
            ]),
        ),
        S(
            "Rapports de plantage, diagnostic et statistiques",
            P("Larderia ne contient ni rapports de plantage, ni mesure des performances, ni statistiques d’utilisation. Si l’application plante, le fabricant de votre appareil peut collecter un journal selon vos réglages système."),
        ),
        S(
            "Services tiers",
            UL([
                "<strong>Open Food Facts</strong> : recherche de produits par code-barres. Seul le numéro du code-barres est envoyé, pas votre inventaire.",
                "<strong>Service de géocodage de votre téléphone</strong> : recherche d’adresse, comme décrit ci-dessus.",
            ]),
        ),
        S(
            "Conservation et suppression",
            P("Les données de votre appareil sont conservées jusqu’à ce que vous désinstalliez l’application ou effaciez son stockage. Une sauvegarde iCloud reste dans votre iCloud jusqu’à ce que vous la supprimiez, et les valeurs nutritionnelles écrites dans Apple Santé ou Health Connect y restent jusqu’à ce que vous les supprimiez dans cette application."),
            P(f'Voir <a href="{{delete_data_url}}">comment supprimer vos données</a>, ou écrivez à {MAILTO}.'),
        ),
        S(
            "Confidentialité des enfants",
            P("Larderia ne s’adresse pas aux enfants de moins de 13 ans. Nous ne collectons pas sciemment d’informations personnelles concernant des enfants de moins de 13 ans."),
        ),
        S(
            "Modifications",
            P("Nous pouvons mettre à jour cette politique de temps à autre. La date de « Dernière mise à jour » en haut de cette page change alors."),
        ),
        S(
            "Contact",
            P(f"Questions sur cette politique : {MAILTO}"),
        ),
    ],
}

DELETE_DATA_PAGES["fr"] = {
    "html_lang": "fr",
    "title": "Supprimer vos données Larderia",
    "updated": "Dernière mise à jour : 17 novembre 2026",
    "sections": [
        S(
            "Aucun compte à supprimer",
            P("Larderia n’a pas de comptes et Cairn Studio ne conserve aucune copie de votre inventaire. Tout se trouve sur votre appareil, ainsi que dans les sauvegardes que vous avez choisi de faire. Vous les supprimez vous-même comme indiqué ci-dessous."),
        ),
        S(
            "Sur votre appareil",
            OL([
                "Pour garder une copie, exportez d’abord une sauvegarde : <strong>Réglages</strong> → <strong>Sauvegarde et restauration</strong>.",
                "Désinstallez Larderia ou effacez son stockage dans les réglages du téléphone (Android).",
            ]),
            P("Cela supprime de l’appareil l’inventaire, le foyer, le journal des repas, les photos et les réglages."),
        ),
        S(
            "Sauvegarde iCloud (iPhone)",
            P("Si vous avez activé la sauvegarde iCloud, une copie reste dans votre iCloud après la désinstallation. Pour la supprimer :"),
            OL([
                "Dans Larderia, désactivez <strong>Sauvegarde iCloud</strong> dans les Réglages (si l’application est encore installée).",
                "Ouvrez l’app <strong>Réglages</strong> de l’iPhone → votre nom → <strong>iCloud</strong> → <strong>Gérer le stockage du compte</strong>.",
                "Choisissez <strong>Larderia</strong> et touchez <strong>Supprimer les données d’iCloud</strong>.",
            ]),
        ),
        S(
            "Apple Santé et Health Connect",
            P("Si vous avez activé l’export santé, les valeurs nutritionnelles de vos repas ont été écrites dans Apple Santé ou Health Connect. Désinstaller Larderia ne les supprime pas. Supprimez-les dans l’app Santé (Apple Santé) ou dans Health Connect."),
        ),
        S(
            "Fichiers de sauvegarde",
            P("Les fichiers de sauvegarde que vous avez exportés vous appartiennent. Supprimez-les là où vous les avez enregistrés ou partagés."),
        ),
        S(
            "Besoin d’aide ?",
            P("Écrivez-nous et nous vous guiderons. Nous n’avons pas vos données, il n’y a donc rien à supprimer de notre côté, sauf si vous nous avez envoyé un fichier de sauvegarde ; nous le supprimons sur demande."),
            CTA(f"Écrire à {EMAIL}", "Larderia%20suppression%20des%20donn%C3%A9es"),
            P('Consultez notre <a href="{privacy_url}">Politique de confidentialité</a> pour savoir comment Larderia traite les données.'),
        ),
    ],
}

# --------------------------------------------------------------------------
# 日本語
# --------------------------------------------------------------------------

PRIVACY_PAGES["ja"] = {
    "html_lang": "ja",
    "title": "Larderia プライバシーポリシー",
    "updated": "最終更新日：2026年12月2日",
    "sections": [
        S(
            "概要",
            P("Cairn Studio（以下「当社」）は、モバイルアプリ Larderia を運営しています。Larderia は家庭の食品在庫を管理するアプリです。在庫データはお使いの端末に保存されます。Larderia にはアカウントも Cairn Studio のクラウドもありません。必要に応じて、端末のデータのコピーを iCloud Drive に保存し、別の端末で復元できます。"),
            P(f"お問い合わせ：{MAILTO}"),
        ),
        S(
            "アプリが端末に保存するデータ",
            P("Cairn Studio はあなたのデータを収集しません。Larderia に入力した内容が当社に送信されることはありません。アプリは以下を端末に保存します。一部の任意機能は、下記のとおり特定の情報を他のサービスに送信します。"),
            UL([
                "<strong>在庫データ</strong>：品目、数量、保管場所、消費・廃棄の記録、価格、カテゴリ、アレルゲン、栄養の好み、追加した写真。バックアップファイルを書き出すか iCloud バックアップをオンにしない限り、端末の外には出ません。",
                "<strong>世帯データ</strong>：世帯名、住所（入力した場合）、この端末で世帯に追加したメンバー。",
                "<strong>カメラ（任意）</strong>：バーコードの読み取り、栄養成分表示の読み取り、レシートの読み取りにのみ使用します。画像と、選択したレシートのPDFは端末上で処理され、保存や送信はされません。",
                "<strong>商品画像</strong>：バーコードを読み取ると、Open Food Facts の商品サムネイルが品目とともに端末に保存されることがあります。書き出したバックアップと、オンにしている場合は iCloud バックアップに含まれます。当社のサーバーには保存しません。",
                "<strong>通知</strong>：リマインダーは端末上でスケジュールされます。クラウドのメッセージングサービスは使用しません。",
                "<strong>ヘルスケアデータ（任意）</strong>：オンにすると、記録した食事の栄養情報が端末の Apple ヘルスケアまたは Health Connect に書き込まれます。",
                "<strong>位置情報と住所検索（任意）</strong>：世帯の住所を設定するときに、ご自身で選んだ場合にのみ使用します。住所を検索するか現在地を使うと、住所の文字列または位置が端末に組み込まれたジオコーディングサービス（iPhone では Apple、Android では Google）に送信され、該当する住所を探します。当社はその情報を受け取りません。",
            ]),
        ),
        S(
            "アプリによるデータの利用",
            P("データは端末上で、在庫管理、レポート、リマインダー、任意のヘルスケア書き出しのために使われます。当社がデータを受け取ることはなく、個人情報を販売することもありません。"),
        ),
        S(
            "データの保存場所",
            UL([
                "<strong>この端末</strong>：在庫と設定はスマートフォンのアプリ内に保存されます。OS によっては、アプリのデータが端末のバックアップ（iCloud バックアップや Android の自動バックアップなど）に含まれることがあります。",
                f"<strong>iCloud Drive（任意・iPhone）</strong>：設定で iCloud バックアップをオンにすると、Larderia は写真を含むデータのコピーを専用の iCloud コンテナ {CONTAINER} に保存します。新しくインストールした際に自動で復元でき、設定から復元することもできます。Apple があなたの Apple ID の下で保管し、当社はアクセスできません。設定はいつでもオフにできます。",
                "<strong>書き出したバックアップ</strong>：設定からバックアップを書き出した場合、そのファイルはあなたのものです。メールで送っていただかない限り、当社がコピーを受け取ることはありません。",
            ]),
        ),
        S(
            "クラッシュレポート、診断、分析",
            P("Larderia にはクラッシュレポート、パフォーマンス計測、利用状況の分析機能は含まれていません。アプリがクラッシュした場合、システム設定に応じて端末メーカーがクラッシュログを収集することがあります。"),
        ),
        S(
            "第三者サービス",
            UL([
                "<strong>Open Food Facts</strong>：バーコードによる商品検索。送信されるのはバーコード番号のみで、在庫は送信されません。",
                "<strong>端末のジオコーディングサービス</strong>：前述の住所検索。",
            ]),
        ),
        S(
            "保存期間と削除",
            P("端末上のデータは、アプリを削除するかストレージを消去するまで残ります。iCloud バックアップは削除するまで iCloud に残り、Apple ヘルスケアや Health Connect に書き込まれた栄養情報は、そのアプリで削除するまで残ります。"),
            P(f'<a href="{{delete_data_url}}">データの削除方法</a>をご覧いただくか、{MAILTO} までご連絡ください。'),
        ),
        S(
            "子どものプライバシー",
            P("Larderia は 13 歳未満の子どもを対象としていません。13 歳未満の子どもの個人情報を故意に収集することはありません。"),
        ),
        S(
            "変更",
            P("本ポリシーは随時更新することがあります。更新した場合は、このページ上部の「最終更新日」が変わります。"),
        ),
        S(
            "お問い合わせ",
            P(f"本ポリシーに関するご質問：{MAILTO}"),
        ),
    ],
}

DELETE_DATA_PAGES["ja"] = {
    "html_lang": "ja",
    "title": "Larderia のデータを削除する",
    "updated": "最終更新日：2026年11月17日",
    "sections": [
        S(
            "削除するアカウントはありません",
            P("Larderia にはアカウントがなく、Cairn Studio はあなたの在庫のコピーを保持していません。データはすべてお使いの端末と、ご自身で作成したバックアップの中にあります。以下の手順でご自身で削除できます。"),
        ),
        S(
            "端末上のデータ",
            OL([
                "コピーを残したい場合は、先にバックアップを書き出してください：<strong>設定</strong> → <strong>バックアップと復元</strong>。",
                "Larderia を削除するか、スマートフォンの設定でアプリのストレージを消去します（Android）。",
            ]),
            P("これで在庫、世帯、食事の記録、写真、設定が端末から削除されます。"),
        ),
        S(
            "iCloud バックアップ（iPhone）",
            P("iCloud バックアップをオンにしていた場合、アプリを削除しても iCloud にコピーが残ります。削除するには："),
            OL([
                "Larderia の設定で <strong>iCloud バックアップ</strong> をオフにします（アプリがまだインストールされている場合）。",
                "iPhone の <strong>設定</strong> アプリ → ユーザ名 → <strong>iCloud</strong> → <strong>アカウントのストレージを管理</strong> を開きます。",
                "<strong>Larderia</strong> を選び、<strong>iCloud からデータを削除</strong> をタップします。",
            ]),
        ),
        S(
            "Apple ヘルスケアと Health Connect",
            P("ヘルスケアへの書き出しをオンにしていた場合、食事の栄養情報が Apple ヘルスケアまたは Health Connect に書き込まれています。Larderia を削除しても消えません。ヘルスケア App（Apple ヘルスケア）または Health Connect で削除してください。"),
        ),
        S(
            "バックアップファイル",
            P("書き出したバックアップファイルはあなたのものです。保存または共有した場所で削除してください。"),
        ),
        S(
            "お困りですか？",
            P("メールをいただければ手順をご案内します。当社はあなたのデータを保持していないため、当社側で削除するものはありません。ただし、バックアップファイルをメールで送っていただいた場合は、ご依頼に応じて削除します。"),
            CTA(f"{EMAIL} にメールする", "Larderia%20%E3%83%87%E3%83%BC%E3%82%BF%E5%89%8A%E9%99%A4"),
            P('Larderia のデータの取り扱いについては<a href="{privacy_url}">プライバシーポリシー</a>をご覧ください。'),
        ),
    ],
}

# --------------------------------------------------------------------------
# 한국어
# --------------------------------------------------------------------------

PRIVACY_PAGES["ko"] = {
    "html_lang": "ko",
    "title": "Larderia 개인정보처리방침",
    "updated": "최종 업데이트: 2026년 12월 2일",
    "sections": [
        S(
            "개요",
            P("Cairn Studio(이하 '당사')는 모바일 앱 Larderia를 운영합니다. Larderia는 가정의 식품 재고 관리를 돕는 앱입니다. 재고 데이터는 사용자의 기기에 저장됩니다. Larderia에는 계정도, Cairn Studio 클라우드도 없습니다. 원하면 기기 데이터의 사본을 iCloud Drive에 저장해 다른 기기에서 복원할 수 있습니다."),
            P(f"문의: {MAILTO}"),
        ),
        S(
            "앱이 기기에 저장하는 데이터",
            P("Cairn Studio는 사용자의 데이터를 수집하지 않습니다. Larderia에 입력한 내용은 당사로 전송되지 않습니다. 앱은 다음 항목을 기기에 저장합니다. 일부 선택 기능은 아래에 설명한 대로 특정 정보를 다른 서비스로 보냅니다."),
            UL([
                "<strong>재고 데이터</strong>: 품목, 수량, 보관 위치, 소비 및 폐기 기록, 가격, 카테고리, 알레르기 유발 성분, 영양 선호, 추가한 사진. 백업 파일을 내보내거나 iCloud 백업을 켜지 않는 한 기기 밖으로 나가지 않습니다.",
                "<strong>가구 데이터</strong>: 가구 이름, 주소(입력한 경우), 이 기기에서 가구에 추가한 사람.",
                "<strong>카메라(선택)</strong>: 바코드 스캔, 영양 성분표 읽기, 영수증 읽기에만 사용합니다. 이미지와 선택한 영수증 PDF는 기기에서 처리되며 저장하거나 어디로도 보내지 않습니다.",
                "<strong>제품 이미지</strong>: 바코드를 스캔하면 Open Food Facts의 제품 썸네일이 품목과 함께 기기에 저장될 수 있습니다. 내보낸 백업과, 켜 둔 경우 iCloud 백업에 포함됩니다. 당사 서버에는 저장하지 않습니다.",
                "<strong>알림</strong>: 알림은 기기에서 예약됩니다. 클라우드 메시징 서비스를 사용하지 않습니다.",
                "<strong>건강 데이터(선택)</strong>: 켜면 기록한 식사의 영양 정보가 기기의 Apple 건강 또는 Health Connect에 기록됩니다.",
                "<strong>위치 및 주소 검색(선택)</strong>: 원할 때 가구 주소를 설정하는 데에만 사용합니다. 주소를 검색하거나 현재 위치를 사용하면 주소 텍스트나 위치가 휴대폰에 내장된 지오코딩 서비스(iPhone은 Apple, Android는 Google)로 전송되어 일치하는 주소를 찾습니다. 당사는 이를 받지 않습니다.",
            ]),
        ),
        S(
            "앱의 데이터 이용",
            P("데이터는 기기에서 재고 관리, 보고서, 알림, 선택적 건강 데이터 내보내기에 사용됩니다. 당사는 데이터를 받지 않으며 개인정보를 판매하지 않습니다."),
        ),
        S(
            "데이터 저장 위치",
            UL([
                "<strong>이 기기</strong>: 재고와 설정은 휴대폰의 앱 안에 저장됩니다. 운영체제가 앱 데이터를 기기 백업(예: iCloud 백업, Android 자동 백업)에 포함할 수 있습니다.",
                f"<strong>iCloud Drive(선택, iPhone)</strong>: 설정에서 iCloud 백업을 켜면 Larderia가 사진을 포함한 데이터 사본을 전용 iCloud 컨테이너 {CONTAINER}에 보관합니다. 새로 설치하면 자동으로 복원할 수 있고, 설정에서 복원할 수도 있습니다. Apple이 사용자의 Apple 계정에 보관하며 당사는 접근할 수 없습니다. 언제든지 설정을 끌 수 있습니다.",
                "<strong>내보낸 백업</strong>: 설정에서 백업을 내보내면 그 파일은 사용자의 것입니다. 이메일로 보내지 않는 한 당사는 사본을 받지 않습니다.",
            ]),
        ),
        S(
            "충돌 보고, 진단 및 분석",
            P("Larderia에는 충돌 보고, 성능 측정, 사용 분석 기능이 없습니다. 앱이 충돌하면 시스템 설정에 따라 기기 제조사가 충돌 로그를 수집할 수 있습니다."),
        ),
        S(
            "제3자 서비스",
            UL([
                "<strong>Open Food Facts</strong>: 바코드로 제품을 조회합니다. 바코드 번호만 전송하며 재고는 전송하지 않습니다.",
                "<strong>휴대폰의 지오코딩 서비스</strong>: 위에서 설명한 주소 검색.",
            ]),
        ),
        S(
            "보관 및 삭제",
            P("기기의 데이터는 앱을 삭제하거나 저장 공간을 지울 때까지 남아 있습니다. iCloud 백업은 삭제할 때까지 iCloud에 남고, Apple 건강이나 Health Connect에 기록된 영양 정보는 해당 앱에서 삭제할 때까지 남습니다."),
            P(f'<a href="{{delete_data_url}}">데이터 삭제 방법</a>을 확인하거나 {MAILTO}로 문의하세요.'),
        ),
        S(
            "아동의 개인정보",
            P("Larderia는 만 13세 미만 아동을 대상으로 하지 않습니다. 만 13세 미만 아동의 개인정보를 고의로 수집하지 않습니다."),
        ),
        S(
            "변경",
            P("이 방침은 수시로 업데이트될 수 있습니다. 업데이트하면 이 페이지 상단의 '최종 업데이트' 날짜가 바뀝니다."),
        ),
        S(
            "문의",
            P(f"이 방침에 관한 문의: {MAILTO}"),
        ),
    ],
}

DELETE_DATA_PAGES["ko"] = {
    "html_lang": "ko",
    "title": "Larderia 데이터 삭제",
    "updated": "최종 업데이트: 2026년 11월 17일",
    "sections": [
        S(
            "삭제할 계정이 없습니다",
            P("Larderia에는 계정이 없으며 Cairn Studio는 사용자의 재고 사본을 보관하지 않습니다. 모든 데이터는 기기와 사용자가 직접 만든 백업에 있습니다. 아래 방법으로 직접 삭제하세요."),
        ),
        S(
            "기기의 데이터",
            OL([
                "사본을 남기려면 먼저 백업을 내보내세요: <strong>설정</strong> → <strong>백업 및 복원</strong>.",
                "Larderia를 삭제하거나 휴대폰 설정에서 앱 저장 공간을 지웁니다(Android).",
            ]),
            P("이렇게 하면 재고, 가구, 식사 기록, 사진, 설정이 기기에서 삭제됩니다."),
        ),
        S(
            "iCloud 백업(iPhone)",
            P("iCloud 백업을 켰다면 앱을 삭제한 뒤에도 iCloud에 사본이 남습니다. 삭제하려면:"),
            OL([
                "Larderia 설정에서 <strong>iCloud 백업</strong>을 끕니다(앱이 아직 설치되어 있는 경우).",
                "iPhone의 <strong>설정</strong> 앱 → 사용자 이름 → <strong>iCloud</strong> → <strong>계정 저장 공간 관리</strong>를 엽니다.",
                "<strong>Larderia</strong>를 선택하고 <strong>iCloud에서 데이터 삭제</strong>를 탭합니다.",
            ]),
        ),
        S(
            "Apple 건강 및 Health Connect",
            P("건강 데이터 내보내기를 켰다면 식사의 영양 정보가 Apple 건강 또는 Health Connect에 기록되었습니다. Larderia를 삭제해도 지워지지 않습니다. 건강 앱(Apple 건강) 또는 Health Connect에서 삭제하세요."),
        ),
        S(
            "백업 파일",
            P("내보낸 백업 파일은 사용자의 것입니다. 저장하거나 공유한 곳에서 삭제하세요."),
        ),
        S(
            "도움이 필요하신가요?",
            P("이메일을 보내 주시면 안내해 드립니다. 당사는 사용자의 데이터를 가지고 있지 않으므로 당사 측에서 삭제할 것은 없습니다. 다만 백업 파일을 이메일로 보내셨다면 요청 시 삭제해 드립니다."),
            CTA(f"{EMAIL}로 이메일 보내기", "Larderia%20%EB%8D%B0%EC%9D%B4%ED%84%B0%20%EC%82%AD%EC%A0%9C"),
            P('Larderia의 데이터 처리 방식은 <a href="{privacy_url}">개인정보처리방침</a>을 참고하세요.'),
        ),
    ],
}

# --------------------------------------------------------------------------
# Português (Portugal, matching the app's locale)
# --------------------------------------------------------------------------

PRIVACY_PAGES["pt"] = {
    "html_lang": "pt",
    "title": "Política de privacidade do Larderia",
    "updated": "Última atualização: 2 de dezembro de 2026",
    "sections": [
        S(
            "Visão geral",
            P("A Cairn Studio («nós») gere a app móvel Larderia. O Larderia ajuda as famílias a controlar a despensa. O seu inventário é guardado no seu dispositivo. O Larderia não tem contas nem uma nuvem da Cairn Studio. Se quiser, pode guardar uma cópia dos dados do dispositivo no seu iCloud Drive para a restaurar noutro dos seus dispositivos."),
            P(f"Contacto: {MAILTO}"),
        ),
        S(
            "Dados que a app guarda no seu dispositivo",
            P("A Cairn Studio não recolhe os seus dados: nada do que introduz no Larderia nos é enviado. A app guarda o seguinte no seu dispositivo. Algumas funcionalidades opcionais enviam informações específicas para outros serviços, como se indica abaixo."),
            UL([
                "<strong>Dados do inventário</strong>: artigos, quantidades, locais de armazenamento, registos de consumo e desperdício, preços, categorias, alergénios, preferências de nutrição e as fotografias que adicionar. Ficam no seu dispositivo, a menos que exporte uma cópia de segurança ou ative a cópia de segurança no iCloud.",
                "<strong>Dados da casa</strong>: nome da casa, morada (se a indicar) e as pessoas que adiciona à sua casa neste dispositivo.",
                "<strong>Câmara (opcional)</strong>: apenas para ler códigos de barras, tabelas nutricionais e talões de compra. As imagens, e os PDF de talões que escolher, são processados no seu dispositivo e não são guardados nem enviados para lado nenhum.",
                "<strong>Imagens de produtos</strong>: ao ler um código de barras, pode ser guardada no dispositivo, com o artigo, uma miniatura do produto do Open Food Facts. Fica incluída nas cópias de segurança que exportar e na cópia de segurança no iCloud, se as usar. Não a guardamos nos nossos servidores.",
                "<strong>Notificações</strong>: os lembretes são agendados no seu dispositivo. Não usamos nenhum serviço de mensagens na nuvem.",
                "<strong>Dados de saúde (opcional)</strong>: se ativar, a informação nutricional das refeições que regista é escrita no Apple Saúde ou no Health Connect, no seu dispositivo.",
                "<strong>Localização e pesquisa de moradas (opcional)</strong>: apenas para ajudar a definir a morada da casa, quando o escolher. Quando pesquisa uma morada ou usa a localização atual, o texto da morada ou a sua posição é enviado para o serviço de geocodificação integrado no telemóvel (Apple no iPhone, Google no Android) para encontrar moradas. Nós não o recebemos.",
            ]),
        ),
        S(
            "Como a app usa os seus dados",
            P("Os seus dados são usados no dispositivo para o controlo do inventário, relatórios, lembretes e a exportação opcional de saúde. Não os recebemos e não vendemos informações pessoais."),
        ),
        S(
            "Onde os dados são guardados",
            UL([
                "<strong>Neste dispositivo</strong>: o inventário e as definições ficam guardados na app do seu telemóvel. O sistema operativo pode incluir os dados da app nas cópias de segurança do dispositivo (por exemplo, a cópia de segurança do iCloud ou a cópia de segurança automática do Android).",
                f"<strong>iCloud Drive (opcional, iPhone)</strong>: se ativar a cópia de segurança no iCloud nas Definições, o Larderia guarda uma cópia dos seus dados, incluindo fotografias, no seu contentor privado do iCloud {CONTAINER}. Uma instalação nova pode restaurá-la automaticamente, e também a pode restaurar nas Definições. A Apple guarda-a na sua Conta Apple; nós não temos acesso. Pode desativar a definição em qualquer altura.",
                "<strong>Cópias de segurança exportadas</strong>: se exportar uma cópia de segurança nas Definições, o ficheiro é seu. Não recebemos uma cópia, a menos que no-la envie por e-mail.",
            ]),
        ),
        S(
            "Relatórios de falhas, diagnóstico e estatísticas",
            P("O Larderia não inclui relatórios de falhas, medição de desempenho nem estatísticas de utilização. Se a app falhar, o fabricante do dispositivo pode recolher um registo de falha conforme as definições do sistema."),
        ),
        S(
            "Serviços de terceiros",
            UL([
                "<strong>Open Food Facts</strong>: pesquisa de produtos por código de barras. Só é enviado o número do código de barras, não o seu inventário.",
                "<strong>Serviço de geocodificação do telemóvel</strong>: pesquisa de moradas, como descrito acima.",
            ]),
        ),
        S(
            "Conservação e eliminação",
            P("Os dados do dispositivo ficam guardados até desinstalar a app ou limpar o armazenamento. A cópia de segurança no iCloud fica no seu iCloud até a apagar, e a informação nutricional escrita no Apple Saúde ou no Health Connect fica lá até a apagar nessa app."),
            P(f'Veja <a href="{{delete_data_url}}">como apagar os seus dados</a> ou escreva para {MAILTO}.'),
        ),
        S(
            "Privacidade das crianças",
            P("O Larderia não se destina a crianças com menos de 13 anos. Não recolhemos intencionalmente informações pessoais de crianças com menos de 13 anos."),
        ),
        S(
            "Alterações",
            P("Podemos atualizar esta política de tempos a tempos. A data de «Última atualização» no topo desta página muda quando o fizermos."),
        ),
        S(
            "Contacto",
            P(f"Questões sobre esta política: {MAILTO}"),
        ),
    ],
}

DELETE_DATA_PAGES["pt"] = {
    "html_lang": "pt",
    "title": "Apagar os seus dados do Larderia",
    "updated": "Última atualização: 17 de novembro de 2026",
    "sections": [
        S(
            "Não há nenhuma conta para eliminar",
            P("O Larderia não tem contas e a Cairn Studio não guarda nenhuma cópia do seu inventário. Está tudo no seu dispositivo, mais as cópias de segurança que decidiu fazer. É o próprio utilizador que as apaga, como se explica abaixo."),
        ),
        S(
            "No seu dispositivo",
            OL([
                "Se quiser guardar uma cópia, exporte primeiro uma cópia de segurança: <strong>Definições</strong> → <strong>Cópia de segurança e restauro</strong>.",
                "Desinstale o Larderia ou limpe o armazenamento da app nas definições do telemóvel (Android).",
            ]),
            P("Assim, o inventário, a casa, o registo de refeições, as fotografias e as definições são apagados do dispositivo."),
        ),
        S(
            "Cópia de segurança no iCloud (iPhone)",
            P("Se ativou a cópia de segurança no iCloud, fica uma cópia no seu iCloud depois de desinstalar a app. Para a apagar:"),
            OL([
                "No Larderia, desative <strong>Cópia de segurança no iCloud</strong> nas Definições (se a app ainda estiver instalada).",
                "Abra a app <strong>Definições</strong> do iPhone → o seu nome → <strong>iCloud</strong> → <strong>Gerir armazenamento da conta</strong>.",
                "Escolha <strong>Larderia</strong> e toque em <strong>Apagar dados do iCloud</strong>.",
            ]),
        ),
        S(
            "Apple Saúde e Health Connect",
            P("Se ativou a exportação de saúde, a informação nutricional das suas refeições foi escrita no Apple Saúde ou no Health Connect. Desinstalar o Larderia não a apaga. Apague-a na app Saúde (Apple Saúde) ou no Health Connect."),
        ),
        S(
            "Ficheiros de cópia de segurança",
            P("Os ficheiros de cópia de segurança que exportou são seus. Apague-os onde os guardou ou partilhou."),
        ),
        S(
            "Precisa de ajuda?",
            P("Envie-nos um e-mail e ajudamos. Não temos os seus dados, por isso não há nada a apagar do nosso lado, a menos que nos tenha enviado um ficheiro de cópia de segurança; apagamo-lo a pedido."),
            CTA(f"Escrever para {EMAIL}", "Larderia%20apagar%20dados"),
            P('Consulte a nossa <a href="{privacy_url}">Política de privacidade</a> para saber como o Larderia trata os dados.'),
        ),
    ],
}

# --------------------------------------------------------------------------
# 简体中文
# --------------------------------------------------------------------------

PRIVACY_PAGES["zh"] = {
    "html_lang": "zh-Hans",
    "title": "Larderia 隐私政策",
    "updated": "最后更新：2026年12月2日",
    "sections": [
        S(
            "概述",
            P("Cairn Studio（“我们”）运营 Larderia 移动应用。Larderia 帮助家庭管理食品库存。你的库存保存在你的设备上。Larderia 没有账户，也没有 Cairn Studio 云端。你可以选择把设备数据的副本存到你的 iCloud 云盘，以便在你的其他设备上恢复。"),
            P(f"联系方式：{MAILTO}"),
        ),
        S(
            "应用保存在你设备上的数据",
            P("Cairn Studio 不收集你的数据：你在 Larderia 中输入的任何内容都不会发送给我们。应用会把以下内容保存在你的设备上。少数可选功能会把特定信息发送给其他服务，具体见下文。"),
            UL([
                "<strong>库存数据</strong>：物品、数量、存放位置、食用与浪费记录、价格、类别、过敏原、营养偏好，以及你添加的照片。除非你导出备份文件或开启 iCloud 备份，这些数据不会离开你的设备。",
                "<strong>家庭数据</strong>：家庭名称、地址（如你填写）以及你在此设备上添加到家庭的成员。",
                "<strong>相机（可选）</strong>：仅用于扫描条形码、读取营养成分表和读取购物小票。图像以及你选择的小票 PDF 在你的设备上处理，不会被保存或发送到任何地方。",
                "<strong>商品图片</strong>：扫描条形码时，可能会把来自 Open Food Facts 的商品缩略图与物品一起保存在你的设备上。它会包含在你导出的备份中，以及（如已开启）iCloud 备份中。我们不会把它存储在我们的服务器上。",
                "<strong>通知</strong>：提醒在你的设备上安排。我们不使用云端消息推送服务。",
                "<strong>健康数据（可选）</strong>：开启后，你记录的餐食营养信息会写入设备上的 Apple 健康或 Health Connect。",
                "<strong>位置与地址查找（可选）</strong>：仅在你选择设置家庭地址时使用。当你搜索地址或使用当前位置时，地址文字或你的位置会发送到手机内置的地理编码服务（iPhone 上为 Apple，Android 上为 Google）以查找匹配的地址。我们不会收到这些信息。",
            ]),
        ),
        S(
            "应用如何使用你的数据",
            P("你的数据在设备上用于库存管理、报告、提醒和可选的健康数据导出。我们不会收到这些数据，也不会出售个人信息。"),
        ),
        S(
            "数据存储位置",
            UL([
                "<strong>此设备</strong>：库存和设置保存在你手机上的应用中。你的操作系统可能会把应用数据包含在设备备份中（例如 iCloud 云备份或 Android 自动备份）。",
                f"<strong>iCloud 云盘（可选，iPhone）</strong>：如果你在设置中开启 iCloud 备份，Larderia 会把包括照片在内的数据副本保存在它专用的 iCloud 容器 {CONTAINER} 中。新安装时可自动恢复，你也可以在设置中恢复。Apple 将其存储在你的 Apple 账户下，我们无法访问。你可以随时关闭此设置。",
                "<strong>你导出的备份</strong>：如果你在设置中导出备份，该文件归你所有。除非你通过电子邮件发给我们，否则我们不会收到副本。",
            ]),
        ),
        S(
            "崩溃报告、诊断与分析",
            P("Larderia 不包含崩溃报告、性能跟踪或使用分析。如果应用崩溃，设备制造商可能会根据你的系统设置收集崩溃日志。"),
        ),
        S(
            "第三方服务",
            UL([
                "<strong>Open Food Facts</strong>：通过条形码查询商品。只发送条形码编号，不发送你的库存。",
                "<strong>手机的地理编码服务</strong>：用于上文所述的地址查找。",
            ]),
        ),
        S(
            "保留与删除",
            P("设备上的数据会一直保留，直到你删除应用或清除其存储空间。iCloud 备份会一直保留在你的 iCloud 中，直到你删除它；写入 Apple 健康或 Health Connect 的营养信息会一直保留，直到你在该应用中删除。"),
            P(f'请参阅<a href="{{delete_data_url}}">如何删除你的数据</a>，或发送邮件至 {MAILTO}。'),
        ),
        S(
            "儿童隐私",
            P("Larderia 不面向 13 岁以下儿童。我们不会故意收集 13 岁以下儿童的个人信息。"),
        ),
        S(
            "变更",
            P("我们可能会不时更新本政策。更新时，本页顶部的“最后更新”日期会随之改变。"),
        ),
        S(
            "联系我们",
            P(f"关于本政策的问题：{MAILTO}"),
        ),
    ],
}

DELETE_DATA_PAGES["zh"] = {
    "html_lang": "zh-Hans",
    "title": "删除你的 Larderia 数据",
    "updated": "最后更新：2026年11月17日",
    "sections": [
        S(
            "没有需要删除的账户",
            P("Larderia 没有账户，Cairn Studio 也不保存你的库存副本。所有数据都在你的设备上，以及你自己创建的备份中。请按以下步骤自行删除。"),
        ),
        S(
            "设备上的数据",
            OL([
                "如果想保留一份副本，请先导出备份：<strong>设置</strong> → <strong>备份与恢复</strong>。",
                "删除 Larderia，或在手机设置中清除应用的存储空间（Android）。",
            ]),
            P("这样会从设备上删除库存、家庭、餐食记录、照片和设置。"),
        ),
        S(
            "iCloud 备份（iPhone）",
            P("如果你开启过 iCloud 备份，删除应用后 iCloud 中仍会保留一份副本。删除方法："),
            OL([
                "在 Larderia 的设置中关闭 <strong>iCloud 备份</strong>（如果应用仍已安装）。",
                "打开 iPhone 的 <strong>设置</strong> 应用 → 你的姓名 → <strong>iCloud</strong> → <strong>管理账户储存空间</strong>。",
                "选择 <strong>Larderia</strong>，然后轻点 <strong>从 iCloud 删除数据</strong>。",
            ]),
        ),
        S(
            "Apple 健康与 Health Connect",
            P("如果你开启过健康数据导出，餐食的营养信息已写入 Apple 健康或 Health Connect。删除 Larderia 不会移除这些数据。请在“健康”App（Apple 健康）或 Health Connect 中删除。"),
        ),
        S(
            "备份文件",
            P("你导出的备份文件归你所有。请在你保存或分享它们的地方删除。"),
        ),
        S(
            "需要帮助？",
            P("给我们发邮件，我们会一步步指导你。我们没有你的数据，所以在我们这边没有需要删除的内容；但如果你曾通过邮件发给我们备份文件，我们会应你的要求删除。"),
            CTA(f"发送邮件至 {EMAIL}", "Larderia%20%E5%88%A0%E9%99%A4%E6%95%B0%E6%8D%AE"),
            P('了解 Larderia 如何处理数据，请参阅我们的<a href="{privacy_url}">隐私政策</a>。'),
        ),
    ],
}

# --------------------------------------------------------------------------
# 繁體中文
# --------------------------------------------------------------------------

PRIVACY_PAGES["zh-Hant"] = {
    "html_lang": "zh-Hant",
    "title": "Larderia 隱私權政策",
    "updated": "最後更新：2026年12月2日",
    "sections": [
        S(
            "概述",
            P("Cairn Studio（「我們」）營運 Larderia 行動應用程式。Larderia 協助家庭管理食品庫存。你的庫存儲存在你的裝置上。Larderia 沒有帳號，也沒有 Cairn Studio 雲端。你可以選擇將裝置資料的副本存到你的 iCloud 雲碟，以便在你的其他裝置上還原。"),
            P(f"聯絡方式：{MAILTO}"),
        ),
        S(
            "應用程式儲存在你裝置上的資料",
            P("Cairn Studio 不收集你的資料：你在 Larderia 中輸入的任何內容都不會傳送給我們。應用程式會將以下內容儲存在你的裝置上。少數選用功能會將特定資訊傳送給其他服務，詳見下文。"),
            UL([
                "<strong>庫存資料</strong>：品項、數量、存放位置、食用與浪費紀錄、價格、類別、過敏原、營養偏好，以及你加入的照片。除非你匯出備份檔案或開啟 iCloud 備份，這些資料不會離開你的裝置。",
                "<strong>家庭資料</strong>：家庭名稱、地址（如你填寫）以及你在此裝置上加入家庭的成員。",
                "<strong>相機（選用）</strong>：僅用於掃描條碼、讀取營養標示和讀取購物收據。影像以及你選擇的收據 PDF 在你的裝置上處理，不會被保存或傳送到任何地方。",
                "<strong>商品圖片</strong>：掃描條碼時，可能會將來自 Open Food Facts 的商品縮圖與品項一起儲存在你的裝置上。它會包含在你匯出的備份中，以及（若已開啟）iCloud 備份中。我們不會將它儲存在我們的伺服器上。",
                "<strong>通知</strong>：提醒在你的裝置上排定。我們不使用雲端訊息推播服務。",
                "<strong>健康資料（選用）</strong>：開啟後，你記錄的餐點營養資訊會寫入裝置上的 Apple 健康或 Health Connect。",
                "<strong>位置與地址查詢（選用）</strong>：僅在你選擇設定家庭地址時使用。當你搜尋地址或使用目前位置時，地址文字或你的位置會傳送到手機內建的地理編碼服務（iPhone 上為 Apple，Android 上為 Google）以尋找相符的地址。我們不會收到這些資訊。",
            ]),
        ),
        S(
            "應用程式如何使用你的資料",
            P("你的資料在裝置上用於庫存管理、報告、提醒和選用的健康資料匯出。我們不會收到這些資料，也不會出售個人資訊。"),
        ),
        S(
            "資料儲存位置",
            UL([
                "<strong>此裝置</strong>：庫存和設定儲存在你手機上的應用程式中。你的作業系統可能會將應用程式資料納入裝置備份（例如 iCloud 備份或 Android 自動備份）。",
                f"<strong>iCloud 雲碟（選用，iPhone）</strong>：若你在設定中開啟 iCloud 備份，Larderia 會將包含照片在內的資料副本儲存在其專屬的 iCloud 容器 {CONTAINER} 中。新安裝時可自動還原，你也可以在設定中還原。Apple 會將其儲存在你的 Apple 帳號下，我們無法存取。你可以隨時關閉此設定。",
                "<strong>你匯出的備份</strong>：若你在設定中匯出備份，該檔案歸你所有。除非你以電子郵件寄給我們，否則我們不會收到副本。",
            ]),
        ),
        S(
            "當機報告、診斷與分析",
            P("Larderia 不包含當機報告、效能追蹤或使用分析。若應用程式當機，裝置製造商可能會依你的系統設定收集當機紀錄。"),
        ),
        S(
            "第三方服務",
            UL([
                "<strong>Open Food Facts</strong>：以條碼查詢商品。只傳送條碼號碼，不傳送你的庫存。",
                "<strong>手機的地理編碼服務</strong>：用於上述的地址查詢。",
            ]),
        ),
        S(
            "保留與刪除",
            P("裝置上的資料會一直保留，直到你刪除應用程式或清除其儲存空間。iCloud 備份會保留在你的 iCloud 中，直到你刪除；寫入 Apple 健康或 Health Connect 的營養資訊會一直保留，直到你在該應用程式中刪除。"),
            P(f'請參閱<a href="{{delete_data_url}}">如何刪除你的資料</a>，或寄信至 {MAILTO}。'),
        ),
        S(
            "兒童隱私",
            P("Larderia 不以 13 歲以下兒童為對象。我們不會故意收集 13 歲以下兒童的個人資訊。"),
        ),
        S(
            "變更",
            P("我們可能會不時更新本政策。更新時，本頁頂端的「最後更新」日期會隨之變更。"),
        ),
        S(
            "聯絡我們",
            P(f"關於本政策的問題：{MAILTO}"),
        ),
    ],
}

DELETE_DATA_PAGES["zh-Hant"] = {
    "html_lang": "zh-Hant",
    "title": "刪除你的 Larderia 資料",
    "updated": "最後更新：2026年11月17日",
    "sections": [
        S(
            "沒有需要刪除的帳號",
            P("Larderia 沒有帳號，Cairn Studio 也不保存你的庫存副本。所有資料都在你的裝置上，以及你自己建立的備份中。請依下列步驟自行刪除。"),
        ),
        S(
            "裝置上的資料",
            OL([
                "如果想保留一份副本，請先匯出備份：<strong>設定</strong> → <strong>備份與還原</strong>。",
                "刪除 Larderia，或在手機設定中清除應用程式的儲存空間（Android）。",
            ]),
            P("這樣會從裝置上刪除庫存、家庭、餐點紀錄、照片和設定。"),
        ),
        S(
            "iCloud 備份（iPhone）",
            P("如果你曾開啟 iCloud 備份，刪除應用程式後 iCloud 中仍會保留一份副本。刪除方法："),
            OL([
                "在 Larderia 的設定中關閉 <strong>iCloud 備份</strong>（如果應用程式仍已安裝）。",
                "打開 iPhone 的 <strong>設定</strong> App → 你的名稱 → <strong>iCloud</strong> → <strong>管理帳號儲存空間</strong>。",
                "選擇 <strong>Larderia</strong>，然後點一下 <strong>從 iCloud 刪除資料</strong>。",
            ]),
        ),
        S(
            "Apple 健康與 Health Connect",
            P("如果你曾開啟健康資料匯出，餐點的營養資訊已寫入 Apple 健康或 Health Connect。刪除 Larderia 不會移除這些資料。請在「健康」App（Apple 健康）或 Health Connect 中刪除。"),
        ),
        S(
            "備份檔案",
            P("你匯出的備份檔案歸你所有。請在你儲存或分享它們的地方刪除。"),
        ),
        S(
            "需要協助？",
            P("寄信給我們，我們會一步步協助你。我們沒有你的資料，所以我們這邊沒有需要刪除的內容；但若你曾以電子郵件寄給我們備份檔案，我們會依你的要求刪除。"),
            CTA(f"寄信至 {EMAIL}", "Larderia%20%E5%88%AA%E9%99%A4%E8%B3%87%E6%96%99"),
            P('了解 Larderia 如何處理資料，請參閱我們的<a href="{privacy_url}">隱私權政策</a>。'),
        ),
    ],
}
