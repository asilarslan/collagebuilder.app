# Deutsche Inhaltsseiten für collagebuilder.app (siehe PAGES_SPEC.md). Die App-Oberfläche ist auf Deutsch übersetzt;
# UI-Begriffe und Stilnamen folgen den deutschen App-Labels (strings.xml). Nur Fakten aus dem Spec, keine Preise, Bewertungen oder Nutzerzahlen.

PAGES = [
dict(key="photo-grid", kind="k1", lang="de", path="/de/collagen/fotogitter/",
     title="Fotogitter erstellen: Raster-Collage mit 1 bis 100 Fotos",
     desc="Fotogitter erstellen: So legst du 1 bis 100 Fotos in ein sauberes Raster, wählst Abstände, Ränder und Ecken und exportierst scharf für Feed oder Druck.",
     h1="Fotogitter: die klassische Raster-Collage",
     intro="Ein Fotogitter ordnet deine Bilder in klaren Zeilen und Spalten an. Es ist die schnellste Art, viele Fotos ruhig und übersichtlich zu zeigen.",
     img="grid",
     body="""<h2>Was ein Fotogitter ausmacht</h2>
<p>Beim Fotogitter, oft auch Raster-Collage genannt, teilen sich alle Bilder eine gemeinsame Struktur. Zellen liegen bündig nebeneinander, Abstände sind überall gleich, und das Auge findet sofort Ordnung. Genau deshalb funktioniert das Raster fast immer: für zwei Bilder nebeneinander genauso wie für eine große Übersicht mit Dutzenden Schnappschüssen vom Sommerfest. Im Unterschied zur freien Collage entscheidest du nicht über jede Position einzeln, sondern über das System, also Anzahl der Zellen, Abstand, Rand und Ecken.</p>
<h2>Wann sich ein Raster lohnt</h2>
<ul>
<li><b>Viele ähnliche Fotos:</b> Eine Serie vom Wochenendtrip oder vom Kindergeburtstag wirkt im Raster aufgeräumt statt chaotisch.</li>
<li><b>Vergleiche:</b> Gleich große Zellen machen Unterschiede sichtbar, etwa bei Outfits, Gerichten oder Fortschritten.</li>
<li><b>Feed-Beiträge:</b> Ein Raster bleibt auch klein auf dem Handy gut lesbar.</li>
<li><b>Drucke und Poster:</b> Klare Linien sehen an der Wand ruhig und hochwertig aus.</li>
</ul>
<h2>Wie viele Fotos passen gut?</h2>
<div class="table-scroll"><table>
<tr><th>Anzahl Fotos</th><th>Wirkung</th><th>Tipp</th></tr>
<tr><td>2 bis 4</td><td>Ruhig, jedes Bild zählt</td><td>Ideal für Paare, Vorher-Momente oder ein Detail plus Übersicht</td></tr>
<tr><td>6 bis 9</td><td>Lebendig, gut für Geschichten</td><td>Ein starkes Bild in die Mitte oder oben links setzen</td></tr>
<tr><td>12 bis 30</td><td>Übersicht, Erinnerungsseite</td><td>Kleinere Abstände, eher für Druck oder große Bildschirme</td></tr>
<tr><td>Bis 100</td><td>Mosaik-Effekt</td><td>Farblich sortieren, als Poster drucken</td></tr>
</table></div>
<h2>Abstand, Rand und Ecken</h2>
<p>Ein schmaler weißer Abstand zwischen den Zellen lässt die Fotos atmen und wirkt modern. Ohne Abstand entsteht ein dichter Mosaik-Look, der bei sehr vielen Bildern gut aussieht, bei wenigen aber schnell unruhig wird. Ein Außenrand in gleicher Breite rahmt das Ganze ein, ähnlich wie ein Passepartout. Abgerundete Ecken machen das Raster weicher und verspielter, ideal für Kinder- oder Tierfotos; eckige Zellen wirken sachlicher.</p>
<h2>So erstellst du ein Fotogitter in der App</h2>
<ol>
<li>Öffne Collage Builder und tippe unten auf den orangen Plus-Button. Im Blatt „Erstellen“ wählst du unter „Wähle, wie du starten möchtest“ die Kachel Raster.</li>
<li>Wähle deine Fotos aus, 1 bis 100 sind möglich. Die App verteilt sie automatisch ausgewogen auf die Zellen.</li>
<li>Probiere verschiedene Layouts aus und stelle Abstände, Ränder und abgerundete Ecken ein.</li>
<li>Halte ein Foto lange gedrückt, um es mit einem anderen zu tauschen. Innerhalb jeder Zelle kannst du verschieben und zoomen, bis der Bildausschnitt stimmt.</li>
<li>Über „Anpassen“ und „Filter“ gleichst du Helligkeit und Farben an, damit die Bilder zusammenpassen.</li>
<li>Tippe auf „Exportieren“, wähle Format und Größe und speichere die Collage.</li>
</ol>
<h2>Exportieren für Feed und Druck</h2>
<p>Für soziale Netzwerke reicht meist Standard mit 1080×1350 im Hochformat 4:5 oder ein Quadrat mit 1080×1080. Diese Empfehlungen der Plattformen können sich ändern, prüfe sie daher kurz vor dem Posten. Für den Druck solltest du größer exportieren: Mit 300 DPI braucht ein Abzug im A4-Format etwa 2480×3508 Pixel. Exporte über 2160 px sind in der App Teil von Pro. JPEG ist der gute Allrounder, PNG lohnt sich bei Text und Grafiken, PDF eignet sich zum Drucken.</p>
<h2>Typische Fehler</h2>
<p>Am häufigsten stören abgeschnittene Köpfe am Zellrand. Prüfe deshalb jede Zelle einzeln und verschiebe das Motiv. Auch stark unterschiedliche Farbtemperaturen, etwa ein gelbstichiges Innenfoto neben einem kühlen Strandbild, lassen ein Raster zerfallen. Ein gemeinsamer Filter mit geringer Intensität hilft, ohne die Fotos zu verfälschen.</p>""",
     faq=[("Wie viele Fotos passen in ein Fotogitter?", "Im klassischen Raster von Collage Builder sind es 1 bis 100 Fotos. Die App verteilt sie automatisch und ausgewogen auf die Zellen."),
          ("Kann ich ein Foto in der Zelle verschieben?", "Ja. Du kannst in jeder Zelle verschieben und zoomen. Mit langem Tippen tauschst du zwei Fotos gegeneinander aus."),
          ("Welches Format ist für Instagram am besten?", "Hochformat 4:5 mit 1080×1350 Pixeln nimmt im Feed am meisten Platz ein. Quadratisch mit 1080×1080 ist die klassische Alternative. Die Empfehlungen können sich ändern.")],
     related=["freestyle-collage", "collage-design-tips", "collage-sizes-for-social-media"]),

dict(key="freestyle-collage", kind="k1", lang="de", path="/de/collagen/freestyle-collage/",
     title="Freistil-Collage: Fotos frei anordnen mit Ebenen und Text",
     desc="Freie Fotocollage gestalten: Bilder auf Ebenen platzieren, drehen und maskieren, dazu Schatten, Text, Sticker und Papierhintergrund. So gelingt der Look.",
     h1="Freistil-Collage: Fotos frei anordnen",
     intro="Bei der Freistil-Collage bestimmst du selbst, wo jedes Foto liegt, wie groß es ist und was darüber oder darunter liegt. Das Ergebnis wirkt persönlicher und lebendiger als ein starres Raster.",
     img="freestyle",
     body="""<h2>Was eine Freistil-Collage ist</h2>
<p>Eine freie Collage funktioniert wie ein Tisch voller Abzüge, die du nach Gefühl verschiebst. Fotos dürfen sich überlappen, schräg liegen, unterschiedlich groß sein und von Text, Formen oder Stickern begleitet werden. Statt eines festen Gitters arbeitest du mit Ebenen: Was oben liegt, verdeckt, was darunter liegt. So entstehen Seiten, die an Fotoalben, Pinnwände oder Magazinlayouts erinnern.</p>
<h2>Wofür sich der freie Stil eignet</h2>
<ul>
<li><b>Grußkarten und Einladungen</b> mit großem Titel und ein paar ausgewählten Fotos.</li>
<li><b>Erinnerungsseiten</b> im Scrapbook-Stil mit Papierhintergrund und kleinen Notizen.</li>
<li><b>Moodboards</b>, bei denen Bilder, Farben und Wörter zusammen eine Stimmung erzeugen.</li>
<li><b>Story-Formate</b> im Hochformat 9:16, wo ein Foto groß wirkt und kleinere es umrahmen.</li>
</ul>
<h2>Die Werkzeuge im Überblick</h2>
<ol class="checks">
<li><b>Ebenen und Gruppen</b> Ordne Fotos, Text und Sticker übereinander an und fasse zusammengehörige Elemente zu Gruppen zusammen, damit du sie gemeinsam verschieben kannst.</li>
<li><b>Hilfslinien und Einrasten</b> Hilfslinien und das Einrasten helfen, Elemente bündig auszurichten, auch wenn das Layout locker aussehen soll.</li>
<li><b>Masken</b> Mit „Maske“ gibst du einem Foto eine andere Form, etwa einen Kreis oder ein Rechteck mit weichen Ecken.</li>
<li><b>Rahmen und Schatten</b> Ein weißer Rahmen mit weichem Schatten lässt ein Foto wie einen echten Abzug wirken.</li>
<li><b>Text, Sticker, Formen</b> Überschriften in schönen Schriften, kleine Sticker und Formen setzen Akzente.</li>
<li><b>Papierhintergründe</b> Eine Papierstruktur macht aus der digitalen Seite eine Albumseite.</li>
</ol>
<h2>So baust du eine Freistil-Collage in der App</h2>
<ol>
<li>Tippe in Collage Builder unten auf den orangen Plus-Button und wähle im Blatt „Erstellen“ die Kachel Freistil.</li>
<li>Wähle ein Format, zum Beispiel 4:5 für den Feed oder 9:16 für eine Story, und lege einen Hintergrund fest.</li>
<li>Füge deine Fotos hinzu. Beginne mit dem wichtigsten Bild und gib ihm die größte Fläche.</li>
<li>Platziere die übrigen Fotos rundherum, drehe einzelne leicht und nutze die Hilfslinien, damit Abstände ungefähr gleich bleiben.</li>
<li>Ergänze Text und Sticker sparsam. Über „Ebenen“ im Editor änderst du die Reihenfolge.</li>
<li>Prüfe das Ganze verkleinert und tippe dann auf „Exportieren“.</li>
</ol>
<h2>Gestaltungstipps für freie Layouts</h2>
<p>Frei heißt nicht beliebig. Lege ein Hauptmotiv fest und ordne alles andere darum herum an. Drei bis sieben Fotos sind meist genug, mehr wirkt schnell überladen. Halte die Drehung klein, wenige Grad reichen für einen lässigen Look. Wiederhole Abstände und Rahmenbreiten, dann wirkt selbst eine verspielte Seite durchdacht. Bei Schrift gilt: höchstens zwei Schriftarten, eine für den Titel und eine für kurze Texte.</p>
<p>Lass bewusst leere Fläche. Weißraum ist kein verschenkter Platz, sondern gibt den Fotos Bühne. Und achte auf Blickrichtungen: Wenn eine Person nach rechts schaut, sollte sie eher links auf der Seite liegen, damit der Blick ins Bild führt.</p>
<h2>Export</h2>
<p>Für Social Media genügt meist die Standardgröße. Hast du viel feinen Text oder willst die Seite drucken, wähle eine höhere Auflösung und PNG oder PDF. Dein Entwurf bleibt unter „Projekte“ gespeichert, sodass du später weiter daran arbeiten kannst. Über die Suche und die Sortierung nach „Zuletzt“, „Name“ oder „Favoriten“ findest du ihn schnell wieder.</p>""",
     faq=[("Was ist der Unterschied zwischen Raster und Freistil?", "Raster ordnet Fotos automatisch in Zellen an. Im Freistil platzierst du jedes Foto selbst auf Ebenen und kannst überlappen, drehen, maskieren und Text oder Sticker hinzufügen."),
          ("Wie viele Fotos kann ich im Freistil verwenden?", "So viele, wie du möchtest. Für ein ruhiges Ergebnis empfehlen sich meist drei bis sieben Fotos pro Seite."),
          ("Kann ich die Collage später weiterbearbeiten?", "Ja. Deine Designs bleiben unter „Projekte“ gespeichert, und du kannst sie jederzeit wieder öffnen.")],
     related=["scrapbook-collage", "moodboard", "photo-grid"]),

dict(key="smart-collage", kind="k1", lang="de", path="/de/collagen/smart-collage/",
     title="Smart Collage: Automatisch passende Collage-Layouts finden",
     desc="Smart Collage analysiert deine Fotos auf dem Gerät und sortiert Designs in elf Stilen wie Minimal oder Filmisch. So nutzt du „Zufällig mischen“ und „Bestes verwenden“ richtig.",
     h1="Smart Collage: Layouts, die zu deinen Fotos passen",
     intro="Smart Collage nimmt dir die Suche nach dem passenden Layout ab. Du wählst Fotos, und die App schlägt fertig gestaltete Designs vor, sortiert danach, wie gut sie zu deinen Bildern passen.",
     img="smart",
     body="""<h2>Wie Smart Collage funktioniert</h2>
<p>Die meisten Collage-Apps zeigen dir zuerst Vorlagen und überlassen dir das Ausprobieren. Smart Collage geht den umgekehrten Weg: Du startest mit deinen Fotos. Die App misst auf deinem Gerät Gesichter, Motive, Schärfe, Ausrichtung und Farbe. Ein Hochformat-Porträt landet so eher in einer hohen Zelle, ein Panorama in einer breiten, und ein unscharfes Bild rutscht nach hinten. Auf dieser Grundlage werden Designs in elf Stilen bewertet und sortiert.</p>
<p>Wichtig für alle, die Wert auf Privatsphäre legen: Die Analyse läuft lokal. Deine Fotos werden dafür nicht hochgeladen.</p>
<h2>Die Stile</h2>
<p>Zu den elf Stilen gehören unter anderem diese:</p>
<ul>
<li><b>Minimal:</b> viel Weißraum, wenige Fotos, ruhige Wirkung.</li>
<li><b>Editorial:</b> klare Typografie und Layouts wie aus einer Reportage.</li>
<li><b>Magazin:</b> Titelseiten-Optik mit großem Hauptbild.</li>
<li><b>Filmisch:</b> breite, filmische Formate mit dunkler Stimmung.</li>
<li><b>Polaroid:</b> Sofortbild-Rahmen mit weißem Rand.</li>
<li><b>Mode und Luxus:</b> elegante Layouts für Outfits, Produkte oder besondere Anlässe.</li>
</ul>
<h2>Welche Fotos gut funktionieren</h2>
<ol class="checks">
<li><b>Scharfe Bilder</b> Schärfe fließt in die Bewertung ein. Verwackelte Fotos werden eher nach hinten sortiert.</li>
<li><b>Gemischte Ausrichtung</b> Eine Mischung aus Hoch- und Querformaten gibt der Auswahl mehr Möglichkeiten.</li>
<li><b>Klare Motive</b> Gesichter und Hauptmotive, die gut erkennbar sind, landen eher an einer passenden Stelle.</li>
<li><b>Ähnliche Farbwelt</b> Bilder aus derselben Situation ergeben meist harmonischere Vorschläge.</li>
</ol>
<h2>So nutzt du Smart Collage</h2>
<ol>
<li>Öffne Collage Builder und tippe auf dem Startbildschirm bei „Smart Collage – Fotos wählen, in Sekunden gestaltete Layouts erhalten“ auf „Ausprobieren“. Alternativ öffnest du mit dem orangen Plus-Button das Blatt „Erstellen“, in dem Smart Collage ganz oben steht.</li>
<li>Wähle deine Fotos aus.</li>
<li>Du siehst die Ergebnisse, sortiert danach, wie gut jedes Layout zu deinen Fotos passt. Ganz vorn steht der Vorschlag mit dem Label „Beste Übereinstimmung“, zum Beispiel ein Layout im Stil Filmisch.</li>
<li>Gefällt dir keiner der Vorschläge, tippe auf „Zufällig mischen“ und lass dir neue Varianten zeigen.</li>
<li>Tippe auf ein Design oder direkt auf „Bestes verwenden“, um es im Editor zu öffnen.</li>
<li>Passe Bildausschnitte, Filter und Text an und exportiere wie gewohnt.</li>
</ol>
<h2>Tipps für bessere Vorschläge</h2>
<p>Gib Smart Collage eine durchdachte Auswahl statt aller Fotos des Tages. Fünf bis zehn starke Bilder ergeben in der Regel stimmigere Designs als dreißig ähnliche. Sortiere Doppelte vorher aus und behalte von einer Serie nur das beste Bild. Wenn ein Stil dir gefällt, aber ein Foto nicht passt, öffne das Design und tausche das Bild im Editor über „Ersetzen“ aus.</p>
<p>Nutze die Vorschläge auch als Inspiration. Manchmal zeigt ein Magazin- oder Editorial-Layout eine Anordnung, auf die du selbst nicht gekommen wärst, und du kannst sie danach im Freistil weiterentwickeln.</p>
<h2>Smart Collage und Pro</h2>
<p>Smart Collage gehört zu den Funktionen von Collage Builder Pro, dem optionalen Abo. Neue Abonnenten können bei der wöchentlichen Variante, sofern berechtigt, drei Tage kostenlos testen.</p>
<h2>Häufige Stolpersteine</h2>
<p>Wirken die Vorschläge unpassend, liegt es oft an der Auswahl. Sehr dunkle Bilder, viele fast identische Aufnahmen oder Screenshots zwischen echten Fotos machen es schwer, ein stimmiges Design zu finden. Entferne solche Bilder und starte neu. Auch ein einzelnes Querformat zwischen lauter Hochformaten kann die Auswahl einschränken. Hast du ein Design gefunden, das fast perfekt ist, lohnt sich der Feinschliff im Editor: Bildausschnitt in der Zelle verschieben, einen Filter mit geringer Intensität über alle Fotos legen und die Ränder prüfen. So wird aus dem automatischen Vorschlag schnell ein Design, das sich nach dir anfühlt.</p>""",
     faq=[("Werden meine Fotos für Smart Collage hochgeladen?", "Nein. Gesichter, Motive, Schärfe, Ausrichtung und Farbe werden direkt auf deinem Gerät gemessen. Die Fotos verlassen dein Handy nicht."),
          ("Was macht „Zufällig mischen“?", "„Zufällig mischen“ erzeugt neue Varianten aus deinen Fotos, wenn dir die aktuellen Vorschläge nicht gefallen. Mit „Bestes verwenden“ öffnest du den bestplatzierten Vorschlag direkt im Editor."),
          ("Welche Stile gibt es?", "Insgesamt elf, darunter Minimal, Editorial, Magazin, Filmisch, Polaroid, Mode und Luxus.")],
     related=["magazine-collage", "choosing-photos-for-a-collage", "photo-grid"]),

dict(key="instagram-carousel", kind="k1", lang="de", path="/de/collagen/instagram-karussell/",
     title="Nahtloses Instagram-Karussell erstellen: Panorama-Slides",
     desc="Nahtloses Instagram-Karussell erstellen: Fotos und Text über mehrere Slides verteilen, die beim Wischen perfekt anschließen. Mit Formaten und Schnitt-Tipps.",
     h1="Nahtloses Instagram-Karussell gestalten",
     intro="Ein nahtloses Karussell verbindet mehrere Slides zu einem langen Bild, das beim Wischen weiterläuft. So wird aus einem einfachen Beitrag eine kleine Geschichte.",
     img="editor",
     body="""<h2>Was ein nahtloses Karussell ist</h2>
<p>Bei einem normalen Karussell-Beitrag stehen die Bilder für sich. Bei einem nahtlosen Karussell gestaltest du dagegen eine breite Fläche, die anschließend in gleich große Slides geschnitten wird. Ein Foto, ein Schriftzug oder eine Linie kann über die Kante von Slide 1 in Slide 2 weiterlaufen. Beim Wischen entsteht der Eindruck eines durchgehenden Panoramas, das Neugier auf die nächste Slide macht.</p>
<h2>Wofür sich das Format eignet</h2>
<ul>
<li><b>Reiseberichte:</b> Ein Panorama als Einstieg, danach Details vom Weg.</li>
<li><b>Jahres- oder Monatsrückblicke:</b> Fotos wandern chronologisch über die Slides.</li>
<li><b>Vorstellungen:</b> Ein Projekt, ein Produkt oder ein Team, Schritt für Schritt erzählt.</li>
<li><b>Anleitungen:</b> Ein Titel auf Slide 1, jeder Schritt auf einer eigenen Fläche.</li>
</ul>
<h2>Das richtige Format</h2>
<p>Jede Slide muss exakt gleich groß sein. Im Hochformat 4:5 mit 1080×1350 Pixeln nimmt jede Slide im Feed die meiste Fläche ein. Quadratisch mit 1080×1080 ist die klassische Alternative. Bei drei Slides im Hochformat entspricht die Gesamtfläche also 3240×1350 Pixeln. Die Empfehlungen der Plattform können sich ändern, prüfe sie deshalb vor dem Posten.</p>
<div class="table-scroll"><table>
<tr><th>Slides</th><th>Gesamtfläche bei 4:5</th><th>Gesamtfläche bei 1:1</th></tr>
<tr><td>2</td><td>2160×1350</td><td>2160×1080</td></tr>
<tr><td>3</td><td>3240×1350</td><td>3240×1080</td></tr>
<tr><td>5</td><td>5400×1350</td><td>5400×1080</td></tr>
</table></div>
<h2>So erstellst du ein Karussell in der App</h2>
<ol>
<li>Tippe in Collage Builder unten auf den orangen Plus-Button und wähle im Blatt „Erstellen“ die Kachel Karussell („Ein nahtloses Design über wischbare Posts hinweg“).</li>
<li>Lege unter „Slides“ die Anzahl der Slides und das Format fest.</li>
<li>Platziere deine Fotos auf der durchgehenden Fläche. Lass bewusst ein Bild über eine Slide-Kante laufen, das ist der Effekt, der zum Wischen einlädt.</li>
<li>Ergänze einen Titel auf der ersten Slide und bei Bedarf Sticker oder Formen als verbindende Elemente.</li>
<li>Tippe auf „Exportieren“. Das Design läuft über alle Slides, und jede Slide wird der Reihe nach als eigenes Bild exportiert; mit „Als ZIP bündeln“ hast du alle Dateien zusammen.</li>
</ol>
<h2>Tipps für ein Karussell, das funktioniert</h2>
<ol class="checks">
<li><b>Starke erste Slide</b> Sie entscheidet, ob jemand weiterwischt. Ein klares Motiv und ein kurzer Titel wirken am besten.</li>
<li><b>Gesichter weg von den Kanten</b> Auf der Schnittlinie wirkt ein Gesicht zerteilt, vor allem wenn eine Plattform die Slides mit Abstand anzeigt.</li>
<li><b>Text nie über die Kante</b> Fotos dürfen weiterlaufen, Wörter besser nicht. Sonst ist die Botschaft auf keiner Slide lesbar.</li>
<li><b>Ein roter Faden</b> Eine durchgehende Linie, ein Farbband oder ein wiederkehrender Hintergrund verbindet die Slides optisch.</li>
<li><b>Letzte Slide als Abschluss</b> Ein ruhiges Bild oder eine kurze Botschaft rundet den Beitrag ab.</li>
</ol>
<h2>Hochladen</h2>
<p>Lade die Slides in der nummerierten Reihenfolge hoch, Slide 1 zuerst. Prüfe in der Vorschau der Plattform, ob kein Zuschnitt automatisch angewendet wird, denn dann würden die Kanten nicht mehr passen. Der Export von Karussells ist Teil von Pro.</p>
<h2>Häufige Fehler</h2>
<p>Der Klassiker ist eine erste Slide ohne klares Motiv, etwa nur ein Stück Himmel, weil das Panorama zufällig dort beginnt. Plane deshalb zuerst Slide 1 und baue den Rest darum herum. Ebenfalls häufig: zu viele kleine Fotos auf einer Fläche. Auf dem Handy sieht jede Slide nur so groß aus wie ein einzelner Beitrag, also sollte jedes Foto mindestens ein Viertel der Slide einnehmen. Und vergiss nicht, dass Plattformen am Rand oft Bedienelemente einblenden. Halte wichtige Details deshalb etwas vom äußeren Rand entfernt, dann bleibt alles sichtbar, egal auf welchem Gerät der Beitrag angesehen wird.</p>""",
     faq=[("Warum passen meine Slides beim Wischen nicht zusammen?", "Meist hat die Plattform ein Bild zugeschnitten, weil die Slides nicht exakt gleich groß waren. Achte darauf, dass alle Slides dasselbe Format haben, und lade sie in der richtigen Reihenfolge hoch."),
          ("Wie viele Slides sind sinnvoll?", "Drei bis fünf Slides funktionieren für die meisten Geschichten gut. Mehr lohnt sich bei Anleitungen oder Rückblicken."),
          ("Kann ich auch ein einzelnes Panorama teilen?", "Ja. Für ein einzelnes breites Bild gibt es auf dieser Website einen kostenlosen Karussell-Teiler im Browser. Mehrere Fotos mit Text gestaltest du in der App mit Karussell.")],
     related=["collage-sizes-for-social-media", "travel-collage", "year-in-review"]),

dict(key="before-and-after", kind="k1", lang="de", path="/de/collagen/vorher-nachher-bild/",
     title="Vorher-nachher-Bild erstellen: Fotos direkt vergleichen",
     desc="Vorher-nachher-Bild erstellen: nebeneinander, übereinander oder diagonal, mit Schieberegler zum Vergleichen. Tipps zu Perspektive, Licht und Export fürs Teilen.",
     h1="Vorher-nachher-Bild erstellen",
     intro="Ein Vorher-nachher-Bild zeigt eine Veränderung auf einen Blick. Damit der Vergleich überzeugt, kommt es weniger auf Effekte an als auf gleiche Perspektive und gleiches Licht.",
     img="before-after",
     body="""<h2>Wofür Vorher-nachher-Vergleiche funktionieren</h2>
<p>Kaum ein Bildformat erzählt so schnell eine Geschichte wie der direkte Vergleich. Links das alte Wohnzimmer, rechts das renovierte. Oben der verwilderte Garten im März, unten derselbe Garten im Juli. Ein Vorher-nachher-Bild braucht keine langen Erklärungen, weil das Auge den Unterschied sofort selbst entdeckt.</p>
<ul>
<li><b>Renovierung und Einrichtung:</b> Zimmer, Möbel, Balkon oder Fassade.</li>
<li><b>Garten und Pflanzen:</b> Wachstum über Wochen oder Jahreszeiten.</li>
<li><b>Fotobearbeitung:</b> das Originalfoto neben der bearbeiteten Version.</li>
<li><b>Kinder und Haustiere:</b> derselbe Platz auf dem Sofa, ein Jahr später.</li>
<li><b>Handwerk und Hobby:</b> restaurierte Fahrräder, aufgearbeitete Möbel, ein fertiges Strickstück.</li>
</ul>
<h2>Die drei Layouts</h2>
<div class="table-scroll"><table>
<tr><th>Layout</th><th>Passt zu</th><th>Hinweis</th></tr>
<tr><td>Nebeneinander</td><td>Hochformat-Fotos, Personen, Pflanzen</td><td>Der Klassiker, gut lesbar im Feed</td></tr>
<tr><td>Gestapelt</td><td>Querformat-Fotos, Räume, Landschaften</td><td>Übereinander, ideal für Stories im Format 9:16</td></tr>
<tr><td>Diagonal</td><td>Gleiche Perspektive, starke Unterschiede</td><td>Wirkt dynamisch, braucht exakt deckungsgleiche Fotos</td></tr>
</table></div>
<h2>Die wichtigste Regel: gleiche Perspektive</h2>
<p>Ein Vergleich überzeugt nur, wenn beide Fotos vom selben Standpunkt aus aufgenommen sind. Merke dir beim Vorher-Foto, wo du stehst und wie hoch du das Handy hältst. Ein Trick: Fotografiere das Vorher-Bild bewusst mit einem markanten Punkt, etwa einer Türkante oder einem Fensterrahmen, am Bildrand. Beim Nachher-Foto richtest du dich wieder daran aus. Auch der Zoom sollte gleich bleiben, nutze also beide Male dieselbe Kameralinse.</p>
<p>Fast genauso wichtig ist das Licht. Ein dunkles Vorher-Foto am Abend neben einem sonnigen Nachher-Foto am Mittag wirkt unfair, weil der Unterschied teilweise nur vom Licht kommt. Ehrliche Vergleiche entstehen zur gleichen Tageszeit und bei ähnlichem Wetter.</p>
<h2>So erstellst du den Vergleich in der App</h2>
<ol>
<li>Tippe in Collage Builder unten auf den orangen Plus-Button und wähle im Blatt „Erstellen“ die Kachel „Vorher & Nachher“ („Zwei Fotos nebeneinander vergleichen“). Wähle zuerst das Vorher-, dann das Nachher-Foto.</li>
<li>Die Fotos erscheinen mit den Beschriftungen „Vorher“ und „Nachher“ und einem Vergleichsregler in der Mitte. Ziehe den Griff hin und her, um die Bilder zu vergleichen. Die Beschriftungen lassen sich im Editor bearbeiten.</li>
<li>Wähle das Layout: „Nebeneinander“, „Gestapelt“ oder „Diagonal“.</li>
<li>Hast du die Reihenfolge vertauscht, tippe auf „Reihenfolge tauschen“.</li>
<li>Für weitere Anpassungen wie Text oder Filter tippe auf „Im Editor öffnen“.</li>
<li>Exportiere das Ergebnis über „Exportieren“.</li>
</ol>
<h2>Tipps für einen starken Vergleich</h2>
<ol class="checks">
<li><b>Ausschnitt angleichen</b> Verschiebe und zoome die Fotos, bis wichtige Linien wie Boden, Horizont oder Tischkante auf gleicher Höhe liegen.</li>
<li><b>Nachher nicht übertreiben</b> Wenn du das Nachher-Foto mit starkem Filter bearbeitest, wirkt der Vergleich unglaubwürdig. Kleine Korrekturen mit „Anpassen“ genügen.</li>
<li><b>Labels lesbar halten</b> Die Beschriftungen sollten auch auf dem Handy klein noch lesbar sein.</li>
<li><b>Hochformat für Social Media</b> „Nebeneinander“ im Format 4:5 oder „Gestapelt“ im Format 9:16 nutzt die Bildschirmfläche am besten.</li>
</ol>
<h2>Fotos von anderen Personen</h2>
<p>Zeigt dein Vergleich andere Menschen, etwa vor und nach einem Friseurbesuch, frag sie vorher, ob du das Bild teilen darfst. Verwende nur Fotos, an denen du die Rechte hast.</p>
<h2>Speichern und weiterverwenden</h2>
<p>Ein Vorher-nachher-Bild entsteht oft über Wochen. Speichere dein Vorher-Foto deshalb gleich nach der Aufnahme in einem eigenen Album, damit du es später schnell findest. Ist der Vergleich fertig, exportiere ihn im passenden Format für die Plattform, auf der du ihn zeigen willst, und behalte zusätzlich eine Version in hoher Auflösung.</p>""",
     faq=[("Welches Layout ist für Vorher-nachher am besten?", "Für Hochformat-Fotos eignet sich „Nebeneinander“, für Querformate wie Räume „Gestapelt“. Diagonal wirkt dynamisch, braucht aber Fotos mit exakt gleicher Perspektive."),
          ("Ich habe die Fotos falsch herum gewählt. Was nun?", "Tippe auf „Reihenfolge tauschen“, dann tauschen Vorher- und Nachher-Foto die Plätze."),
          ("Kann ich Text zum Vergleich hinzufügen?", "Ja. Über „Im Editor öffnen“ gelangst du in den Editor und kannst dort Text, Filter und Rahmen ergänzen.")],
     related=["photo-stitching", "collage-design-tips", "baby-month-by-month"]),

dict(key="moodboard", kind="k1", lang="de", path="/de/collagen/moodboard-erstellen/",
     title="Moodboard erstellen: Bilder, Farben und Ideen auf einer Seite",
     desc="Moodboard erstellen auf dem Handy: Bilder, Farbpalette und Stichworte zu einer Stimmung bündeln, ob für Hochzeit, Einrichtung oder Projekt. So gehst du vor.",
     h1="Moodboard erstellen: Stimmung sichtbar machen",
     intro="Ein Moodboard sammelt Bilder, Farben und Texturen, die zusammen eine Stimmung beschreiben. Es hilft dir, eine Idee zu klären, bevor du Geld, Zeit oder Arbeit hineinsteckst.",
     img="white-room",
     body="""<h2>Wozu ein Moodboard gut ist</h2>
<p>Worte wie „gemütlich“, „hell“ oder „elegant“ bedeuten für jeden etwas anderes. Ein Moodboard ersetzt diese vagen Begriffe durch Bilder. Wer ein Zimmer neu einrichten will, sammelt Fotos von Möbeln, Stoffen und Lichtstimmungen. Wer eine Hochzeit plant, legt Blumen, Kleider, Deko und Farben zusammen. Und wer ein Fotoprojekt vorbereitet, zeigt dem Team auf einer Seite, wie die Bilder am Ende wirken sollen.</p>
<ul>
<li><b>Einrichtung und Renovierung:</b> Möbel, Wandfarben, Böden und Pflanzen.</li>
<li><b>Hochzeit und Feste:</b> Farbschema, Blumen, Tischdeko, Kleidung.</li>
<li><b>Mode und Styling:</b> Outfits für eine Saison oder eine Reise.</li>
<li><b>Kreative Projekte:</b> Look für ein Fotoshooting, ein Logo oder einen Blog.</li>
</ul>
<h2>Was auf ein gutes Moodboard gehört</h2>
<ol class="checks">
<li><b>Ein Hauptbild</b> Ein Foto, das die Stimmung am besten trifft, bekommt die größte Fläche.</li>
<li><b>Details und Texturen</b> Nahaufnahmen von Stoff, Holz, Stein oder Papier geben dem Board Tiefe.</li>
<li><b>Eine Farbpalette</b> Drei bis sechs Farbfelder, die aus den Bildern stammen, machen die Stimmung greifbar.</li>
<li><b>Wenige Stichworte</b> Zwei oder drei Wörter wie „warm, natürlich, ruhig“ fassen das Board zusammen.</li>
<li><b>Weißraum</b> Etwas Luft zwischen den Elementen sorgt dafür, dass das Board nicht wie eine wahllose Sammlung wirkt.</li>
</ol>
<h2>Bilder sammeln, aber richtig</h2>
<p>Am stärksten ist ein Moodboard aus eigenen Fotos: der Stoff im Laden, die Farbe einer Hauswand im Urlaub, das Licht am Morgen im Schlafzimmer. Fotografiere im Alltag alles, was dich anspricht, und sortiere später aus. Wenn du Bilder aus anderen Quellen verwendest, nutze das Board nur privat und teile es nicht öffentlich, sofern du nicht die Rechte daran hast.</p>
<p>Weniger ist mehr. Zehn bis fünfzehn Bilder reichen meist völlig. Wenn ein Foto nicht klar zur Stimmung beiträgt, fliegt es raus, auch wenn es schön ist.</p>
<h2>So erstellst du ein Moodboard in der App</h2>
<ol>
<li>Tippe in Collage Builder unten auf den orangen Plus-Button und wähle im Blatt „Erstellen“ die Kachel Moodboard („Fotos mit einer daraus abgeleiteten Palette“). Alternativ findest du unter „Vorlagen“ die Kategorie Moodboard, oder du startest mit Freistil für volle Freiheit.</li>
<li>Füge dein Hauptbild hinzu und platziere es groß, zum Beispiel oben links oder in der Mitte.</li>
<li>Ordne Detailfotos und Texturen darum herum an. Die Hilfslinien helfen dir, Abstände gleichmäßig zu halten.</li>
<li>Im Moodboard erscheint automatisch die „Palette aus deinen Fotos“. In anderen Designs ziehst du die Farben im Editor über „Palette“ heraus und tippst auf eine Farbe, um sie auf den Hintergrund anzuwenden.</li>
<li>Setze ein bis drei Stichworte in einer schlichten Schrift.</li>
<li>Exportiere als PNG für scharfe Farbfelder und Text oder als PDF, wenn du das Board ausdrucken oder weitergeben willst.</li>
</ol>
<h2>Layout-Tipps</h2>
<p>Ordne ähnliche Farben nebeneinander an, dann wirkt das Board ruhig. Kontraste setzt du bewusst als Akzent, nicht zufällig. Ein heller, neutraler Hintergrund lässt die Bilder sprechen; ein Papierhintergrund gibt dem Board einen handgemachten Charakter. Für die Arbeit am Handy passt das Hochformat 4:5 oder 9:16, für Präsentationen am Laptop das Querformat 16:9.</p>
<p>Und schließlich: Ein Moodboard darf sich verändern. Speichere es unter „Projekte“, öffne es nach ein paar Tagen erneut und prüfe, ob es die Stimmung noch trifft. Oft fällt erst dann auf, welches Bild nicht passt.</p>""",
     faq=[("Wie viele Bilder braucht ein Moodboard?", "Meist reichen zehn bis fünfzehn Bilder plus eine Farbpalette mit drei bis sechs Farben. Weniger, aber treffende Bilder wirken klarer."),
          ("Welches Format eignet sich?", "Für das Handy Hochformat 4:5 oder 9:16, für Präsentationen am Bildschirm Querformat 16:9. Zum Drucken empfiehlt sich PDF."),
          ("Darf ich Bilder aus dem Internet verwenden?", "Für ein privates Board zur Ideensammlung ja, öffentlich teilen solltest du nur Bilder, an denen du die Rechte hast. Am besten wirken ohnehin eigene Fotos.")],
     related=["freestyle-collage", "wedding-collage", "collage-design-tips"]),

dict(key="photo-stitching", kind="k1", lang="de", path="/de/collagen/fotos-zusammenfuegen/",
     title="Fotos zusammenfügen: Bilder nebeneinander oder untereinander",
     desc="Fotos zusammenfügen auf Android: zwei oder mehr Bilder nahtlos nebeneinander oder untereinander setzen, etwa für Screenshots, Panoramen oder Rezepte. So geht's.",
     h1="Fotos zusammenfügen: nebeneinander oder untereinander",
     intro="Manchmal brauchst du keine aufwendige Collage, sondern einfach zwei oder mehr Bilder in einem. Beim Zusammenfügen werden Fotos ohne Umwege aneinandergesetzt.",
     img="quiet-pair",
     body="""<h2>Was Fotos zusammenfügen bedeutet</h2>
<p>Beim Zusammenfügen, englisch Photo Stitching und in Collage Builder „Naht“ genannt, entsteht aus mehreren Bildern ein einziges langes oder breites Bild. Die Fotos liegen direkt aneinander, oben und unten oder links und rechts, ohne verspieltes Layout. Das Ergebnis ist schlicht, aber praktisch: eine Datei statt vieler, die sich leicht verschicken, posten oder ausdrucken lässt.</p>
<h2>Typische Anwendungen</h2>
<ul>
<li><b>Lange Screenshots:</b> Ein Chatverlauf, eine Wegbeschreibung oder eine Bestellbestätigung über mehrere Bildschirme.</li>
<li><b>Rezepte Schritt für Schritt:</b> Zutaten, Zubereitung und fertiges Gericht untereinander.</li>
<li><b>Selbst gebaute Panoramen:</b> Mehrere Fotos einer Aussicht nebeneinander.</li>
<li><b>Zwei Fotos im Vergleich:</b> zwei Outfits, zwei Farbvarianten, zwei Angebote.</li>
<li><b>Fotostreifen:</b> drei oder vier Schnappschüsse untereinander wie aus dem Fotoautomaten.</li>
</ul>
<h2>Nebeneinander oder untereinander?</h2>
<div class="table-scroll"><table>
<tr><th>Richtung</th><th>Gut für</th><th>Beachten</th></tr>
<tr><td>Untereinander („Vertikal“)</td><td>Screenshots, Rezepte, Fotostreifen, Stories</td><td>Gleiche Breite für alle Bilder, damit keine Ränder entstehen</td></tr>
<tr><td>Nebeneinander („Horizontal“)</td><td>Panoramen, Vergleiche, Paar-Fotos</td><td>Gleiche Höhe und ähnlicher Horizont</td></tr>
</table></div>
<p>Untereinander gesetzte Bilder werden schnell sehr lang. Für Messenger ist das kein Problem, für einen Feed-Beitrag eher schon, weil Plattformen extreme Formate oft zuschneiden. Für eine Story im Format 9:16 passen zwei bis drei Querformat-Fotos untereinander meist gut.</p>
<h2>So fügst du Fotos in der App zusammen</h2>
<ol>
<li>Tippe in Collage Builder unten auf den orangen Plus-Button und wähle im Blatt „Erstellen“ die Kachel Naht („Fotos zu einem langen Bild verbinden“).</li>
<li>Wähle die Fotos in der Reihenfolge, in der sie erscheinen sollen.</li>
<li>Wähle „Vertikal“, um die Bilder untereinander zu setzen, oder „Horizontal“ für nebeneinander. Über „Abstand“ legst du fest, ob zwischen den Bildern eine Lücke bleibt.</li>
<li>Prüfe die Übergänge und passe bei Bedarf den Ausschnitt einzelner Fotos mit dem Werkzeug „Zuschneiden“ an.</li>
<li>Mit „Anpassen“ gleichst du Helligkeit und Farbe an, damit die Teile wie aus einem Guss wirken.</li>
<li>Tippe auf „Exportieren“ und speichere als JPEG oder, bei Screenshots mit viel Text, als PNG.</li>
</ol>
<p>Alternativ kannst du auch über Raster ein Layout mit zwei oder drei Zellen in einer Reihe wählen und den Abstand auf null setzen. Das ist praktisch, wenn du die Fotos in gleich große Felder zwingen willst.</p>
<h2>Tipps für saubere Übergänge</h2>
<ol class="checks">
<li><b>Gleiche Belichtung</b> Bei Panoramen aus mehreren Fotos fallen Helligkeitssprünge sofort auf. Gleiche sie mit „Anpassen“ aus.</li>
<li><b>Horizont auf einer Höhe</b> Nebeneinander gesetzte Landschaftsfotos wirken nur stimmig, wenn der Horizont durchläuft.</li>
<li><b>Überflüssiges abschneiden</b> Bei Screenshots Statusleisten und doppelte Bereiche wegschneiden, damit der Text flüssig weiterläuft.</li>
<li><b>Persönliches entfernen</b> Bei Chats und Bestellungen Namen, Telefonnummern oder Adressen vor dem Teilen abschneiden.</li>
</ol>
<h2>Export und Qualität</h2>
<p>Lange Bilder werden schnell sehr groß. Für das Versenden per Messenger genügt die Standardgröße; Messenger komprimieren Bilder meist ohnehin. Willst du das Ergebnis drucken, zum Beispiel einen Fotostreifen, exportiere in hoher Auflösung. Für Text eignet sich PNG, weil Buchstaben scharf bleiben. Da die App deine Fotos auf dem Gerät verarbeitet, bleiben auch private Screenshots auf deinem Handy, bis du sie selbst teilst.</p>
<h2>Zusammenfügen oder Collage?</h2>
<p>Die Grenze ist fließend. Als Faustregel gilt: Wenn die Bilder eine Abfolge zeigen, die man von oben nach unten oder von links nach rechts liest, ist das einfache Zusammenfügen die bessere Wahl. Wenn die Bilder gleichwertig nebeneinanderstehen oder ein Bild klar der Star ist, lohnt sich eine richtige Collage mit Raster oder freiem Layout. Beides kannst du in derselben App ausprobieren und das Ergebnis direkt vergleichen.</p>""",
     faq=[("Wie füge ich zwei Fotos nebeneinander zusammen?", "Öffne in Collage Builder über den Plus-Button die Kachel Naht und wähle „Horizontal“, oder nutze unter Raster ein Layout mit zwei Zellen in einer Reihe und setze den Abstand auf null."),
          ("Welches Format eignet sich für zusammengefügte Screenshots?", "PNG, weil Text darin scharf bleibt. Für Fotos ist JPEG die platzsparende Wahl."),
          ("Werden meine Screenshots irgendwo hochgeladen?", "Nein. Die App verarbeitet Fotos auf deinem Gerät. Sie verlassen es nur, wenn du sie exportierst und selbst teilst.")],
     related=["before-and-after", "photo-grid", "instagram-carousel"]),

dict(key="scrapbook-collage", kind="k1", lang="de", path="/de/collagen/scrapbook-collage/",
     title="Scrapbook-Collage: Digitale Albumseite mit Fotos und Notizen",
     desc="Scrapbook-Collage digital gestalten: Fotos mit Papierhintergrund, Rahmen, Schatten, Stickern und persönlichen Notizen zu einer Erinnerungsseite verbinden.",
     h1="Scrapbook-Collage: Erinnerungen wie im Album",
     intro="Eine Scrapbook-Collage sieht aus wie eine liebevoll gestaltete Albumseite mit Fotos, Papier, kleinen Notizen und Dekoration. Digital geht das ohne Kleber und Schere, aber mit demselben Charme.",
     img="project",
     body="""<h2>Was eine Scrapbook-Seite ausmacht</h2>
<p>Scrapbooking kommt aus dem Basteln: Fotos werden auf farbiges Papier geklebt, mit Washi-Tape, Eintrittskarten, Stickern und kurzen Notizen ergänzt. Jede Seite erzählt einen Moment, einen Tag oder eine Reise. Die digitale Scrapbook-Collage übernimmt diesen Look. Fotos liegen leicht schräg, haben weiße Ränder und weiche Schatten, als wären es echte Abzüge. Dazu kommen ein Papierhintergrund, Sticker und ein paar Worte, die den Moment festhalten.</p>
<h2>Anlässe für eine Scrapbook-Collage</h2>
<ul>
<li><b>Urlaub und Ausflüge:</b> eine Seite pro Tag oder pro Ort.</li>
<li><b>Babys erstes Jahr:</b> Meilensteine mit Datum und kleinen Anekdoten.</li>
<li><b>Freundschaft:</b> Erinnerungen an gemeinsame Abende, Konzerte oder Reisen.</li>
<li><b>Schulzeit und Abschluss:</b> Klassenfahrt, Abiball, letzter Schultag.</li>
<li><b>Geschenke:</b> eine persönliche Seite zum Geburtstag oder Jahrestag.</li>
</ul>
<h2>Die Zutaten</h2>
<ol class="checks">
<li><b>Papierhintergrund</b> Kraftpapier, cremefarbenes Papier oder ein zarter Farbton schaffen sofort Album-Atmosphäre.</li>
<li><b>Fotos mit Rand</b> Ein weißer Rahmen und ein weicher Schatten machen aus jedem Bild einen Abzug zum Anfassen.</li>
<li><b>Leichte Drehung</b> Ein paar Grad nach links oder rechts wirken lässig, wie von Hand gelegt.</li>
<li><b>Sticker und Formen</b> Herzen, Sterne, Pfeile oder Formen, die wie Klebeband aussehen, verbinden Fotos und Text.</li>
<li><b>Kurze Notizen</b> Datum, Ort, ein Zitat oder ein Insider-Witz. Ein bis drei Zeilen genügen.</li>
</ol>
<h2>So gestaltest du eine Scrapbook-Seite in der App</h2>
<ol>
<li>Tippe in Collage Builder unten auf den orangen Plus-Button und wähle im Blatt „Erstellen“ die Kachel Scrapbook („Papier, Klebeband und handgeschriebene Notizen“) oder Erinnerungen („Layouts für Familie und Erinnerungen“). Sie geben dir eine fertige Grundstruktur.</li>
<li>Für volle Freiheit wählst du dort stattdessen Freistil und legst unter „Hintergrund“ einen Papierhintergrund fest.</li>
<li>Füge drei bis sechs Fotos hinzu. Ein Bild darf größer sein, die anderen gruppieren sich darum.</li>
<li>Gib den Fotos über „Rahmen“ einen Rand und aktiviere über „Schatten“ einen weichen Schatten. Drehe einzelne Bilder leicht.</li>
<li>Setze Sticker sparsam ein, zum Beispiel an Ecken, als würden sie das Foto festhalten.</li>
<li>Ergänze Text in einer verspielten Schrift für Überschriften und einer gut lesbaren für Notizen.</li>
<li>Exportiere die Seite. Für ein Fotobuch oder einen Ausdruck wählst du eine hohe Auflösung oder PDF.</li>
</ol>
<h2>Gestaltungstipps</h2>
<p>Lege eine Farbwelt fest, bevor du Sticker auswählst. Wenn Papier, Sticker und Schrift zwei, drei Farbtöne aus deinen Fotos aufgreifen, wirkt die Seite stimmig statt bunt zusammengewürfelt. Überlappungen sind erlaubt, sollten aber keine Gesichter verdecken. Lass am Rand etwas Platz, dann wirkt die Seite großzügig, und beim Drucken wird nichts Wichtiges abgeschnitten.</p>
<p>Wenn du eine ganze Serie gestaltest, etwa für ein Urlaubsalbum, behalte Papier, Schriften und Rahmen über alle Seiten bei. So entsteht ein zusammenhängendes Album. Gespeicherte Seiten findest du unter „Projekte“ und kannst sie dort als Vorlage für die nächste Seite nutzen.</p>
<h2>Drucken oder teilen</h2>
<p>Für Social Media eignet sich das Hochformat 4:5. Für einen Ausdruck im Format A4 brauchst du bei 300 DPI etwa 2480×3508 Pixel; Exporte über 2160 px gehören in der App zu Pro. Eine gedruckte Scrapbook-Seite im Rahmen ist übrigens ein schönes, persönliches Geschenk, gerade für Großeltern, die Fotos lieber an der Wand als auf dem Bildschirm sehen. Schreib dann ruhig etwas mehr dazu, etwa wer auf den Fotos zu sehen ist und wann sie entstanden sind.</p>""",
     faq=[("Brauche ich für eine Scrapbook-Collage Bastelmaterial?", "Nein. Papierhintergründe, Rahmen, Schatten, Sticker und Schriften gibt es digital in der App. Du brauchst nur deine Fotos."),
          ("Wie viele Fotos passen auf eine Scrapbook-Seite?", "Drei bis sechs Fotos sind ideal. So bleibt Platz für Notizen und Dekoration, ohne dass die Seite überladen wirkt."),
          ("Kann ich die Seiten für ein Fotobuch drucken?", "Ja. Exportiere in hoher Auflösung oder als PDF. Für A4 bei 300 DPI sind etwa 2480×3508 Pixel nötig.")],
     related=["freestyle-collage", "travel-collage", "print-a-photo-collage"]),

dict(key="magazine-collage", kind="k1", lang="de", path="/de/collagen/magazin-collage/",
     title="Magazin-Collage: Fotos im Look einer Zeitschrift gestalten",
     desc="Magazin-Collage erstellen: Fotos wie ein Titelblatt oder eine Modestrecke gestalten, mit großem Hauptbild, starker Typografie und Stilen wie Magazin.",
     h1="Magazin-Collage: dein Foto auf dem Titelblatt",
     intro="Eine Magazin-Collage gibt deinen Fotos den Auftritt einer Zeitschrift: ein großes Hauptbild, klare Typografie und viel Raum. Sie eignet sich für Porträts, Outfits, Reisen und besondere Anlässe.",
     img="magazine",
     body="""<h2>Was den Magazin-Look ausmacht</h2>
<p>Zeitschriften arbeiten mit wenigen, aber konsequenten Mitteln. Ein starkes Foto füllt die Seite, eine große Überschrift setzt den Ton, und kleinere Bilder oder Textzeilen ordnen sich unter. Viel Weißraum und eine strenge Ausrichtung sorgen dafür, dass alles hochwertig wirkt. Genau diese Prinzipien übernimmt eine Magazin-Collage. Sie wirkt dadurch weniger wie ein Fotoalbum und mehr wie eine gestaltete Seite, die man gerne länger betrachtet.</p>
<h2>Wofür sich der Stil eignet</h2>
<ul>
<li><b>Porträts und Geburtstage:</b> die Hauptperson als Titelstar mit einer augenzwinkernden Schlagzeile.</li>
<li><b>Mode und Outfits:</b> ein Ganzkörperfoto plus Details wie Schuhe, Tasche oder Schmuck.</li>
<li><b>Reisen:</b> ein Landschaftsfoto als Aufmacher und kleinere Eindrücke wie in einer Reportage.</li>
<li><b>Hochzeiten und Jubiläen:</b> elegante Seiten im Stil von Luxus oder Editorial.</li>
<li><b>Produkte und Projekte:</b> ein Gericht, ein Möbelstück oder ein selbst gemachtes Objekt in Szene gesetzt.</li>
</ul>
<h2>Die Stile im Vergleich</h2>
<div class="table-scroll"><table>
<tr><th>Stil</th><th>Wirkung</th><th>Passende Fotos</th></tr>
<tr><td>Magazin</td><td>Titelblatt mit großem Hauptbild</td><td>Porträts, Personen mit Blick in die Kamera</td></tr>
<tr><td>Editorial</td><td>Ruhige Reportage-Seite mit klarer Typografie</td><td>Reisen, Alltagsszenen, Serien</td></tr>
<tr><td>Mode</td><td>Modestrecke mit Details</td><td>Outfits, Ganzkörperfotos, Accessoires</td></tr>
<tr><td>Luxus</td><td>Elegant, zurückhaltend, edel</td><td>Hochzeit, Schmuck, festliche Anlässe</td></tr>
</table></div>
<h2>Die richtigen Fotos</h2>
<ol class="checks">
<li><b>Ein starkes Hauptbild</b> Hochformat, scharf, mit klarem Motiv und etwas freier Fläche oben oder seitlich für den Titel.</li>
<li><b>Ruhiger Hintergrund</b> Eine Wand, Himmel oder unscharfer Hintergrund lassen Platz für Schrift.</li>
<li><b>Ergänzende Details</b> Zwei bis vier kleinere Bilder, die etwas Neues zeigen, statt das Hauptbild zu wiederholen.</li>
<li><b>Einheitliche Farbwelt</b> Ein gemeinsamer Filter, etwa Mono für Schwarz-Weiß, verstärkt den Zeitschriften-Charakter.</li>
</ol>
<h2>So erstellst du eine Magazin-Collage in der App</h2>
<ol>
<li>Der schnellste Weg in Collage Builder: Tippe auf „Ausprobieren“ bei Smart Collage, wähle deine Fotos und schau, ob ein Magazin-, Editorial-, Mode- oder Luxus-Design weit oben steht.</li>
<li>Alternativ tippst du auf den orangen Plus-Button und wählst im Blatt „Erstellen“ die Kachel Magazin („Editorial-Titel und Doppelseiten“), oder du öffnest „Vorlagen“ und filterst mit den Stil-Chips nach Editorial oder Luxus. Über die Größen-Chips wählst du zum Beispiel 4:5 oder 9:16.</li>
<li>Tippe auf ein Design, um es im Editor zu öffnen, und ersetze Platzhalter über „Ersetzen“ durch deine Fotos.</li>
<li>Passe den Titel an. Kurze Schlagzeilen mit zwei bis vier Wörtern wirken am stärksten.</li>
<li>Gleiche die Fotos mit „Filter“ an und regle die Wirkung über den Regler „Intensität“, bis die Seite einheitlich aussieht.</li>
<li>Tippe auf „Exportieren“ und wähle die gewünschte Größe.</li>
</ol>
<h2>Typografie-Tipps</h2>
<p>Die Schrift macht den Magazin-Look. Eine große, elegante Überschrift und eine kleine, schlichte Schrift für Nebenzeilen reichen völlig. Setze den Titel so, dass er das Gesicht nicht verdeckt; Zeitschriften lassen Köpfe gern ein wenig über den Schriftzug ragen, das wirkt professionell. Kleine Zeilen wie „Ausgabe Sommer“ oder ein Datum am Rand verstärken den Effekt, ohne aufdringlich zu sein. Wenn du die Collage verschenken willst, ist eine witzige Titelzeile mit dem Namen der Person oft das Highlight.</p>
<h2>Export</h2>
<p>Für eine Story wählst du 9:16, für den Feed 4:5. Wenn du dein Titelblatt ausdrucken und rahmen möchtest, exportiere in hoher Auflösung als PDF oder PNG, damit feine Schrift gestochen scharf bleibt. Für A4 bei 300 DPI sind etwa 2480×3508 Pixel nötig. Größen über 2160 px sind Teil von Pro, ebenso alle Vorlagen und Premium-Schriften.</p>""",
     faq=[("Wie bekomme ich den Zeitschriften-Look?", "Ein großes Hauptbild, eine kurze Überschrift in eleganter Schrift, viel Weißraum und eine einheitliche Farbwelt. In Collage Builder helfen die Stile Magazin, Editorial, Mode und Luxus."),
          ("Welche Fotos eignen sich als Titelbild?", "Scharfe Hochformat-Porträts mit ruhigem Hintergrund und etwas Platz für den Titel oberhalb oder neben dem Kopf."),
          ("Kann ich ein Magazin-Cover als Geschenk drucken?", "Ja. Exportiere in hoher Auflösung als PDF oder PNG. Für A4 bei 300 DPI brauchst du etwa 2480×3508 Pixel.")],
     related=["smart-collage", "birthday-collage", "collage-design-tips"]),

dict(key="year-in-review", kind="k1", lang="de", path="/de/collagen/jahresrueckblick-collage/",
     title="Jahresrückblick-Collage: Dein Jahr in neun Fotos gestalten",
     desc="Jahresrückblick als Fotocollage: Dein Jahr in neun Bildern, Monat für Monat oder als Geburtstags-Rückblick. So wählst du Fotos aus und gestaltest die Collage.",
     h1="Jahresrückblick-Collage: das Jahr auf einen Blick",
     intro="Am Jahresende zurückzuschauen gehört für viele dazu. Eine Rückblick-Collage verdichtet zwölf Monate auf eine Seite und macht sichtbar, wie viel in einem Jahr passiert.",
     img="still-trio",
     body="""<h2>Formen des Jahresrückblicks</h2>
<p>Es gibt nicht den einen Jahresrückblick. Manche wollen die neun schönsten Momente zeigen, andere jeden Monat dokumentieren, wieder andere das Lebensjahr eines Kindes von Geburtstag zu Geburtstag. Collage Builder bietet dafür im Blatt „Erstellen“ einen eigenen Bereich „Jahresrückblick“ mit den Kacheln „Mein Jahr in Neun“, „Monat für Monat“ und „Geburtstagsrückblick“.</p>
<div class="table-scroll"><table>
<tr><th>Format</th><th>Anzahl Fotos</th><th>Ideal für</th></tr>
<tr><td>Mein Jahr in Neun</td><td>9</td><td>Highlights des Jahres als 3×3-Raster, perfekt für den Feed</td></tr>
<tr><td>Monat für Monat</td><td>12</td><td>Lückenlose Chronik, auch für Babys, Gärten oder Projekte</td></tr>
<tr><td>Geburtstagsrückblick</td><td>frei</td><td>Geburtstage im Lauf der Jahre</td></tr>
</table></div>
<h2>Fotos auswählen: so geht es leichter</h2>
<p>Die größte Hürde ist nicht das Layout, sondern die Auswahl aus Hunderten oder Tausenden Fotos. Ein bewährter Weg: Geh die Galerie Monat für Monat durch und markiere pro Monat ein bis drei Favoriten. Erst danach entscheidest du, welche es in die Collage schaffen. So ist das Jahr ausgewogen vertreten und nicht nur der Urlaub im August.</p>
<ol class="checks">
<li><b>Vielfalt</b> Mische Menschen, Orte, Essen, Natur und kleine Alltagsmomente.</li>
<li><b>Jahreszeiten</b> Schnee, Frühlingsblüten, Sommer am See, Herbstlaub: Jahreszeiten machen die Zeit sichtbar.</li>
<li><b>Gesichter</b> Mindestens ein paar Fotos mit Menschen, die dir wichtig sind, machen den Rückblick persönlich.</li>
<li><b>Qualität</b> Scharfe, gut belichtete Fotos haben Vorrang. Ein unscharfes Bild nur dann, wenn der Moment unersetzlich ist.</li>
<li><b>Ein Abschlussbild</b> Silvester, ein Sonnenuntergang oder ein ruhiges Porträt rundet die Collage ab.</li>
</ol>
<h2>So erstellst du den Rückblick in der App</h2>
<ol>
<li>Tippe in Collage Builder unten auf den orangen Plus-Button. Im Blatt „Erstellen“ findest du den Bereich „Jahresrückblick“ mit „Mein Jahr in Neun“, „Monat für Monat“ und „Geburtstagsrückblick“.</li>
<li>Wähle Fotos aus dem Jahr; das beste Foto jedes Monats wird direkt auf deinem Gerät ausgewählt. Beim Raster liest das Auge von links oben nach rechts unten, also beginnt der Januar oben links.</li>
<li>Tausche Fotos mit langem Tippen, wenn zwei Bilder nebeneinander zu ähnlich wirken.</li>
<li>Verschiebe und zoome in den Zellen, damit Gesichter nicht angeschnitten werden.</li>
<li>Ergänze bei Bedarf die Jahreszahl oder kurze Monatsnamen als Text. Die Beschriftungen lassen sich im Editor bearbeiten.</li>
<li>Gleiche die Fotos mit einem gemeinsamen Filter in niedriger Intensität an und exportiere.</li>
</ol>
<h2>Als Karussell erzählen</h2>
<p>Neun Fotos auf einer Seite sind ein schneller Überblick. Wer mehr erzählen will, nutzt die Kachel Karussell und verteilt das Jahr über mehrere Slides, zum Beispiel ein Quartal pro Slide. Die Slides schließen beim Wischen nahtlos aneinander an, und jede Slide bekommt Raum für drei Monate mit Text.</p>
<h2>Teilen und drucken</h2>
<p>Für den Feed eignet sich das Hochformat 4:5 mit 1080×1350 Pixeln oder das Quadrat mit 1080×1080. Diese Empfehlungen können sich ändern, prüfe sie also kurz. Ein ausgedruckter Jahresrückblick ist eine schöne Tradition: Jedes Jahr ein Poster, und nach ein paar Jahren hast du eine Galerie deines Lebens an der Wand. Für ein Poster im Format A3 brauchst du bei 300 DPI etwa 3508×4961 Pixel; Exporte über 2160 px sind Teil von Pro.</p>
<p>Fotos von Freunden oder Familie solltest du vor dem öffentlichen Teilen kurz absprechen, besonders bei Kindern. Für den privaten Familienchat genügt meist die Standardgröße, so bleibt die Datei klein und lädt auch unterwegs schnell.</p>""",
     faq=[("Was ist „Mein Jahr in Neun“?", "Eine Kachel im Bereich „Jahresrückblick“ des Blatts „Erstellen“ in Collage Builder. Sie zeigt die neun schönsten Momente deines Jahres. Es passt gut in den Feed und zwingt zu einer klaren Auswahl."),
          ("Wie wähle ich Fotos für den Jahresrückblick aus?", "Geh die Galerie Monat für Monat durch, markiere pro Monat ein bis drei Favoriten und wähle daraus die Fotos aus, die das Jahr am vielfältigsten zeigen."),
          ("Kann ich den Rückblick als Poster drucken?", "Ja. Exportiere in hoher Auflösung, für A3 bei 300 DPI sind etwa 3508×4961 Pixel nötig. Größen über 2160 px erfordern Pro.")],
     related=["instagram-carousel", "choosing-photos-for-a-collage", "family-collage"]),

dict(key="birthday-collage", kind="k2", lang="de", path="/de/ideen/geburtstagscollage/",
     title="Geburtstagscollage: Ideen für Fotocollagen zum Geburtstag",
     desc="Ideen für eine Geburtstagscollage: Fotos aus allen Lebensjahren, Rückblick aufs Jahr oder lustiges Titelblatt. Mit Tipps zu Fotoauswahl, Text, Layout und Druck.",
     h1="Geburtstagscollage: Ideen, die wirklich ankommen",
     intro="Eine Fotocollage zum Geburtstag ist persönlich, schnell gemacht und kommt fast immer gut an. Ob als Post, als Ausdruck oder als Teil der Deko: Entscheidend ist die richtige Idee.",
     img="luxury",
     body="""<h2>Fünf Ideen für die Geburtstagscollage</h2>
<h3>1. Damals und heute</h3>
<p>Ein Kinderfoto neben einem aktuellen Foto in ähnlicher Pose. Das funktioniert besonders gut zu runden Geburtstagen und lässt sich mit „Vorher & Nachher“ in Szene setzen: „Nebeneinander“ für Hochformate, „Gestapelt“ für Querformate.</p>
<h3>2. Ein Foto pro Lebensjahr</h3>
<p>Zum 18., 30. oder 50. Geburtstag eine Collage mit einem Foto aus jedem Jahr. Das klassische Raster nimmt bis zu 100 Fotos auf, auch ein 80. Geburtstag passt also auf eine Seite. Als Poster gedruckt, wird daraus ein Hingucker auf der Feier. Alternativ findest du im Blatt „Erstellen“ unter „Jahresrückblick“ die Kachel „Geburtstagsrückblick“ für Geburtstage im Lauf der Jahre.</p>
<h3>3. Das letzte Lebensjahr</h3>
<p>Ein Rückblick vom letzten Geburtstag bis heute, etwa als Raster oder als Karussell. Ideal für Kinder, deren Entwicklung man so schön sieht, aber auch für Partner oder Freunde.</p>
<h3>4. Das Titelblatt</h3>
<p>Das Geburtstagskind als Star auf einem Magazin-Cover, mit Schlagzeile wie „30 und kein bisschen leise“. Die Stile Magazin oder Mode liefern den Rahmen.</p>
<h3>5. Grüße von allen</h3>
<p>Freunde und Familie schicken je ein Foto mit einem Schild oder einer Geste. Zusammen ergibt das eine Gruß-Collage, die man nicht so schnell vergisst.</p>
<h2>Fotos sammeln</h2>
<p>Für Ideen wie „ein Foto pro Jahr“ brauchst du Zeit. Frag früh bei Eltern, Geschwistern und alten Freunden nach, ob sie Fotos haben. Alte Papierabzüge kannst du mit dem Handy abfotografieren: am besten bei Tageslicht am Fenster, gerade von oben und ohne Blitz, damit nichts spiegelt. Später schneidest du sie mit dem Werkzeug „Zuschneiden“ zu und frischst sie mit „Anpassen“ auf.</p>
<h2>So erstellst du die Collage in der App</h2>
<ol>
<li>Tippe auf den orangen Plus-Button und wähle im Blatt „Erstellen“ je nach Idee einen Start: Raster für viele Fotos, Freistil für eine individuelle Grußseite, Smart Collage für schnelle, fertige Designs.</li>
<li>Füge die Fotos hinzu. Bei Lebensjahr-Collagen in chronologischer Reihenfolge, von oben links nach unten rechts.</li>
<li>Setze den Namen und das Alter groß in Szene, zum Beispiel als Überschrift oder in der Mitte des Rasters.</li>
<li>Ergänze ein paar Sticker oder Formen, aber sparsam, damit die Fotos die Hauptrolle behalten.</li>
<li>Exportiere für das Handy oder in hoher Auflösung für den Druck.</li>
</ol>
<h2>Gestaltungstipps</h2>
<ol class="checks">
<li><b>Farben passend zur Feier</b> Greif die Deko-Farben auf, etwa Gold für einen runden Geburtstag oder Pastelltöne für den Kindergeburtstag.</li>
<li><b>Schwarz-Weiß für alte Fotos</b> Wenn alte und neue Fotos farblich nicht zusammenpassen, gleicht der Filter Mono alles an.</li>
<li><b>Lustige Fotos mit Maß</b> Ein, zwei peinliche Kinderfotos sind herrlich, eine ganze Collage davon eher nicht.</li>
<li><b>Ein Platz für Text</b> Eine kurze Botschaft oder ein Datum macht die Collage zum Erinnerungsstück.</li>
</ol>
<h2>Teilen, drucken, verschenken</h2>
<p>Für eine Story passt das Format 9:16, für den Feed 4:5. Wenn du die Collage drucken lässt, rechne mit 300 DPI: Ein Abzug in 20×25 cm, also etwa 8×10 Zoll, braucht rund 2400×3000 Pixel. Als PDF exportiert, lässt sie sich auch in einer Druckerei problemlos verarbeiten. Und denk daran, Fotos mit anderen Personen vor dem öffentlichen Teilen kurz abzusprechen.</p>
<p>Übrigens muss eine Geburtstagscollage nicht perfekt sein. Ein schiefer Schnappschuss mit echtem Lachen berührt oft mehr als ein makelloses Studiofoto.</p>""",
     faq=[("Wie viele Fotos passen in eine Geburtstagscollage?", "Im Raster von Collage Builder bis zu 100 Fotos. Für eine Lebensjahr-Collage zum 50. passen also alle Jahre auf eine Seite."),
          ("Wie digitalisiere ich alte Kinderfotos?", "Fotografiere die Abzüge bei Tageslicht gerade von oben und ohne Blitz ab. Danach schneidest du sie zu und gleichst Helligkeit und Farbe an."),
          ("Welche Größe brauche ich für einen Ausdruck?", "Bei 300 DPI braucht ein Abzug in 8×10 Zoll etwa 2400×3000 Pixel, A4 etwa 2480×3508 Pixel.")],
     related=["year-in-review", "magazine-collage", "family-collage"]),

dict(key="travel-collage", kind="k2", lang="de", path="/de/ideen/urlaubscollage/",
     title="Urlaubscollage gestalten: Ideen für deine Reisefotos",
     desc="Urlaubscollage gestalten: Reisefotos als Raster, Panorama-Karussell oder Scrapbook-Seite zusammenstellen. Mit Ideen, Fotoauswahl, Layouts und Export-Tipps.",
     h1="Urlaubscollage: Reisefotos, die eine Geschichte erzählen",
     intro="Nach jedem Urlaub sind hunderte Fotos auf dem Handy, und meist bleiben sie dort. Eine Urlaubscollage holt die schönsten heraus und erzählt die Reise auf einer Seite.",
     img="cinematic",
     body="""<h2>Ideen für die Urlaubscollage</h2>
<h3>Die Reise in neun Bildern</h3>
<p>Ein 3×3-Raster mit den Highlights: Anreise, Unterkunft, Essen, Landschaft, Menschen, ein Detail, ein Sonnenuntergang. Neun Bilder zwingen zur Auswahl, und genau das macht die Collage stark.</p>
<h3>Das Panorama-Karussell</h3>
<p>Ein breites Landschaftsfoto läuft über mehrere Slides, danach folgen Eindrücke vom Weg. Beim Wischen wird der Beitrag zur kleinen Reisereportage.</p>
<h3>Eine Seite pro Tag</h3>
<p>Für Rundreisen oder längere Urlaube: jeden Tag eine Scrapbook-Seite mit drei, vier Fotos, Ort und Datum. Am Ende ergibt das ein digitales Reisetagebuch, das sich auch drucken lässt.</p>
<h3>Farbcollage</h3>
<p>Fotos nach Farben sortiert: das Blau von Meer und Fensterläden, das Gelb von Zitronen und Sand. Eine Farbcollage wirkt besonders ästhetisch und eignet sich gut als Poster.</p>
<h2>Die richtige Fotomischung</h2>
<ol class="checks">
<li><b>Weite und Nähe</b> Kombiniere Landschaften mit Details wie einem Kaffee auf dem Tisch, einem Straßenschild oder Muscheln in der Hand.</li>
<li><b>Menschen</b> Ein paar Fotos von euch machen aus der Reiseseite eine Erinnerung statt eines Prospekts.</li>
<li><b>Hoch- und Querformat</b> Unterschiedliche Formate machen das Layout spannender; Hochformate passen in schmale Zellen, Panoramen in breite.</li>
<li><b>Eine Lichtstimmung</b> Fotos aus der goldenen Stunde am Abend harmonieren besonders gut miteinander.</li>
</ol>
<h2>So erstellst du die Urlaubscollage in der App</h2>
<ol>
<li>Sortiere in deiner Galerie vorab zwanzig bis dreißig Favoriten aus.</li>
<li>Öffne Collage Builder und probiere Smart Collage: Die App analysiert Ausrichtung, Motive und Farben auf deinem Gerät und schlägt passende Designs vor, etwa im Stil Filmisch oder Editorial.</li>
<li>Für ein klassisches Raster wählst du im Blatt „Erstellen“ (orangener Plus-Button) stattdessen Raster, für ein Panorama über mehrere Slides Karussell.</li>
<li>Gleiche die Farben an. Der Filter Golden unterstreicht warme Sommerstimmung, Nordic passt zu kühlen Landschaften im Norden. Mit dem Regler „Intensität“ hältst du den Effekt dezent.</li>
<li>Ergänze den Namen des Ortes und das Jahr als kleinen Schriftzug.</li>
<li>Exportiere und speichere das Projekt, falls du später weitere Seiten im gleichen Stil gestalten möchtest.</li>
</ol>
<h2>Formate für Social Media und Druck</h2>
<div class="table-scroll"><table>
<tr><th>Verwendung</th><th>Format</th><th>Pixel</th></tr>
<tr><td>Feed-Beitrag</td><td>4:5</td><td>1080×1350</td></tr>
<tr><td>Story</td><td>9:16</td><td>1080×1920</td></tr>
<tr><td>Pin</td><td>2:3</td><td>1000×1500</td></tr>
<tr><td>Fotoabzug 10×15 cm (4×6 Zoll)</td><td>2:3</td><td>1200×1800</td></tr>
<tr><td>Poster A3</td><td>ca. 1:1,41</td><td>3508×4961</td></tr>
</table></div>
<p>Die Werte für Plattformen sind gängige Empfehlungen und können sich ändern; prüfe sie vor dem Posten. Für Druckgrößen gilt die Faustregel von 300 DPI. Exporte über 2160 px sind Teil von Pro.</p>
<h2>Kleiner Tipp für unterwegs</h2>
<p>Du musst nicht bis nach dem Urlaub warten. Abends im Hotel eine schnelle Collage vom Tag zu machen, hilft beim Aussortieren, und am Ende der Reise hast du schon die halbe Arbeit erledigt. Da die App ohne Konto auskommt und deine Fotos auf dem Gerät verarbeitet, brauchst du dafür auch kein schnelles WLAN.</p>
<h2>Fehler, die Urlaubscollagen langweilig machen</h2>
<p>Zehn fast gleiche Strandfotos nebeneinander erzählen nichts, auch wenn jedes für sich schön ist. Wähle aus einer Serie immer nur das stärkste Bild. Ebenso ermüdend sind Collagen, in denen alle Fotos aus derselben Entfernung aufgenommen wurden. Wechsle bewusst zwischen Übersicht, mittlerer Distanz und Detail. Und schließlich: Schiefe Horizonte fallen in einem Raster sofort auf, weil die Zellränder gerade sind. Richte sie vorher mit dem Werkzeug „Zuschneiden“ aus.</p>""",
     faq=[("Wie viele Fotos sollte eine Urlaubscollage haben?", "Für den Feed sind sechs bis neun Fotos ideal. Für ein Poster oder ein Reisetagebuch dürfen es deutlich mehr sein, das Raster nimmt bis zu 100 Fotos auf."),
          ("Welcher Filter passt zu Urlaubsfotos?", "Golden unterstreicht warmes Sommerlicht, Nordic passt zu kühlen Landschaften. Halte die Intensität niedrig, damit die Fotos natürlich bleiben."),
          ("Kann ich ein Panorama auf mehrere Slides verteilen?", "Ja, mit Karussell in der App oder mit dem kostenlosen Karussell-Teiler auf dieser Website. Die Slides schließen beim Wischen nahtlos an.")],
     related=["instagram-carousel", "scrapbook-collage", "collage-sizes-for-social-media"]),

dict(key="wedding-collage", kind="k2", lang="de", path="/de/ideen/hochzeitscollage/",
     title="Hochzeitscollage: Ideen für Fotos von der Hochzeit",
     desc="Hochzeitscollage gestalten: Ideen für Dankeskarten, Gästebuch, Wandbild und Jahrestag. Mit Tipps zur Fotoauswahl, eleganten Layouts, Schrift und zum Drucken.",
     h1="Hochzeitscollage: Ideen für den schönsten Tag",
     intro="Nach der Hochzeit warten oft hunderte Fotos von Fotograf und Gästen. Eine Collage bündelt die schönsten Momente, ob für Dankeskarten, als Wandbild oder als Geschenk zum ersten Jahrestag.",
     img="white-room",
     body="""<h2>Ideen für die Hochzeitscollage</h2>
<h3>Die Dankeskarte</h3>
<p>Ein großes Paarfoto und zwei, drei kleinere Momente, dazu ein kurzer Dank und das Datum. Die Karte kannst du digital verschicken oder drucken lassen. Elegante Layouts im Stil Minimal oder Luxus passen hier besonders gut.</p>
<h3>Der Tag in Kapiteln</h3>
<p>Getting Ready, Trauung, Sektempfang, Feier, letzter Tanz: Eine Collage, die den Ablauf des Tages nachzeichnet, erzählt die Hochzeit von morgens bis nachts. Als Raster mit sechs bis neun Fotos oder als Karussell mit einem Kapitel pro Slide.</p>
<h3>Die Gäste-Collage</h3>
<p>Viele Gäste fotografieren selbst. Sammle ihre Schnappschüsse und gestalte daraus eine fröhliche Seite mit lachenden Gesichtern, tanzenden Tanten und Kindern unterm Tisch. Ein schöner Gegenpol zu den perfekten Profifotos.</p>
<h3>Das Wandbild</h3>
<p>Eine große, ruhige Collage mit wenigen Bildern und viel Weißraum, gedruckt und gerahmt für Flur oder Wohnzimmer.</p>
<h3>Der erste Jahrestag</h3>
<p>Ein Foto vom Hochzeitstag neben einem Foto ein Jahr später, an einem ähnlichen Ort oder in ähnlicher Pose. Mit „Vorher & Nachher“ wird daraus eine liebevolle Erinnerung.</p>
<h2>Vorbereitung und Moodboard</h2>
<p>Schon vor der Hochzeit hilft eine Collage: Ein Moodboard mit Farbpalette, Blumen, Deko und Kleidung macht es leichter, Ideen mit Partner, Familie oder Dienstleistern abzustimmen. Später greifst du dieselben Farben in der Hochzeitscollage wieder auf, und alles wirkt wie aus einem Guss.</p>
<h2>Die Fotoauswahl</h2>
<ol class="checks">
<li><b>Ein Hauptbild</b> Das Paarfoto, das ihr beide am liebsten mögt, bekommt die größte Fläche.</li>
<li><b>Details</b> Ringe, Brautstrauß, Tischdeko, Schuhe: Detailfotos geben der Collage Tiefe.</li>
<li><b>Emotionen</b> Tränen bei der Trauung, das Lachen beim Anstoßen. Diese Momente erzählen mehr als gestellte Gruppenfotos.</li>
<li><b>Einheitliche Bearbeitung</b> Profi- und Gästefotos sehen oft unterschiedlich aus. Ein gemeinsamer Filter, etwa Mono oder ein dezenter warmer Look, gleicht sie an.</li>
</ol>
<h2>So erstellst du die Collage in der App</h2>
<ol>
<li>Öffne Collage Builder und schau unter „Vorlagen“ mit den Stil-Chips nach Minimal oder Luxus. Vorlagen wie Quiet Pair mit zwei Fotos eignen sich wunderbar für ein Paar.</li>
<li>Oder lass Smart Collage arbeiten: Wähle deine Favoriten und prüfe die vorgeschlagenen Designs, zum Beispiel Luxus oder Editorial.</li>
<li>Ersetze Platzhalter über „Ersetzen“ durch deine Fotos und passe die Ausschnitte an.</li>
<li>Füge eure Namen und das Datum in einer eleganten Schrift hinzu.</li>
<li>Gleiche die Fotos über „Filter“ an und regle die Intensität, bis alle Bilder harmonieren.</li>
<li>Exportiere als PDF für die Druckerei oder als JPEG zum Versenden.</li>
</ol>
<h2>Drucken in guter Qualität</h2>
<p>Hochzeitscollagen werden häufig gedruckt, deshalb lohnt sich ein hoher Export. Die Faustregel lautet 300 DPI: Eine Karte in 10×15 cm braucht etwa 1200×1800 Pixel, ein Wandbild in A3 etwa 3508×4961 Pixel. Größen über 2160 px sind in der App Teil von Pro. Für Karten mit viel Text ist PDF die sauberste Wahl, weil Schrift scharf bleibt.</p>
<h2>Rechte und Absprachen</h2>
<p>Profifotos sind meist für die private Nutzung freigegeben. Wenn du sie öffentlich teilen willst, klär das kurz mit deinem Fotografen. Bei Gästefotos gilt: Wer auf dem Bild gut erkennbar ist, sollte vor einem öffentlichen Post gefragt werden. Für Dankeskarten an die Gäste selbst ist das in der Regel kein Thema, trotzdem freut sich jeder, wenn er vorher Bescheid weiß.</p>""",
     faq=[("Welches Layout passt zu einer Hochzeitscollage?", "Ruhige Layouts mit viel Weißraum, etwa im Stil Minimal oder Luxus. Für Dankeskarten genügen ein großes Paarfoto und zwei bis drei kleinere Bilder."),
          ("Wie bekomme ich Profi- und Gästefotos einheitlich?", "Mit einem gemeinsamen Filter in niedriger Intensität, zum Beispiel Mono für Schwarz-Weiß oder einem dezent warmen Look."),
          ("Welche Auflösung brauche ich für ein Wandbild?", "Bei 300 DPI braucht ein A3-Druck etwa 3508×4961 Pixel. Exporte über 2160 px erfordern Pro.")],
     related=["moodboard", "print-a-photo-collage", "magazine-collage"]),

dict(key="baby-month-by-month", kind="k2", lang="de", path="/de/ideen/baby-collage-monate/",
     title="Baby-Collage Monat für Monat: Das erste Jahr in Fotos",
     desc="Baby-Collage Monat für Monat: So fotografierst du die Monatsbilder, wählst ein Layout für zwölf Fotos und gestaltest eine Erinnerung an das erste Babyjahr.",
     h1="Baby-Collage: das erste Jahr Monat für Monat",
     intro="Im ersten Jahr verändert sich ein Baby so schnell wie nie wieder. Eine Monatscollage mit zwölf Fotos macht diese Entwicklung sichtbar und ist eine Erinnerung, die man noch Jahrzehnte später gern anschaut.",
     img="single-frame",
     body="""<h2>Die Idee</h2>
<p>Jeden Monat, etwa am Tag der Geburt, entsteht ein Foto, immer am gleichen Ort und in ähnlicher Haltung. Nach einem Jahr hast du zwölf Bilder, die nebeneinander zeigen, wie aus dem Neugeborenen ein Kleinkind wird. Die Collage dazu ist schnell gemacht. Die eigentliche Arbeit steckt in den Monatsfotos, und die gelingen mit ein bisschen Planung viel leichter.</p>
<h2>Monatsfotos, die zusammenpassen</h2>
<ol class="checks">
<li><b>Gleicher Ort</b> Dieselbe Decke, derselbe Sessel oder dasselbe Bett. So sieht man nur die Veränderung des Babys.</li>
<li><b>Gleiches Licht</b> Tageslicht vom Fenster, möglichst zur gleichen Tageszeit. Kein Blitz, das ist angenehmer fürs Baby und sieht natürlicher aus.</li>
<li><b>Eine Größenreferenz</b> Ein Kuscheltier, das jeden Monat mit aufs Bild kommt, zeigt eindrucksvoll, wie das Kind wächst.</li>
<li><b>Gleiche Perspektive</b> Bei liegenden Babys gerade von oben fotografieren, später auf Augenhöhe.</li>
<li><b>Mehrere Versuche</b> Babys halten selten still. Mach eine kurze Serie und wähle später das beste Bild.</li>
</ol>
<h2>Layouts für zwölf Fotos</h2>
<div class="table-scroll"><table>
<tr><th>Layout</th><th>Format</th><th>Passt für</th></tr>
<tr><td>3×4-Raster</td><td>Hochformat</td><td>Druck als Poster oder fürs Fotoalbum</td></tr>
<tr><td>4×3-Raster</td><td>Querformat</td><td>Bildschirm, Fotobuch-Doppelseite</td></tr>
<tr><td>Großes Foto plus zwölf kleine</td><td>Hochformat</td><td>Aktuelles Foto zum ersten Geburtstag in der Mitte</td></tr>
<tr><td>Karussell</td><td>4:5 pro Slide</td><td>Ein Quartal pro Slide, zum Teilen mit der Familie</td></tr>
</table></div>
<h2>So erstellst du die Collage in der App</h2>
<ol>
<li>Tippe in Collage Builder unten auf den orangen Plus-Button. Im Blatt „Erstellen“ findest du im Bereich „Jahresrückblick“ die Kachel „Monat für Monat“ (ein Foto für jeden Monat); alternativ wählst du Raster und zwölf Fotos.</li>
<li>Füge die Fotos in der richtigen Reihenfolge ein, Monat 1 oben links.</li>
<li>Verschiebe und zoome in jeder Zelle, bis das Baby in allen Bildern ungefähr gleich groß und mittig sitzt. Das macht den Unterschied zwischen einer ordentlichen und einer wirklich schönen Collage.</li>
<li>Beschrifte die Monate mit kleinen Zahlen oder Wörtern, und setze den Namen sowie das Geburtsjahr als Überschrift.</li>
<li>Gleiche Farben an: Ein sanfter Filter mit niedriger Intensität sorgt dafür, dass Winter- und Sommerfotos zusammenpassen.</li>
<li>Exportiere für die Familie per Messenger oder in hoher Auflösung zum Drucken.</li>
</ol>
<h2>Gestaltungsideen</h2>
<p>Zarte Pastelltöne und abgerundete Ecken wirken weich und passen zum Thema. Ein schmaler weißer Abstand zwischen den Fotos hält die zwölf Bilder ruhig. Wer es moderner mag, setzt alles in Schwarz-Weiß mit dem Filter Mono und lässt nur den Namen farbig. Sticker wie Sterne oder kleine Formen sind schön, solange sie nicht vom Baby ablenken.</p>
<h2>Weitermachen nach dem ersten Jahr</h2>
<p>Viele Eltern führen die Idee weiter: ein Foto pro Jahr am Geburtstag, immer am selben Ort. Nach ein paar Jahren entsteht daraus eine besondere Geburtstagscollage. Speichere dein Projekt unter „Projekte“, dann kannst du die Gestaltung später wiederverwenden.</p>
<h2>Privatsphäre</h2>
<p>Babyfotos sind besonders persönlich. Collage Builder kommt ohne Konto aus und verarbeitet deine Fotos auf dem Gerät, sie werden nicht hochgeladen. Überleg dir trotzdem gut, wo du die fertige Collage teilst. Für viele Familien ist der private Familienchat der richtige Ort, und ein gedrucktes Poster im Kinderzimmer ist ohnehin schöner als jeder Post. Für ein Poster in A3 brauchst du bei 300 DPI etwa 3508×4961 Pixel.</p>""",
     faq=[("Wann mache ich das Monatsfoto am besten?", "Am einfachsten am gleichen Tag jedes Monats, zum Beispiel am Geburtstag, und zur gleichen Tageszeit bei Tageslicht."),
          ("Wie bekomme ich das Baby überall gleich groß?", "Verschiebe und zoome in jeder Zelle der Collage, bis das Baby ungefähr gleich groß und mittig sitzt. Ein mitfotografiertes Kuscheltier hilft beim Abgleichen."),
          ("Werden die Babyfotos hochgeladen?", "Nein. Collage Builder verarbeitet Fotos auf deinem Gerät und braucht kein Konto. Die Fotos verlassen dein Handy nur, wenn du sie teilst oder exportierst.")],
     related=["year-in-review", "family-collage", "before-and-after"]),

dict(key="family-collage", kind="k2", lang="de", path="/de/ideen/familiencollage/",
     title="Familiencollage: Ideen für Fotos mit der ganzen Familie",
     desc="Familiencollage gestalten: Ideen für Generationenbilder, Familienstammbaum, Weihnachtsgrüße und Wandbilder. Mit Tipps zur Fotoauswahl, zu Layouts und zum Druck.",
     h1="Familiencollage: Ideen für Erinnerungen, die verbinden",
     intro="Familienfotos verteilen sich über Handys, Schuhkartons und Alben. Eine Familiencollage bringt sie zusammen und wird oft zum Lieblingsbild an der Wand oder zum schönsten Geschenk für Großeltern.",
     img="still-trio",
     body="""<h2>Ideen für die Familiencollage</h2>
<h3>Generationen</h3>
<p>Großeltern, Eltern und Kinder im gleichen Alter, nebeneinander gestellt. Drei Fotos von Fünfjährigen aus drei Jahrzehnten zeigen Ähnlichkeiten, die sonst niemandem auffallen würden. Ein Layout mit drei Zellen, etwa die Vorlage Still Trio, passt dafür perfekt.</p>
<h3>Das Familienjahr</h3>
<p>Ostern, Sommerurlaub, Einschulung, Weihnachten: Ein Jahr im Leben der Familie als Raster, ideal als Weihnachtsgruß an Verwandte, die nicht alles mitbekommen.</p>
<h3>Jedes Familienmitglied</h3>
<p>Ein Porträt von jedem, inklusive Haustier, in gleich großen Zellen. Einfach, ehrlich und ein schönes Bild für den Flur.</p>
<h3>Die Familienfeier</h3>
<p>Nach einem großen Fest, etwa einer goldenen Hochzeit oder einem runden Geburtstag, sammelst du die Fotos aller Gäste und gestaltest daraus eine Erinnerungsseite für jeden.</p>
<h3>Alte Fotos neu entdeckt</h3>
<p>Abfotografierte Abzüge aus alten Alben, zusammengestellt zu einer Collage über die Familiengeschichte. Ein wunderbares Projekt mit den Großeltern, bei dem nebenbei viele Geschichten erzählt werden.</p>
<h2>Fotos sammeln und vorbereiten</h2>
<p>Bitte Verwandte, dir ihre Lieblingsfotos zu schicken, und gib eine Frist vor, sonst wartest du ewig. Alte Papierfotos fotografierst du bei Tageslicht gerade von oben und ohne Blitz ab. Im Editor schneidest du sie mit dem Werkzeug „Zuschneiden“ zu und verbesserst sie mit „Anpassen“: Belichtung, Kontrast und Wärme helfen bei verblassten Farben.</p>
<ol class="checks">
<li><b>Gesichter gut sichtbar</b> Familiencollagen leben von Gesichtern. Achte darauf, dass niemand angeschnitten oder verdeckt ist.</li>
<li><b>Alle dabei</b> Nichts kränkt mehr als die eine Tante, die auf keinem Foto ist. Prüfe die Auswahl einmal bewusst darauf.</li>
<li><b>Mischung aus gestellt und spontan</b> Ein Gruppenfoto gibt Ordnung, spontane Momente geben Wärme.</li>
<li><b>Einheitlicher Look</b> Bei alten und neuen Fotos gleicht Schwarz-Weiß mit dem Filter Mono die Unterschiede elegant aus.</li>
</ol>
<h2>So erstellst du die Collage in der App</h2>
<ol>
<li>Tippe in Collage Builder unten auf den orangen Plus-Button und wähle im Blatt „Erstellen“ Raster für ein klassisches Gitter, Erinnerungen für Familien-Layouts oder Freistil für eine freie Familienseite mit Text.</li>
<li>Füge die Fotos hinzu, bei Raster sind bis zu 100 möglich, genug auch für eine Großfamilie.</li>
<li>Tausche Fotos mit langem Tippen, damit ähnliche Bilder nicht nebeneinanderstehen.</li>
<li>Verschiebe und zoome in jeder Zelle, bis alle Gesichter gut sitzen.</li>
<li>Setze einen Familiennamen, ein Jahr oder einen kurzen Spruch als Überschrift.</li>
<li>Exportiere als PDF oder hochauflösendes Bild zum Drucken, oder in Standardgröße zum Verschicken.</li>
</ol>
<h2>Als Geschenk drucken</h2>
<p>Großeltern freuen sich meist mehr über einen Ausdruck als über ein Bild auf dem Handy. Für 20×25 cm, also etwa 8×10 Zoll, brauchst du bei 300 DPI rund 2400×3000 Pixel, für A4 etwa 2480×3508 Pixel. Größere Exporte über 2160 px sind Teil von Pro. Lass ausreichend Rand, damit beim Rahmen nichts verschwindet.</p>
<h2>Fragen, bevor man teilt</h2>
<p>Nicht jeder möchte öffentlich im Netz auftauchen. Frag erwachsene Familienmitglieder, bevor du eine Collage öffentlich postest, und sei bei Kinderfotos zurückhaltend. Im privaten Familienchat oder als gedrucktes Geschenk kommt die Collage ohnehin am besten an.</p>
<h2>Eine Tradition daraus machen</h2>
<p>Besonders schön wird es, wenn die Familiencollage jedes Jahr wiederkehrt: gleiches Layout, gleicher Ort für das Gruppenfoto, neue Bilder. Speichere dein Design unter „Projekte“ und nutze es im nächsten Jahr als Ausgangspunkt. Nach einigen Jahren hängt im Flur eine Reihe von Bildern, die zeigt, wie die Familie wächst, sich verändert und doch zusammenbleibt.</p>""",
     faq=[("Wie viele Fotos passen in eine Familiencollage?", "Im Raster von Collage Builder bis zu 100. Für ein Wandbild wirken zwölf bis zwanzig Fotos meist ausgewogener."),
          ("Wie verbessere ich alte, verblasste Fotos?", "Fotografiere sie bei Tageslicht ab und passe im Editor über „Anpassen“ Belichtung, Kontrast und Wärme an. Schwarz-Weiß mit dem Filter Mono gleicht alte und neue Fotos an."),
          ("Welche Größe brauche ich für einen Ausdruck?", "Bei 300 DPI braucht ein Abzug in 8×10 Zoll etwa 2400×3000 Pixel, A4 etwa 2480×3508 Pixel.")],
     related=["birthday-collage", "print-a-photo-collage", "photo-grid"]),

dict(key="pet-collage", kind="k2", lang="de", path="/de/ideen/haustier-collage/",
     title="Haustier-Collage: Ideen für Fotos von Hund und Katze",
     desc="Haustier-Collage gestalten: Ideen für Hund, Katze und Co., vom Welpen bis heute, Charakter-Seiten und Erinnerungsbilder. Mit Tipps zu Fotos, Layout und Export.",
     h1="Haustier-Collage: Ideen für Hund, Katze und Co.",
     intro="Kaum etwas fotografieren wir so oft wie unsere Haustiere. Eine Collage holt die besten Bilder aus der Galerie und zeigt, was dein Tier so besonders macht.",
     img="quiet-pair",
     body="""<h2>Ideen für die Haustier-Collage</h2>
<h3>Vom Welpen bis heute</h3>
<p>Das erste Foto vom Tag des Einzugs neben einem aktuellen Bild, gerne am selben Platz. Mit „Vorher & Nachher“ sieht man auf einen Blick, wie aus dem kleinen Knäuel ein stattlicher Hund oder eine selbstbewusste Katze geworden ist.</p>
<h3>Charakter-Seite</h3>
<p>Schlafend, spielend, bettelnd, beleidigt: Eine Collage mit sechs typischen Gesichtsausdrücken und kurzen Beschriftungen zeigt die Persönlichkeit deines Tiers. Diese Collagen sind lustig und werden oft geteilt.</p>
<h3>Ein Jahr mit dem Haustier</h3>
<p>Schnee an der Schnauze im Januar, Badesee im Juli, Laubhaufen im Oktober. Ein Raster mit zwölf Monaten funktioniert für Tiere genauso gut wie für Menschen.</p>
<h3>Zwei Freunde</h3>
<p>Kind und Hund, zwei Katzen oder Pferd und Reiterin: Ein Zwei-Bild-Layout wie Quiet Pair setzt eine Freundschaft schön in Szene.</p>
<h3>Erinnerung an ein verstorbenes Tier</h3>
<p>Eine ruhige Collage mit den liebsten Bildern, viel Weißraum, Name und Lebensjahren. Gedruckt und gerahmt, ist sie für viele ein tröstlicher Platz der Erinnerung.</p>
<h2>Bessere Tierfotos für die Collage</h2>
<ol class="checks">
<li><b>Auf Augenhöhe</b> Geh in die Hocke oder leg dich auf den Boden. Fotos von oben lassen Tiere klein und fremd wirken.</li>
<li><b>Tageslicht</b> Am Fenster oder draußen werden Fotos schärfer, weil die Kamera kürzer belichten kann. Bei schwarzem Fell hilft weiches, helles Licht besonders.</li>
<li><b>Augen scharf</b> Wenn die Augen scharf sind, verzeiht man unscharfe Ohren oder Pfoten.</li>
<li><b>Serienbilder</b> Tiere bewegen sich ständig. Mach mehrere Fotos hintereinander und wähle das beste.</li>
<li><b>Geräusch als Trick</b> Ein leises Rascheln oder Pfeifen sorgt für aufmerksame Ohren und einen Blick in die Kamera.</li>
</ol>
<h2>So erstellst du die Collage in der App</h2>
<ol>
<li>Wähle in deiner Galerie zehn bis zwanzig Favoriten aus.</li>
<li>Öffne Collage Builder und wähle über den orangen Plus-Button im Blatt „Erstellen“ die Kachel Raster, oder tippe auf dem Startbildschirm bei Smart Collage auf „Ausprobieren“. Die App erkennt auf deinem Gerät Motive, Schärfe und Ausrichtung und sortiert passende Designs nach oben.</li>
<li>Prüfe jede Zelle: Ohren, Schwanz und Pfoten sollten nicht unglücklich angeschnitten sein. Verschiebe und zoome, bis es passt.</li>
<li>Für eine Charakter-Seite wechselst du zu Freistil und ergänzt kurze Beschriftungen und ein paar Sticker.</li>
<li>Passe Farben an. Ein leichter Filter wie Clean oder Golden bringt Fell schön zur Geltung.</li>
<li>Exportiere und teile die Collage oder speichere sie zum Drucken.</li>
</ol>
<h2>Layout-Tipps</h2>
<p>Abgerundete Ecken passen gut zu verspielten Tierfotos. Wenn das Fell eher dunkel ist, wirkt ein heller Hintergrund freundlicher; bei hellem Fell setzt ein dunkler Hintergrund einen schönen Kontrast. Für eine Story eignet sich das Format 9:16, für den Feed 4:5. Diese Größenempfehlungen können sich ändern, prüfe sie vor dem Posten.</p>
<h2>Als Geschenk</h2>
<p>Eine gedruckte Haustier-Collage freut nicht nur dich, sondern auch Tiersitter, Züchter oder Freunde, die dein Tier lieben. Für einen Abzug in 10×15 cm brauchst du bei 300 DPI etwa 1200×1800 Pixel. Und weil die App ohne Konto und ohne Werbung auskommt, kannst du in Ruhe gestalten, ohne dich durch Anzeigen zu klicken.</p>""",
     faq=[("Wie bekomme ich scharfe Fotos von meinem Haustier?", "Fotografiere bei Tageslicht auf Augenhöhe, achte auf scharfe Augen und nutze Serienbilder, um das beste Foto auszuwählen."),
          ("Welches Layout passt für Hund und Kind?", "Ein Zwei-Bild-Layout wie die Vorlage Quiet Pair oder ein Vergleich mit „Vorher & Nachher“, wenn du zeigen willst, wie beide gemeinsam groß geworden sind."),
          ("Kann ich lustige Beschriftungen hinzufügen?", "Ja. Im Freistil setzt du Text in verschiedenen Schriften und ergänzt Sticker und Formen.")],
     related=["family-collage", "freestyle-collage", "choosing-photos-for-a-collage"]),

dict(key="how-to-make-a-photo-collage", kind="k3", lang="de", path="/de/ratgeber/fotocollage-erstellen/",
     title="Fotocollage erstellen: Anleitung Schritt für Schritt",
     desc="Fotocollage erstellen auf dem Handy: Schritt-für-Schritt-Anleitung von der Fotoauswahl über Layout, Abstände und Bearbeitung bis zum Export für Feed oder Druck.",
     h1="Fotocollage erstellen: Schritt für Schritt",
     intro="Eine gute Fotocollage entsteht nicht durch Zufall, sondern in wenigen klaren Schritten. Diese Anleitung führt dich vom ersten Foto bis zur fertigen Datei, egal ob für Instagram, den Familienchat oder die Wand.",
     img="editor",
     body="""<h2>Schritt 1: Ziel festlegen</h2>
<p>Bevor du Fotos auswählst, überleg kurz, wo die Collage landen soll. Das bestimmt Format und Anzahl der Bilder. Ein Feed-Beitrag braucht ein anderes Format als eine Story, ein Poster ganz andere Pixelmaße als ein Bild für den Messenger.</p>
<div class="table-scroll"><table>
<tr><th>Ziel</th><th>Format</th><th>Fotos</th></tr>
<tr><td>Feed-Beitrag</td><td>4:5 oder 1:1</td><td>2 bis 9</td></tr>
<tr><td>Story</td><td>9:16</td><td>2 bis 5</td></tr>
<tr><td>Karussell</td><td>4:5 pro Slide</td><td>2 bis 4 pro Slide</td></tr>
<tr><td>Poster oder Fotoabzug</td><td>2:3, A4, A3</td><td>beliebig, auch 20 und mehr</td></tr>
</table></div>
<h2>Schritt 2: Fotos auswählen</h2>
<p>Die Auswahl entscheidet mehr über die Qualität als jedes Layout. Nimm lieber wenige starke Bilder als viele mittelmäßige. Achte auf Schärfe, eine Mischung aus Nähe und Weite und eine ähnliche Farbstimmung. Aus Serien ähnlicher Fotos behältst du nur das beste.</p>
<h2>Schritt 3: Die Art der Collage wählen</h2>
<ul>
<li><b>Raster:</b> ruhig und schnell, ideal für viele Fotos.</li>
<li><b>Freie Collage:</b> Fotos auf Ebenen, mit Text, Stickern und Schatten, ideal für persönliche Seiten.</li>
<li><b>Vorlage:</b> fertiges Design, in das du nur deine Fotos einsetzt.</li>
<li><b>Automatisch:</b> Die App schlägt Layouts passend zu deinen Fotos vor.</li>
</ul>
<h2>Schritt 4: In der App umsetzen</h2>
<p>So gehst du in Collage Builder vor:</p>
<ol>
<li>Tippe unten auf den orangen Plus-Button und wähle im Blatt „Erstellen“ unter „Wähle, wie du starten möchtest“ Raster, Freistil oder Karussell. Alternativ öffnest du über „Alle ansehen“ die Vorlagen oder tippst bei Smart Collage auf „Ausprobieren“.</li>
<li>Wähle deine Fotos. Im Raster sind 1 bis 100 möglich, die App verteilt sie automatisch.</li>
<li>Ordne die Fotos: Mit langem Tippen tauschst du zwei Bilder, in jeder Zelle kannst du verschieben und zoomen.</li>
<li>Stelle Abstände, Ränder und abgerundete Ecken ein.</li>
<li>Bearbeite einzelne Fotos über die Werkzeuge unten im Editor: „Ersetzen“, „Zuschneiden“, „Anpassen“, „Filter“, „Maske“ und „Rahmen“.</li>
<li>Füge bei Bedarf Text und Sticker hinzu.</li>
</ol>
<h2>Schritt 5: Farben angleichen</h2>
<p>Fotos aus verschiedenen Situationen haben unterschiedliche Farben. Über „Anpassen“ regelst du Belichtung, Kontrast, Wärme, Lichter und Tiefen. Ein gemeinsamer Filter, etwa Clean, Golden, Nordic oder Mono, verbindet die Bilder. Mit dem Regler „Intensität“ hältst du den Effekt dezent, damit die Fotos natürlich bleiben.</p>
<h2>Schritt 6: Prüfen</h2>
<ol class="checks">
<li><b>Angeschnittene Köpfe</b> Kontrolliere jede Zelle. Kein Gesicht sollte am Rand abgeschnitten sein.</li>
<li><b>Klein betrachten</b> Zoom heraus. Wenn die Collage auch klein noch lesbar ist, funktioniert sie im Feed.</li>
<li><b>Text</b> Rechtschreibung prüfen und sicherstellen, dass nichts Wichtiges am Rand klebt.</li>
<li><b>Ausgewogenheit</b> Helle und dunkle Bilder sollten nicht alle auf einer Seite liegen.</li>
</ol>
<h2>Schritt 7: Exportieren</h2>
<p>Tippe auf „Exportieren“. Im Export-Dialog wählst du unter „Format“ zwischen JPEG, PNG und PDF und unter „Größe“ die Auflösung, etwa „Standard“ mit 1080×1350 oder „Hoch“ mit 1728×2160. Für den Druck gibt es höhere Auflösungen bis 8K; Größen über 2160 px sind Teil von Pro. JPEG ist der Allrounder, PNG bewahrt feinen Text und Grafiken verlustfrei, PDF eignet sich für Druckereien. Über den Regler „Qualität“ steuerst du bei JPEG die Kompression, ein Wert um 90 Prozent ist ein guter Kompromiss. Direkt aus dem Dialog kannst du auch drucken.</p>
<h2>Schritt 8: Speichern und weitermachen</h2>
<p>Jedes Design bleibt unter „Projekte“ gespeichert. So kannst du später Fotos austauschen, eine zweite Version im Story-Format anlegen oder die Collage im nächsten Jahr als Vorlage nutzen.</p>""",
     faq=[("Wie erstelle ich am schnellsten eine Fotocollage?", "Wähle die Fotos aus und nutze ein Raster oder lass dir automatisch passende Layouts vorschlagen. In Collage Builder wählst du dafür im Blatt „Erstellen“ Raster oder tippst bei Smart Collage auf „Ausprobieren“."),
          ("Wie viele Fotos sollte eine Collage haben?", "Für den Feed zwei bis neun, für eine Story zwei bis fünf. Für Poster dürfen es deutlich mehr sein, das Raster in der App nimmt bis zu 100 Fotos auf."),
          ("In welchem Format sollte ich speichern?", "JPEG für Fotos und zum Teilen, PNG für Collagen mit viel Text oder Grafik, PDF für den Druck.")],
     related=["choosing-photos-for-a-collage", "collage-design-tips", "photo-grid"]),

dict(key="collage-sizes-for-social-media", kind="k3", lang="de", path="/de/ratgeber/collage-groessen-social-media/",
     title="Collage-Größen für Social Media: Pixelmaße und Formate",
     desc="Die richtige Collage-Größe für Instagram, Facebook, Pinterest, X und YouTube: Pixelmaße, Seitenverhältnisse und Tipps, damit nichts unschön abgeschnitten wird.",
     h1="Die richtigen Collage-Größen für Social Media",
     intro="Eine Collage kann noch so schön sein: Im falschen Format schneidet die Plattform sie zu, und Köpfe oder Text verschwinden. Hier findest du die gängigen Maße auf einen Blick.",
     img="export",
     body="""<h2>Warum das Format so wichtig ist</h2>
<p>Jede Plattform zeigt Bilder in bestimmten Seitenverhältnissen an. Passt deine Collage nicht dazu, wird sie automatisch beschnitten oder mit Rändern aufgefüllt. Bei einem Einzelfoto ist das ärgerlich, bei einer Collage oft fatal, weil gerade die äußeren Zellen fehlen. Deshalb lohnt es sich, das Format vor dem Gestalten festzulegen, nicht erst beim Export.</p>
<h2>Die gängigen Größen</h2>
<div class="table-scroll"><table>
<tr><th>Plattform und Verwendung</th><th>Seitenverhältnis</th><th>Pixel</th></tr>
<tr><td>Instagram Feed, Hochformat</td><td>4:5</td><td>1080×1350</td></tr>
<tr><td>Instagram Feed, Quadrat</td><td>1:1</td><td>1080×1080</td></tr>
<tr><td>Instagram Story und Reel</td><td>9:16</td><td>1080×1920</td></tr>
<tr><td>Facebook Beitrag, Querformat</td><td>ca. 1,91:1</td><td>1200×630</td></tr>
<tr><td>Facebook Beitrag, Quadrat</td><td>1:1</td><td>1080×1080</td></tr>
<tr><td>Pinterest Pin</td><td>2:3</td><td>1000×1500</td></tr>
<tr><td>X (Twitter) Beitrag</td><td>16:9</td><td>1600×900</td></tr>
<tr><td>YouTube Thumbnail</td><td>16:9</td><td>1280×720</td></tr>
</table></div>
<p>Das sind gängige Empfehlungen der Plattformen. Sie können sich ändern, prüfe sie daher vor wichtigen Beiträgen in der Hilfe der jeweiligen Plattform.</p>
<h2>Welches Format für welche Collage?</h2>
<ul>
<li><b>Hochformat 4:5</b> nimmt im Feed die meiste Fläche ein. Ideal für Raster mit vier bis neun Fotos und für Magazin-Layouts.</li>
<li><b>Quadrat 1:1</b> ist der sichere Allrounder, der auf fast allen Plattformen ohne Beschnitt funktioniert.</li>
<li><b>Story 9:16</b> füllt den ganzen Bildschirm. Gut für zwei bis drei Querformat-Fotos übereinander oder ein großes Foto mit Text.</li>
<li><b>Pin 2:3</b> passt zu langen Collagen wie Rezepten, Moodboards oder Reisetipps.</li>
<li><b>Querformat 16:9</b> eignet sich für Thumbnails, Präsentationen und Vergleiche nebeneinander.</li>
</ul>
<h2>Sichere Zonen beachten</h2>
<p>Bei Stories und Reels blendet die Plattform oben Profilname und unten Antwortfeld oder Buttons ein. Halte wichtige Fotos und Text deshalb etwas vom oberen und unteren Rand fern. Im Feed zeigen manche Profilansichten Beiträge zudem zugeschnitten als Vorschau. Platziere das wichtigste Motiv eher mittig.</p>
<h2>Formate in der App einstellen</h2>
<ol>
<li>In Collage Builder findest du unter „Vorlagen“ die Größen-Chips „Beliebige Größe“, 4:5, 1:1, 9:16, 16:9 und 2:3. Damit filterst du Vorlagen gleich nach dem passenden Format.</li>
<li>Über den orangen Plus-Button öffnest du das Blatt „Erstellen“. Die Kachel „Social-Größen“ bietet „Exakte Größen für Posts, Stories und Pins“; bei Raster oder Freistil legst du die Canvas-Größe für deine eigene Collage fest.</li>
<li>Im Export-Dialog wählst du unter „Größe“ die Ausgabegröße, zum Beispiel Standard mit 1080×1350 für einen Feed-Beitrag im Hochformat.</li>
</ol>
<h2>Eine Collage, mehrere Formate</h2>
<p>Willst du dieselbe Collage im Feed und in der Story zeigen, gestalte zwei Versionen statt eine zu zwängen. Speichere das Design unter „Projekte“, lege eine Kopie im anderen Format an und ordne die Fotos neu. Das dauert wenige Minuten und sieht deutlich besser aus als ein Hochformat mit dicken Balken in der Story.</p>
<h2>Qualität beim Hochladen</h2>
<ol class="checks">
<li><b>Exakte Maße</b> Lade genau in der empfohlenen Größe hoch, dann muss die Plattform weniger umrechnen.</li>
<li><b>Hohe JPEG-Qualität</b> Ein Wert um 90 Prozent beim Regler „Qualität“ hält die Datei handlich und das Bild sauber.</li>
<li><b>PNG für Text</b> Collagen mit feiner Schrift profitieren von PNG, weil Buchstaben nicht verwaschen.</li>
<li><b>Nicht größer als nötig</b> Für Social Media bringt ein 8K-Export keinen Vorteil, weil die Plattform ohnehin verkleinert.</li>
</ol>
<h2>Häufige Fehler</h2>
<p>Der häufigste Fehler ist eine Querformat-Collage im Feed. Sie wird klein angezeigt und geht zwischen den Hochformat-Beiträgen anderer unter. Ebenfalls verbreitet: Text, der in der Story genau hinter dem Antwortfeld verschwindet, oder ein Pin im Quadratformat, der in der Pinnwand neben langen Pins kaum auffällt. Wenn du vor dem Gestalten kurz auf diese Tabelle schaust, vermeidest du alle drei Probleme.</p>""",
     faq=[("Welche Größe hat eine Instagram-Collage?", "Für den Feed im Hochformat 1080×1350 Pixel (4:5) oder quadratisch 1080×1080. Für Stories 1080×1920 (9:16). Die Empfehlungen können sich ändern."),
          ("Warum wird meine Collage abgeschnitten?", "Meist passt das Seitenverhältnis nicht zur Plattform. Lege das Format vor dem Gestalten fest und exportiere in den empfohlenen Maßen."),
          ("Lohnt sich ein 4K- oder 8K-Export für Social Media?", "Nein, Plattformen verkleinern Bilder ohnehin. Hohe Auflösungen lohnen sich vor allem für den Druck.")],
     related=["instagram-carousel", "print-a-photo-collage", "how-to-make-a-photo-collage"]),

dict(key="print-a-photo-collage", kind="k3", lang="de", path="/de/ratgeber/fotocollage-drucken/",
     title="Fotocollage drucken: Auflösung, Formate und Tipps",
     desc="Fotocollage drucken in bester Qualität: Wie viele Pixel du für 10×15, A4 und A3 brauchst, welches Dateiformat sich eignet und was du vorher prüfen solltest.",
     h1="Fotocollage drucken: so wird der Ausdruck scharf",
     intro="Auf dem Handybildschirm sieht fast jede Collage gut aus. Im Druck zeigt sich, ob die Auflösung reicht. Mit ein paar Zahlen und Regeln gelingt der Ausdruck auf Anhieb.",
     img="single-frame",
     body="""<h2>Die 300-DPI-Regel</h2>
<p>Für scharfe Fotodrucke gilt eine einfache Faustregel: 300 Pixel pro Zoll, also 300 DPI. Ein Zoll entspricht 2,54 Zentimetern. Willst du wissen, wie viele Pixel du brauchst, multiplizierst du die Druckgröße in Zoll mit 300. Ein Abzug in 4×6 Zoll, das entspricht etwa 10×15 Zentimetern, braucht demnach 1200×1800 Pixel.</p>
<div class="table-scroll"><table>
<tr><th>Druckgröße</th><th>Pixel bei 300 DPI</th><th>Hinweis</th></tr>
<tr><td>10×15 cm (4×6 Zoll)</td><td>1200×1800</td><td>Klassischer Fotoabzug, Karte</td></tr>
<tr><td>20×25 cm (8×10 Zoll)</td><td>2400×3000</td><td>Bilderrahmen, Geschenk</td></tr>
<tr><td>A4</td><td>2480×3508</td><td>Wandbild, Fotobuchseite</td></tr>
<tr><td>A3</td><td>3508×4961</td><td>Poster</td></tr>
</table></div>
<p>Bei großen Postern, die man aus einiger Entfernung betrachtet, kann eine etwas geringere Auflösung genügen. Für alles, was man in die Hand nimmt oder aus der Nähe ansieht, solltest du die 300 DPI einhalten.</p>
<h2>Das passende Seitenverhältnis</h2>
<p>Gestalte die Collage gleich im Seitenverhältnis des Drucks. Ein 10×15-Abzug entspricht 2:3, A4 und A3 haben ein Verhältnis von etwa 1:1,41. Druckst du eine Collage im Format 4:5 auf A4, schneidet die Druckerei sie zu oder setzt weiße Ränder. In Collage Builder findest du unter „Vorlagen“ den Größen-Chip 2:3, der zu klassischen Fotoabzügen passt.</p>
<h2>Welches Dateiformat?</h2>
<ul>
<li><b>PDF</b> ist für Druckereien oft die beste Wahl, besonders bei Collagen mit Text.</li>
<li><b>PNG</b> speichert verlustfrei und hält Schrift und Grafiken gestochen scharf, die Dateien werden aber groß.</li>
<li><b>JPEG</b> mit hoher Qualität ist für reine Fotocollagen völlig ausreichend und wird von jedem Fotodienst akzeptiert.</li>
</ul>
<h2>So exportierst du für den Druck</h2>
<ol>
<li>Öffne dein Design in Collage Builder und tippe auf „Exportieren“.</li>
<li>Wähle unter „Format“ PDF, PNG oder JPEG.</li>
<li>Wähle unter „Größe“ eine hohe Auflösung. Für A4 und größer brauchst du mehr als 2160 px; diese Größen bis 8K gehören zu Pro.</li>
<li>Stelle bei JPEG den Regler „Qualität“ hoch, für den Druck gern über 90 Prozent.</li>
<li>Speichere die Datei oder tippe auf „Druck“, um direkt zu drucken.</li>
</ol>
<h2>Checkliste vor dem Druck</h2>
<ol class="checks">
<li><b>Rand lassen</b> Druckereien schneiden oft wenige Millimeter ab. Halte Gesichter und Text etwas vom Rand fern.</li>
<li><b>Helligkeit prüfen</b> Bildschirme leuchten, Papier nicht. Drucke wirken oft dunkler. Hebe die Belichtung über „Anpassen“ leicht an, wenn deine Collage sehr dunkel ist.</li>
<li><b>Ausgangsfotos prüfen</b> Ein kleines, stark gezoomtes Foto wird im Druck unscharf, selbst wenn die Collage eine hohe Auflösung hat. Zoome Zellen nicht zu weit hinein.</li>
<li><b>Probedruck</b> Bei großen Formaten lohnt sich ein kleiner Probedruck auf dem Heimdrucker, um Farben und Text zu kontrollieren.</li>
<li><b>Text gegenlesen</b> Tippfehler fallen gedruckt plötzlich jedem auf.</li>
</ol>
<h2>Matt oder glänzend?</h2>
<p>Glänzendes Papier lässt Farben kräftig leuchten, spiegelt aber im Rahmen hinter Glas. Mattes Papier wirkt edler, ist unempfindlicher gegen Fingerabdrücke und eignet sich gut für Collagen mit Text oder Schwarz-Weiß-Fotos. Für Geschenke und Wandbilder ist matt oft die angenehmere Wahl.</p>
<h2>Ideen für gedruckte Collagen</h2>
<p>Ein Jahresrückblick als Poster, eine Familiencollage für die Großeltern, eine Hochzeits-Dankeskarte oder eine Scrapbook-Seite fürs Fotoalbum: Gedruckte Collagen sind langlebige Erinnerungen. Speichere deine Druckvorlagen unter „Projekte“, dann kannst du sie jederzeit erneut exportieren.</p>""",
     faq=[("Wie viele Pixel brauche ich für einen A4-Druck?", "Bei 300 DPI etwa 2480×3508 Pixel. Für A3 sind es etwa 3508×4961 Pixel."),
          ("Welches Dateiformat ist für den Druck am besten?", "PDF für Druckereien und Collagen mit Text, PNG für verlustfreie Qualität, JPEG mit hoher Qualität für reine Fotocollagen."),
          ("Warum wirkt mein Ausdruck dunkler als auf dem Handy?", "Bildschirme leuchten selbst, Papier reflektiert nur Licht. Hebe die Belichtung vor dem Druck leicht an und mache bei großen Formaten einen Probedruck.")],
     related=["collage-sizes-for-social-media", "wedding-collage", "family-collage"]),

dict(key="choosing-photos-for-a-collage", kind="k3", lang="de", path="/de/ratgeber/fotos-fuer-collage-auswaehlen/",
     title="Fotos für eine Collage auswählen: So triffst du die Auswahl",
     desc="Die richtigen Fotos für deine Collage auswählen: Hauptbild finden, Nähe und Weite mischen, Farben abstimmen und Doppelte aussortieren. Mit Checkliste.",
     h1="Fotos für eine Collage auswählen",
     intro="Ob eine Collage gelingt, entscheidet sich meist schon bei der Auswahl der Fotos. Mit einer klaren Methode wird aus hundert Handyfotos eine Handvoll Bilder, die zusammen eine Geschichte erzählen.",
     img="magazine",
     body="""<h2>Warum weniger fast immer mehr ist</h2>
<p>Der häufigste Grund für unruhige Collagen ist nicht das Layout, sondern die Menge. Wer alle Fotos eines Tages hineinpackt, bekommt viele kleine Zellen, in denen nichts mehr wirkt. Jedes zusätzliche Bild nimmt den anderen Fläche weg. Eine gute Faustregel: Für den Feed reichen meist vier bis neun Fotos. Erst wenn eine Collage gedruckt oder groß angezeigt wird, dürfen es mehr sein.</p>
<h2>Die Methode in vier Durchgängen</h2>
<ol>
<li><b>Grob sortieren:</b> Geh alle Fotos durch und markiere spontan alles, was dir gefällt. Nicht nachdenken, nur auswählen.</li>
<li><b>Doppelte streichen:</b> Aus jeder Serie ähnlicher Fotos bleibt nur das beste. Das ist meist das schärfste mit dem schönsten Ausdruck.</li>
<li><b>Hauptbild bestimmen:</b> Welches Foto fasst den Moment am besten zusammen? Es bekommt später die größte Zelle.</li>
<li><b>Ergänzen statt wiederholen:</b> Die restlichen Fotos sollten etwas zeigen, das im Hauptbild fehlt, etwa ein Detail, einen anderen Ort oder eine andere Person.</li>
</ol>
<h2>Worauf du bei jedem Foto achtest</h2>
<ol class="checks">
<li><b>Schärfe</b> Verwackelte Bilder fallen in einer Collage stärker auf, weil sie direkt neben scharfen stehen.</li>
<li><b>Licht</b> Gut belichtete Fotos sind leichter zu kombinieren. Sehr dunkle Bilder ziehen eine Collage herunter.</li>
<li><b>Ausrichtung</b> Hoch- und Querformate gemischt ergeben spannendere Layouts. Prüfe aber, ob das Hauptmotiv auch in eine schmale Zelle passt.</li>
<li><b>Raum ums Motiv</b> Fotos mit etwas Platz rund um das Motiv lassen sich besser zuschneiden als eng aufgenommene.</li>
<li><b>Gesichter</b> Offene Augen, natürlicher Ausdruck. Bei Gruppenfotos ist ein Bild, auf dem alle gut aussehen, mehr wert als drei, auf denen je einer blinzelt.</li>
</ol>
<h2>Die richtige Mischung</h2>
<div class="table-scroll"><table>
<tr><th>Bildtyp</th><th>Aufgabe in der Collage</th><th>Beispiel</th></tr>
<tr><td>Übersicht</td><td>Zeigt, wo und wann</td><td>Strand, Festsaal, Garten</td></tr>
<tr><td>Menschen</td><td>Gibt Gefühl und Nähe</td><td>Lachen, Umarmung, Blick in die Kamera</td></tr>
<tr><td>Detail</td><td>Gibt Tiefe und Ruhe</td><td>Hände, Essen, Blumen, Schuhe</td></tr>
<tr><td>Stimmung</td><td>Rundet ab</td><td>Sonnenuntergang, leerer Tisch nach der Feier</td></tr>
</table></div>
<h2>Farben zusammendenken</h2>
<p>Fotos aus derselben Situation passen farblich meist von allein. Schwieriger wird es, wenn du Bilder aus verschiedenen Monaten oder von verschiedenen Kameras kombinierst. Achte dann auf eine gemeinsame Farbfamilie, zum Beispiel warme Töne oder kühle Blautöne. Ein einzelnes Foto, das farblich völlig herausfällt, kannst du mit einem Schwarz-Weiß-Filter retten oder bewusst als Akzent setzen.</p>
<h2>Hilfe von der App</h2>
<p>Wer sich mit der Auswahl schwertut, kann Smart Collage in Collage Builder ausprobieren. Die App misst auf deinem Gerät Gesichter, Motive, Schärfe, Ausrichtung und Farbe deiner Fotos und sortiert Designs danach, wie gut sie passen. Unscharfe Bilder oder unpassende Formate werden dabei eher nach hinten sortiert. Das ersetzt nicht deine Entscheidung, zeigt aber schnell, welche Kombination funktioniert. Mit „Zufällig mischen“ bekommst du neue Varianten.</p>
<h2>Rechte und Rücksicht</h2>
<p>Verwende nur Fotos, die du selbst gemacht hast oder für die du die Erlaubnis hast. Sind andere Personen gut erkennbar, frag sie, bevor du die Collage öffentlich teilst. Das gilt besonders für Kinder und für Fotos, die jemand vielleicht nicht so schmeichelhaft findet wie du.</p>
<h2>Kurz zusammengefasst</h2>
<p>Erst grob auswählen, dann Doppelte streichen, ein Hauptbild festlegen und mit Details und Menschen ergänzen. Auf Schärfe, Licht und Farben achten. Und lieber ein Foto zu wenig als eines zu viel: Was nicht in die Collage passt, kann in die nächste.</p>""",
     faq=[("Wie viele Fotos gehören in eine Collage?", "Für Social Media meist vier bis neun. Für Poster oder Fotobuchseiten dürfen es deutlich mehr sein."),
          ("Wie finde ich das richtige Hauptbild?", "Wähle das Foto, das den Moment am besten zusammenfasst: scharf, gut belichtet und mit klarem Motiv. Es bekommt die größte Zelle."),
          ("Kann die App bei der Auswahl helfen?", "Ja. Smart Collage in Collage Builder analysiert Schärfe, Gesichter, Motive, Ausrichtung und Farbe auf dem Gerät und sortiert passende Designs nach oben.")],
     related=["how-to-make-a-photo-collage", "smart-collage", "collage-design-tips"]),

dict(key="collage-design-tips", kind="k3", lang="de", path="/de/ratgeber/collage-gestalten-tipps/",
     title="Collage gestalten: 10 Design-Tipps für schönere Fotocollagen",
     desc="Collage gestalten wie ein Profi: zehn Design-Tipps zu Hauptbild, Weißraum, Abständen, Farben, Schrift und Blickführung für schönere Fotocollagen.",
     h1="Collage gestalten: 10 Tipps für schönere Ergebnisse",
     intro="Gute Collagen folgen ein paar einfachen Gestaltungsregeln, die man von Zeitschriften und Fotobüchern kennt. Mit diesen zehn Tipps wirken deine Collagen ruhiger, klarer und hochwertiger.",
     img="luxury",
     body="""<h2>1. Ein Bild ist der Star</h2>
<p>Gib einem Foto deutlich mehr Fläche als den anderen. Ohne Hauptbild weiß das Auge nicht, wo es anfangen soll, und die Collage wirkt wie eine Kontaktliste. Das größte Bild liegt idealerweise oben links oder in der Mitte, dort beginnt der Blick.</p>
<h2>2. Weißraum ist kein verschenkter Platz</h2>
<p>Abstände zwischen den Fotos und ein Rand außen herum lassen die Bilder atmen. Eine Collage mit etwas Luft wirkt fast immer hochwertiger als eine, die bis zum Rand vollgestopft ist.</p>
<h2>3. Abstände konsequent halten</h2>
<p>Ob schmal oder breit: Alle Abstände sollten gleich sein, und der Außenrand ungefähr so breit wie die Abstände dazwischen oder etwas breiter. Ungleichmäßige Lücken wirken wie ein Versehen. In Collage Builder stellst du Abstände und Ränder im Raster zentral ein, im Freistil helfen Hilfslinien und das Einrasten beim Ausrichten.</p>
<h2>4. Eine Farbfamilie wählen</h2>
<p>Fotos mit ähnlichen Farbtönen wirken zusammen ruhig. Gleiche abweichende Bilder an oder verbinde alle mit einem gemeinsamen Filter in niedriger Intensität. Schwarz-Weiß ist die eleganteste Lösung, wenn Fotos aus ganz unterschiedlichen Situationen stammen.</p>
<h2>5. Hintergrund bewusst wählen</h2>
<ul>
<li><b>Weiß</b> wirkt klar, modern und lässt Farben leuchten.</li>
<li><b>Schwarz</b> wirkt dramatisch und passt zu filmischen, dunklen Fotos.</li>
<li><b>Eine Farbe aus den Fotos</b> verbindet alles zu einer Einheit.</li>
<li><b>Papierstruktur</b> gibt Scrapbook- und Erinnerungsseiten Wärme.</li>
</ul>
<h2>6. Blickrichtungen nutzen</h2>
<p>Menschen und Tiere sollten in die Collage hineinschauen, nicht hinaus. Eine Person, die nach rechts blickt, gehört eher auf die linke Seite. So bleibt der Blick des Betrachters im Bild.</p>
<h2>7. Höchstens zwei Schriften</h2>
<p>Eine Schrift für die Überschrift, eine für kurze Texte. Mehr wirkt unruhig. Text braucht Kontrast zum Hintergrund und sollte kein Gesicht verdecken. Prüfe die Lesbarkeit, indem du die Collage verkleinert ansiehst.</p>
<h2>8. Sticker und Deko sparsam</h2>
<p>Ein paar Akzente machen eine Collage persönlich, zu viele lenken von den Fotos ab. Greif bei Stickern die Farben deiner Fotos auf, dann wirken sie wie ein Teil des Designs.</p>
<h2>9. Rhythmus durch Abwechslung</h2>
<p>Wechsle zwischen Nah und Weit, zwischen Hell und Dunkel, zwischen Menschen und Details. Stehen zwei ähnliche Fotos direkt nebeneinander, tausche eines mit einem anderen Bild. In der App geht das mit langem Tippen auf ein Foto.</p>
<h2>10. Klein testen</h2>
<p>Die meisten Collagen werden auf einem Handy in einem Feed gesehen, nicht bildschirmfüllend. Verkleinere deine Collage oder halte das Handy auf Armlänge. Wenn Hauptbild und Überschrift dann noch wirken, ist die Collage gelungen.</p>
<h2>Kurz-Checkliste</h2>
<ol class="checks">
<li><b>Hauptbild</b> Gibt es ein klares Foto, das heraussticht?</li>
<li><b>Abstände</b> Sind alle Lücken gleich breit?</li>
<li><b>Ausschnitte</b> Sind alle Köpfe vollständig und kein Motiv unglücklich angeschnitten?</li>
<li><b>Farben</b> Wirkt die Collage wie aus einem Guss?</li>
<li><b>Text</b> Ist alles lesbar und fehlerfrei?</li>
</ol>
<h2>Abkürzung gefällig?</h2>
<p>Wenn du keine Zeit für Feinschliff hast, liefern Vorlagen und automatisch vorgeschlagene Layouts eine gute Grundlage, bei der Abstände und Proportionen bereits stimmen. In Collage Builder findest du unter „Vorlagen“ Designs in Stilen wie Minimal, Klassisch, Editorial oder Luxus, und Smart Collage sortiert Designs passend zu deinen Fotos. Danach wendest du die Tipps oben nur noch auf die Details an.</p>""",
     faq=[("Was macht eine Collage schön?", "Ein klares Hauptbild, gleichmäßige Abstände, genug Weißraum, eine einheitliche Farbwelt und sparsam eingesetzter Text."),
          ("Welche Hintergrundfarbe passt zu einer Fotocollage?", "Weiß wirkt klar und modern, Schwarz dramatisch, und eine Farbe aus deinen Fotos verbindet alles zu einer Einheit."),
          ("Wie viele Schriften sollte ich verwenden?", "Höchstens zwei: eine für die Überschrift und eine für kurze Texte.")],
     related=["choosing-photos-for-a-collage", "freestyle-collage", "magazine-collage"]),
]
