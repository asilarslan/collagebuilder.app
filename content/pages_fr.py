# Pages de contenu françaises de collagebuilder.app (voir PAGES_SPEC.md).
# Public visé : France, Belgique, Suisse, Québec. L’appli est traduite en français : libellés d’interface de la version française.
# Règles : pas de prix, de notes, de chiffres d’utilisateurs ni de vitesses inventés ; Android uniquement.

PAGES = [
dict(key="photo-grid", kind="k1", lang="fr", path="/fr/collages/grille-photo/",
     title="Grille photo : faire un collage de 1 à 100 photos sur Android",
     desc="Créez une grille photo sur Android : quelles photos choisir, espacement, marges, coins arrondis et format, puis les étapes pour réussir votre collage en grille.",
     h1="Faire une grille photo réussie",
     intro="La grille est le collage le plus simple et le plus polyvalent : des cases bien alignées, des photos qui se répondent. Voici comment en tirer le meilleur, de deux à cent photos.",
     img="grid",
     body="""<h2>Qu’est-ce qu’une grille photo ?</h2>
<p>Une grille photo réunit plusieurs images dans des cases rectangulaires alignées, séparées par un espacement régulier. C’est le format du montage photo classique : lisible, ordonné et adapté à presque toutes les occasions, du week-end entre amis au récapitulatif d’un chantier. Une grille fonctionne aussi bien avec deux photos côte à côte qu’avec une mosaïque de plusieurs dizaines d’images.</p>
<p>Dans Collage Builder, la grille classique accepte de 1 à 100 photos et les répartit automatiquement. Vous choisissez ensuite parmi des centaines de mises en page, avec espacement, marges et coins arrondis réglables.</p>
<h2>Quand choisir une grille</h2>
<ul>
<li><b>Pour raconter une journée</b> : une série de moments pris au même endroit.</li>
<li><b>Pour comparer</b> : plusieurs tenues, plusieurs plats, plusieurs pièces d’une maison.</li>
<li><b>Pour un souvenir à imprimer</b> : une grille se lit bien sur papier comme sur écran.</li>
<li><b>Pour beaucoup de photos</b> : au-delà d’une dizaine d’images, une grille reste plus claire qu’une composition libre.</li>
</ul>
<h2>Quelles photos fonctionnent le mieux</h2>
<ol class="checks">
<li><b>Une lumière cohérente.</b> Des photos prises au même moment de la journée donnent un ensemble harmonieux.</li>
<li><b>Une photo vedette.</b> Si une image se détache, choisissez une mise en page avec une case plus grande pour elle.</li>
<li><b>Un mélange de cadrages.</b> Alternez gros plans, plans moyens et plans larges pour garder du rythme.</li>
<li><b>Des orientations adaptées.</b> Les photos verticales vont dans les cases hautes, les horizontales dans les cases larges.</li>
</ol>
<h2>Espacement, marges et coins</h2>
<p>L’espacement entre les cases change toute l’ambiance. Sans espace, la grille devient une mosaïque dense et énergique. Un espacement fin et blanc donne un rendu propre, presque galerie. Un espacement large, avec des marges généreuses, évoque un tirage encadré. Les coins arrondis adoucissent l’ensemble et conviennent bien aux collages de famille ou d’enfants ; les coins droits restent plus sobres et graphiques.</p>
<p>Plus vous avez de photos, plus l’espacement doit être fin : avec cinquante images, de gros espaces blancs mangent la place des photos.</p>
<h2>Créer une grille dans l’appli</h2>
<ol>
<li>Touchez le bouton <b>+</b> orange de la barre du bas, puis <b>Grille</b> dans la fenêtre <b>Créer</b>.</li>
<li>Sélectionnez vos photos, de 1 à 100.</li>
<li>Parcourez les mises en page proposées pour ce nombre de photos.</li>
<li>Échangez deux photos d’un appui long, puis recadrez et zoomez dans chaque case pour bien placer les visages.</li>
<li>Réglez l’espacement, les marges et les coins arrondis.</li>
<li>Si besoin, retouchez une photo avec <b>Ajuster</b> ou <b>Filtres</b>.</li>
<li>Touchez <b>Exporter</b> et choisissez le format et la taille.</li>
</ol>
<h2>Format et export</h2>
<div class="table-scroll"><table>
<tr><th>Usage</th><th>Format conseillé</th></tr>
<tr><td>Fil Instagram</td><td>4:5 portrait, 1080×1350</td></tr>
<tr><td>Publication carrée</td><td>1:1, 1080×1080</td></tr>
<tr><td>Story</td><td>9:16, 1080×1920</td></tr>
<tr><td>Tirage 10×15 cm</td><td>2:3, en haute définition</td></tr>
</table></div>
<p>Ces formats recommandés peuvent changer : vérifiez sur la plateforme. Pour partager, un JPEG en taille Standard suffit ; pour imprimer, choisissez une taille plus grande ou le PDF.</p>
<h2>Les erreurs à éviter</h2>
<p>La plus fréquente consiste à laisser un visage coupé par le bord d’une case : prenez quelques secondes pour recadrer chaque photo. Évitez aussi de mélanger des photos très saturées avec des images ternes ; un même filtre appliqué à toute la grille, à faible intensité, suffit souvent à unifier l’ensemble.</p>""",
     faq=[("Combien de photos peut-on mettre dans une grille ?", "La grille classique de Collage Builder accepte de 1 à 100 photos et les répartit automatiquement dans la mise en page."),
          ("Comment échanger deux photos dans la grille ?", "Faites un appui long sur une photo puis déplacez-la sur une autre case : les deux photos changent de place."),
          ("Quel espacement choisir ?", "Un espacement fin et blanc convient à la plupart des grilles. Réduisez-le quand vous avez beaucoup de photos, élargissez-le pour un rendu de tirage encadré.")],
     related=["how-to-make-a-photo-collage", "collage-design-tips", "freestyle-collage"]),

dict(key="freestyle-collage", kind="k1", lang="fr", path="/fr/collages/collage-libre/",
     title="Collage libre : calques, texte et stickers avec le mode Libre",
     desc="Faites un collage libre sur Android avec le mode Libre : calques, groupes, masques, ombres douces, texte, stickers et fonds papier. Conseils et étapes détaillées.",
     h1="Le collage libre avec le mode Libre",
     intro="Quand une grille devient trop sage, le collage libre vous laisse placer chaque photo où vous voulez. Calques, masques, texte et stickers : voici comment garder un résultat soigné.",
     img="freestyle",
     body="""<h2>Le principe du collage libre</h2>
<p>Dans un collage libre, les photos ne sont pas enfermées dans des cases. Vous les posez, les faites pivoter, les superposez, et vous ajoutez autour du texte, des formes ou des stickers. C’est l’esprit du tableau en liège ou de la page de carnet : plus personnel, plus vivant, mais aussi plus exigeant, car c’est vous qui créez l’équilibre.</p>
<p>Le mode <b>Libre</b> de Collage Builder a été pensé pour ça : calques et groupes, repères d’alignement et magnétisme, masques, bordures et ombres douces, texte avec de belles polices, stickers, formes et fonds papier.</p>
<h2>Quand préférer le mode Libre à une grille</h2>
<ul>
<li>Pour une invitation, une carte ou une affiche avec un titre.</li>
<li>Pour un collage qui ressemble à un carnet de voyage ou à du scrapbooking.</li>
<li>Pour mettre en avant une ou deux photos fortes plutôt qu’une série.</li>
<li>Pour mêler photos détourées, formes et texte sur un fond texturé.</li>
</ul>
<h2>Les outils à connaître</h2>
<h3>Calques et groupes</h3>
<p>Chaque élément est un calque que vous pouvez passer devant ou derrière les autres. Regroupez une photo et sa légende pour les déplacer ensemble sans tout décaler.</p>
<h3>Repères et magnétisme</h3>
<p>Les repères d’alignement apparaissent quand un élément s’aligne sur un autre ou sur le centre. C’est le meilleur moyen d’éviter l’effet « posé au hasard » : même un collage libre gagne à avoir quelques lignes droites.</p>
<h3>Masques, bordures et ombres</h3>
<p>Un masque donne une forme à la photo (cercle, arrondi, forme plus graphique). Une fine bordure blanche rappelle un tirage papier, et une ombre douce détache la photo du fond comme si elle était posée dessus.</p>
<h2>Composer sans surcharger</h2>
<ol class="checks">
<li><b>Une photo principale.</b> Faites-la nettement plus grande que les autres.</li>
<li><b>Trois à sept éléments.</b> Au-delà, l’œil ne sait plus où se poser.</li>
<li><b>Deux polices maximum.</b> Une pour le titre, une pour les petits textes.</li>
<li><b>Un fond calme.</b> Un fond papier uni ou légèrement texturé met les photos en valeur.</li>
<li><b>Des stickers en accent.</b> Quelques-uns pour ponctuer, pas pour remplir les vides.</li>
</ol>
<h2>Créer un collage libre dans l’appli</h2>
<ol>
<li>Touchez le bouton <b>+</b>, puis <b>Libre</b> dans la fenêtre <b>Créer</b>.</li>
<li>Choisissez un fond papier ou une couleur.</li>
<li>Ajoutez vos photos, puis redimensionnez et faites pivoter chacune.</li>
<li>Appliquez un <b>Masque</b> ou une <b>Bordure</b> depuis les outils du bas.</li>
<li>Ajoutez un titre, quelques stickers ou formes, et alignez-les grâce aux repères.</li>
<li>Utilisez <b>Calques</b> pour régler l’ordre de superposition.</li>
<li>Touchez <b>Exporter</b> une fois satisfait.</li>
</ol>
<h2>Export</h2>
<p>Un collage libre contient souvent du texte fin : exportez en PNG pour garder des contours nets, ou en JPEG avec une qualité élevée. Pour imprimer une affiche, préférez une grande taille ou le PDF.</p>
<h2>Retrouver et reprendre son collage</h2>
<p>Un collage libre se peaufine rarement en une fois. Vos créations restent dans l’onglet Projets, où vous pouvez les rechercher et les trier par date, par nom ou par favoris. Revenez-y le lendemain avec un œil neuf : c’est souvent là qu’on repère le sticker de trop ou le titre mal aligné.</p>""",
     faq=[("Combien de photos peut-on mettre en mode Libre ?", "Autant que vous voulez, chacune sur son calque. Pour garder une composition lisible, mieux vaut toutefois se limiter à quelques photos fortes."),
          ("Peut-on aligner les éléments précisément ?", "Oui. Des repères d’alignement apparaissent et les éléments s’aimantent aux bords et au centre quand vous les déplacez."),
          ("Faut-il Pro pour le mode Libre ?", "Le mode Libre fait partie de l’appli gratuite. Pro débloque notamment tous les modèles et les polices, filtres et stickers premium.")],
     related=["scrapbook-collage", "photo-grid", "collage-design-tips"]),

dict(key="smart-collage", kind="k1", lang="fr", path="/fr/collages/smart-collage/",
     title="Smart Collage : des mises en page classées selon vos photos",
     desc="Smart Collage analyse vos photos sur l’appareil et classe des designs en onze styles : Minimal, Éditorial, Magazine, Cinéma, Polaroid. Mode d’emploi complet.",
     h1="Smart Collage : laisser l’appli proposer la mise en page",
     intro="Vous avez les photos, mais pas l’envie de tester vingt mises en page ? Smart Collage les analyse et vous propose des designs classés selon leur pertinence.",
     img="smart",
     body="""<h2>Comment fonctionne Smart Collage</h2>
<p>Smart Collage part d’un constat simple : une mise en page réussie dépend des photos que l’on y met. Un portrait serré ne se place pas comme un paysage, une photo floue ne doit pas occuper la plus grande case. L’appli mesure donc, directement sur votre appareil, les visages, les sujets, la netteté, l’orientation et les couleurs de chaque image.</p>
<p>À partir de ces mesures, elle classe des designs dans onze styles, parmi lesquels Minimal, Éditorial, Magazine, Cinéma et Polaroid, mais aussi Mode et Luxe. Les designs sont classés selon leur adéquation à vos photos : le premier est celui qui s’adapte le mieux à votre sélection, et il suffit d’en toucher un pour le modifier.</p>
<h2>Les styles en bref</h2>
<div class="table-scroll"><table>
<tr><th>Style</th><th>Rendu</th><th>Idéal pour</th></tr>
<tr><td>Minimal</td><td>Beaucoup de blanc, peu d’éléments</td><td>Photos fortes, intérieurs, produits</td></tr>
<tr><td>Éditorial</td><td>Mise en page de revue, typographie soignée</td><td>Portraits, mode, voyages</td></tr>
<tr><td>Magazine</td><td>Couverture et pages de magazine</td><td>Anniversaires, récapitulatifs</td></tr>
<tr><td>Cinéma</td><td>Format large, ambiance de film</td><td>Paysages, soirées, road trips</td></tr>
<tr><td>Polaroid</td><td>Tirages instantanés avec cadre blanc</td><td>Souvenirs entre amis, famille</td></tr>
</table></div>
<h2>Bien choisir ses photos</h2>
<ol class="checks">
<li><b>Des photos nettes.</b> L’analyse de netteté écarte les images floues des cases importantes, mais elle ne peut pas les rendre nettes.</li>
<li><b>Des visages visibles.</b> La détection des visages aide à éviter qu’une tête soit coupée par un bord.</li>
<li><b>Une sélection variée.</b> Mélangez verticales et horizontales pour que l’appli ait plus de mises en page possibles.</li>
<li><b>Une palette proche.</b> Les couleurs mesurées aident à proposer un ensemble harmonieux.</li>
</ol>
<h2>Créer un Smart Collage</h2>
<ol>
<li>Sur l’écran d’accueil, touchez <b>Essayer</b> dans l’encart <b>Collage intelligent</b>, ou touchez le bouton <b>+</b>, puis <b>Collage intelligent</b> en haut de la fenêtre <b>Créer</b>.</li>
<li>Sélectionnez vos photos.</li>
<li>Parcourez les designs classés : la carte en tête porte la mention <b>Meilleure correspondance</b>.</li>
<li>Touchez <b>Aléatoire</b> pour obtenir de nouvelles variantes si rien ne vous convient.</li>
<li>Touchez <b>Utiliser le meilleur</b> ou un design précis pour l’ouvrir dans l’éditeur.</li>
<li>Ajustez ensuite librement : échange des photos, filtres, texte, bordures.</li>
<li>Touchez <b>Exporter</b>.</li>
</ol>
<h2>Smart Collage et confidentialité</h2>
<p>Toute l’analyse se fait sur le téléphone : vos photos ne sont pas envoyées en ligne, et l’appli fonctionne sans compte, sans publicité et sans pistage. Smart Collage fait partie de Collage Builder Pro, l’abonnement facultatif de l’appli.</p>
<h2>Quand garder la main</h2>
<p>Smart Collage est un excellent point de départ, pas une contrainte. Si vous tenez à ce qu’une photo précise soit la plus grande, ouvrez le design proposé et échangez les photos d’un appui long. Et si vous voulez une composition très personnelle, passez plutôt par le mode Libre.</p>
<h2>Exporter le résultat</h2>
<p>Une fois le design ajusté, touchez Exporter. Choisissez JPEG pour partager, PNG si le design contient beaucoup de texte fin, ou PDF pour imprimer. La taille Standard en 1080×1350 convient à un fil Instagram ; pour un tirage, montez en taille. Les exports au-delà de 2160 px font partie de Pro.</p>""",
     faq=[("Smart Collage envoie-t-il mes photos sur un serveur ?", "Non. Les visages, sujets, netteté, orientation et couleurs sont mesurés sur votre appareil. Les photos ne quittent le téléphone que si vous exportez, partagez ou imprimez."),
          ("Que fait le bouton Aléatoire ?", "Il génère de nouvelles variantes de designs à partir des mêmes photos, pour explorer d’autres propositions."),
          ("Peut-on modifier un design proposé ?", "Oui. Touchez un design ou Utiliser le meilleur pour l’ouvrir dans l’éditeur, puis changez photos, filtres, texte ou bordures.")],
     related=["magazine-collage", "photo-grid", "choosing-photos-for-a-collage"]),

dict(key="instagram-carousel", kind="k1", lang="fr", path="/fr/collages/carrousel-instagram/",
     title="Carrousel Instagram sans raccord : créer un panorama qui défile",
     desc="Créez un carrousel Instagram continu dont les diapositives se raccordent au défilement : format 4:5, lignes de coupe, nombre de slides et étapes dans l’appli.",
     h1="Créer un carrousel Instagram sans raccord",
     intro="Un carrousel continu transforme une publication en panorama que l’on fait glisser du doigt. Le secret tient en deux mots : tailles identiques et coupes bien placées.",
     img="cinematic",
     body="""<h2>Qu’est-ce qu’un carrousel continu ?</h2>
<p>Une publication carrousel regroupe plusieurs images que l’on fait défiler. Dans un carrousel continu, ces images sont les morceaux d’un même grand visuel : une photo, un texte ou un sticker peut commencer sur une diapositive et se terminer sur la suivante. Au défilement, les bords se rejoignent exactement et l’ensemble donne une impression de mouvement très engageante.</p>
<p>Le mode <b>Carrousel</b> de Collage Builder crée ce type de design et l’exporte en diapositives séparées, prêtes à publier dans l’ordre.</p>
<h2>Bien choisir le format</h2>
<div class="table-scroll"><table>
<tr><th>Format</th><th>Taille d’une diapositive</th><th>Remarque</th></tr>
<tr><td>Portrait 4:5</td><td>1080×1350</td><td>Occupe le plus de place dans le fil</td></tr>
<tr><td>Carré 1:1</td><td>1080×1080</td><td>Le choix le plus simple</td></tr>
</table></div>
<p>Ces recommandations peuvent changer : vérifiez sur la plateforme avant de publier. Toutes les diapositives d’un carrousel doivent avoir le même format.</p>
<h2>Combien de diapositives ?</h2>
<ul>
<li><b>2 à 3</b> pour une photo paysage ou une bannière.</li>
<li><b>4 à 6</b> pour un panorama très large ou une histoire en plusieurs étapes.</li>
<li><b>Plus</b> uniquement si chaque diapositive apporte quelque chose : un carrousel trop long perd l’attention.</li>
</ul>
<h2>Les règles d’or du carrousel continu</h2>
<ol class="checks">
<li><b>Aucun visage sur une coupe.</b> Les lignes entre les diapositives ne doivent jamais traverser un visage ni un mot.</li>
<li><b>Un élément qui « appelle » la suite.</b> Une photo qui déborde sur la diapositive suivante incite à faire défiler.</li>
<li><b>Une première diapositive forte.</b> C’est elle qui s’affiche dans le fil : soignez le titre ou la photo principale.</li>
<li><b>Un fil conducteur visuel.</b> Une couleur de fond, une ligne ou une forme continue relie les diapositives.</li>
<li><b>Une fin claire.</b> La dernière diapositive conclut : une photo de groupe, un message, un récapitulatif.</li>
</ol>
<h2>Créer un carrousel dans l’appli</h2>
<ol>
<li>Touchez le bouton <b>+</b>, puis <b>Carrousel</b> dans la fenêtre <b>Créer</b>.</li>
<li>Réglez le nombre de <b>Diapositives</b> et le format.</li>
<li>Ajoutez vos photos et placez-les, y compris à cheval sur deux diapositives.</li>
<li>Ajoutez texte, stickers et formes pour guider le regard.</li>
<li>Vérifiez qu’aucun visage ni texte ne tombe sur une ligne de coupe.</li>
<li>Touchez <b>Exporter</b> : les diapositives sont enregistrées séparément, dans l’ordre.</li>
</ol>
<p>L’export de carrousels fait partie de Pro, l’abonnement facultatif. Pour découper simplement une seule image large, le découpeur de carrousel gratuit de ce site fonctionne aussi dans le navigateur.</p>
<h2>Publier sans erreur</h2>
<p>Importez les diapositives dans l’ordre, la première en tête. Vérifiez l’aperçu avant de publier : si une image a été recadrée automatiquement, c’est souvent qu’elle n’avait pas le même format que les autres.</p>
<h2>Idées de carrousels continus</h2>
<p>Le format se prête à beaucoup de sujets : un road trip raconté étape par étape, un avant/après qui se révèle en glissant, la présentation d’un produit sous plusieurs angles, ou un récapitulatif de l’année mois par mois. Dans tous les cas, gardez un même fond et une même typographie d’une diapositive à l’autre.</p>""",
     faq=[("Pourquoi mes diapositives ne se raccordent-elles pas ?", "Le plus souvent, les diapositives n’ont pas toutes le même format, ou la plateforme a recadré l’une d’elles. Exportez-les toutes dans un format identique, par exemple 4:5."),
          ("Faut-il Pro pour exporter un carrousel ?", "Oui, l’export de carrousels fait partie de Collage Builder Pro, l’abonnement facultatif de l’appli."),
          ("Quel format choisir pour un carrousel ?", "Le portrait 4:5 (1080×1350) occupe le plus de place dans le fil ; le carré 1:1 (1080×1080) est plus simple. Ces recommandations peuvent évoluer.")],
     related=["collage-sizes-for-social-media", "photo-stitching", "year-in-review"]),

dict(key="before-and-after", kind="k1", lang="fr", path="/fr/collages/avant-apres/",
     title="Photo avant/après : créer une comparaison côte à côte",
     desc="Créez une photo avant/après sur Android : côte à côte, superposée ou en diagonale, avec poignée de comparaison. Cadrage, lumière et export pour un résultat net.",
     h1="Réussir une photo avant/après",
     intro="Rénovation, coiffure, jardin, retouche : une comparaison avant/après montre en un coup d’œil le chemin parcouru. Encore faut-il que les deux photos soient vraiment comparables.",
     img="before-after",
     body="""<h2>Pourquoi l’avant/après fonctionne si bien</h2>
<p>Notre cerveau adore les différences. Placer deux images du même sujet l’une à côté de l’autre rend un changement immédiatement lisible, sans explication. C’est pour cela que les comparaisons avant/après sont si présentes chez les artisans, les coiffeurs, les jardiniers, les passionnés de déco ou de sport, mais aussi pour montrer l’effet d’une retouche photo.</p>
<p>Collage Builder propose un mode <b>Avant et après</b> dédié, avec les étiquettes <b>Avant</b> et <b>Après</b>, une poignée à faire glisser et trois dispositions : <b>Côte à côte</b>, <b>Empilé</b> et <b>Diagonale</b>.</p>
<h2>Les trois dispositions</h2>
<div class="table-scroll"><table>
<tr><th>Disposition</th><th>Rendu</th><th>Quand l’utiliser</th></tr>
<tr><td>Côte à côte</td><td>Les deux photos côte à côte</td><td>Photos verticales, portraits, coiffures</td></tr>
<tr><td>Empilé</td><td>Une photo au-dessus de l’autre</td><td>Photos horizontales, pièces, façades, paysages</td></tr>
<tr><td>Diagonale</td><td>Séparation en biais</td><td>Rendu plus dynamique, retouches, produits</td></tr>
</table></div>
<h2>Prendre des photos vraiment comparables</h2>
<ol class="checks">
<li><b>Le même point de vue.</b> Placez-vous exactement au même endroit, à la même hauteur. Un repère au sol aide beaucoup.</li>
<li><b>Le même cadrage.</b> Même focale, même distance : n’utilisez pas le zoom sur une photo et pas sur l’autre.</li>
<li><b>Une lumière proche.</b> Idéalement à la même heure, sinon l’« après » paraît meilleur juste grâce au soleil, ce qui fausse la comparaison.</li>
<li><b>Un sujet bien centré.</b> Pour une coiffure ou un visage, gardez la même pose et la même expression.</li>
<li><b>Pas de filtre sur une seule photo.</b> Si vous retouchez, retouchez les deux de la même façon, sauf si c’est justement la retouche que vous montrez.</li>
</ol>
<h2>Créer un avant/après dans l’appli</h2>
<ol>
<li>Touchez le bouton <b>+</b>, puis <b>Avant et après</b> dans la fenêtre <b>Créer</b>, et sélectionnez vos deux photos.</li>
<li>Choisissez <b>Côte à côte</b>, <b>Empilé</b> ou <b>Diagonale</b>.</li>
<li>Si les photos sont inversées, touchez <b>Inverser l’ordre</b>.</li>
<li>Faites glisser la poignée pour comparer les deux photos.</li>
<li>Pour aller plus loin (texte, recadrage, filtres), touchez <b>Ouvrir dans l’éditeur</b>.</li>
<li>Touchez <b>Exporter</b>.</li>
</ol>
<h2>Idées d’avant/après</h2>
<ul>
<li><b>Travaux et déco</b> : une cuisine rénovée, un mur repeint, un meuble relooké.</li>
<li><b>Jardin</b> : une parcelle en friche puis en fleurs, le même arbre au fil des saisons.</li>
<li><b>Beauté</b> : coupe, couleur, maquillage, avec l’accord de la personne photographiée.</li>
<li><b>Retouche photo</b> : montrer l’effet d’un réglage d’exposition ou d’un filtre.</li>
<li><b>Ménage et rangement</b> : un placard ou un garage avant et après tri.</li>
</ul>
<h2>Format et export</h2>
<p>Pour un fil Instagram, la disposition Empilé en portrait 4:5 (1080×1350) occupe bien l’écran  ; la disposition Côte à côte fonctionne bien en carré 1:1. Ces formats peuvent changer : vérifiez sur la plateforme. Pour une comparaison de retouche où les détails comptent, exportez en PNG ou en JPEG avec une qualité élevée, afin de ne pas ajouter d’artefacts de compression qui brouilleraient la différence.</p>
<h2>Honnêteté avant tout</h2>
<p>Un avant/après n’a de valeur que s’il est sincère. Évitez de flatter l’« après » avec une meilleure lumière ou un filtre caché : votre public s’en rend souvent compte, et la comparaison perd tout son intérêt.</p>""",
     faq=[("Peut-on inverser l’avant et l’après ?", "Oui, touchez Inverser l’ordre pour échanger les deux photos sans les réimporter."),
          ("Quelle disposition choisir ?", "Côte à côte pour des photos verticales, Empilé pour des photos horizontales, Diagonale pour un rendu plus dynamique."),
          ("Peut-on ajouter du texte sur un avant/après ?", "Oui. Touchez Ouvrir dans l’éditeur pour ajouter du texte, des stickers, des filtres ou recadrer les photos.")],
     related=["photo-stitching", "instagram-carousel", "collage-design-tips"]),

dict(key="moodboard", kind="k1", lang="fr", path="/fr/collages/moodboard/",
     title="Moodboard photo : créer une planche d’inspiration sur Android",
     desc="Créez un moodboard photo sur Android avec palette : choisir les images, composer la planche et l’exporter pour un projet déco, mode, mariage ou marque.",
     h1="Créer un moodboard avec vos photos",
     intro="Un moodboard rassemble images, couleurs et textures pour fixer une ambiance avant de se lancer. C’est l’outil préféré des décorateurs, des futurs mariés et des créateurs.",
     img="white-room",
     body="""<h2>À quoi sert un moodboard</h2>
<p>Une planche d’inspiration, ou moodboard, n’est pas un simple collage de jolies photos. Elle sert à définir une direction : une ambiance pour refaire un salon, le style d’un mariage, l’univers visuel d’une petite marque, une garde-robe de saison. En réunissant images, matières et couleurs sur une seule page, on voit tout de suite si l’ensemble est cohérent, et on peut le partager avec un artisan, un photographe ou un client.</p>
<p>Collage Builder propose un mode <b>Moodboard</b> qui associe vos photos à une palette tirée de vos images : les couleurs dominantes accompagnent les photos pour fixer la direction choisie.</p>
<h2>Que mettre sur un moodboard</h2>
<ul>
<li><b>Une image d’ambiance</b> qui résume l’intention : la pièce, la tenue ou le lieu idéal.</li>
<li><b>Des détails et des matières</b> : bois, lin, céramique, métal, végétal.</li>
<li><b>Des couleurs</b> : la palette, en pastilles ou en aplats.</li>
<li><b>Quelques mots-clés</b> : « lumineux », « brut », « bohème », « minimal ».</li>
<li><b>Vos propres photos</b> : un échantillon de tissu, un coin de mur, un objet chiné.</li>
</ul>
<p>Utilisez des photos que vous avez prises vous-même ou que vous avez le droit d’utiliser, surtout si la planche est publiée ou partagée avec un client.</p>
<h2>Composer une planche cohérente</h2>
<ol class="checks">
<li><b>Fixez une palette de trois à cinq couleurs.</b> Une dominante, une secondaire, un ou deux accents.</li>
<li><b>Écartez les images hors sujet.</b> Une belle photo qui ne colle pas à l’ambiance brouille le message.</li>
<li><b>Variez les échelles.</b> Une grande image d’ambiance, des moyennes pour les objets, des petites pour les textures.</li>
<li><b>Laissez de l’air.</b> Un fond blanc ou crème et des espacements réguliers donnent un rendu professionnel.</li>
<li><b>Ajoutez un titre court.</b> Le nom du projet suffit.</li>
</ol>
<h2>Créer un moodboard dans l’appli</h2>
<ol>
<li>Touchez le bouton <b>+</b>, puis <b>Moodboard</b> dans la fenêtre <b>Créer</b>. Vous pouvez aussi chercher dans <b>Modèles</b> une mise en page sobre, par exemple avec les styles <b>Minimal</b> ou <b>Éditorial</b>.</li>
<li>Ajoutez vos photos : l’appli affiche la <b>Palette tirée de vos photos</b>.</li>
<li>Recadrez et zoomez dans chaque case pour montrer le bon détail.</li>
<li>Pour une composition plus libre, passez par le mode <b>Libre</b> : calques, formes et texte.</li>
<li>Uniformisez les images avec <b>Filtres</b> à faible intensité si les lumières diffèrent trop.</li>
<li>Touchez <b>Exporter</b>.</li>
</ol>
<h2>Exemples de moodboards</h2>
<div class="table-scroll"><table>
<tr><th>Projet</th><th>Images clés</th><th>Palette type</th></tr>
<tr><td>Salon scandinave</td><td>Bois clair, lin, plantes</td><td>Blanc, beige, vert sauge</td></tr>
<tr><td>Mariage champêtre</td><td>Fleurs séchées, table, lieu</td><td>Crème, terracotta, olive</td></tr>
<tr><td>Garde-robe d’automne</td><td>Maille, cuir, chaussures</td><td>Camel, bordeaux, gris</td></tr>
<tr><td>Identité de marque</td><td>Produit, packaging, typographie</td><td>Deux couleurs de marque et un neutre</td></tr>
</table></div>
<h2>Partager et imprimer</h2>
<p>Pour un échange par message, un JPEG suffit. Pour une présentation à un client ou un artisan, le PDF garde une mise en page propre et s’imprime facilement. Si la planche doit être affichée au mur de l’atelier, exportez en grande taille et visez 300 DPI pour le format de tirage choisi.</p>
<h2>Faire évoluer la planche</h2>
<p>Un moodboard n’est jamais figé. Au fil du projet, remplacez les images d’inspiration par vos propres photos : l’échantillon de peinture retenu, le tissu commandé, la pièce en cours de travaux. La planche finit par documenter le projet réel, et vous pouvez la reprendre à tout moment depuis Projets.</p>""",
     faq=[("Quelle différence entre un moodboard et un collage ?", "Un collage raconte un souvenir ; un moodboard définit une direction visuelle pour un projet, avec une palette, des matières et des images d’inspiration."),
          ("Combien d’images mettre sur un moodboard ?", "Entre six et quinze images suffisent généralement. Au-delà, la planche perd en clarté."),
          ("Peut-on utiliser des images trouvées en ligne ?", "Pour un usage strictement personnel, c’est courant, mais pour publier ou présenter à un client, utilisez vos propres photos ou des images que vous avez le droit d’utiliser.")],
     related=["wedding-collage", "magazine-collage", "collage-design-tips"]),

dict(key="photo-stitching", kind="k1", lang="fr", path="/fr/collages/assembler-photos/",
     title="Assembler des photos : coller plusieurs images bout à bout",
     desc="Assemblez plusieurs photos en une seule image, verticalement ou horizontalement : captures d’écran, étapes, panoramas. Conseils de largeur, d’ordre et d’export.",
     h1="Assembler des photos en une seule image",
     intro="Coller des photos bout à bout, sans case ni fioriture, c’est parfois exactement ce qu’il faut. Captures d’écran, étapes d’une recette, panoramas : voici comment bien faire.",
     img="editor",
     body="""<h2>Qu’est-ce que l’assemblage de photos ?</h2>
<p>Assembler des photos, c’est les placer les unes à la suite des autres pour former une seule image longue, verticale ou horizontale. Contrairement à une grille, il n’y a pas de mise en page complexe : l’ordre et l’alignement font tout. Le résultat se lit comme une bande dessinée ou un défilement.</p>
<p>Collage Builder propose un mode <b>Assemblage</b> qui réunit vos photos en une seule longue image, verticale ou horizontale, à côté des grilles, des carrousels et des modèles.</p>
<h2>Les usages les plus courants</h2>
<ul>
<li><b>Captures d’écran</b> : une conversation longue, un itinéraire, un tutoriel en plusieurs écrans.</li>
<li><b>Étapes</b> : une recette, un bricolage, un maquillage, montrés dans l’ordre.</li>
<li><b>Panorama maison</b> : plusieurs photos prises côte à côte d’un même paysage.</li>
<li><b>Évolution</b> : la même plante, le même chantier ou le même enfant à différentes dates.</li>
</ul>
<h2>Vertical ou horizontal ?</h2>
<div class="table-scroll"><table>
<tr><th>Sens</th><th>Idéal pour</th><th>À savoir</th></tr>
<tr><td>Vertical</td><td>Captures d’écran, étapes, recettes</td><td>Se lit naturellement sur téléphone en faisant défiler</td></tr>
<tr><td>Horizontal</td><td>Paysages, évolution dans le temps</td><td>Devient vite très large : limitez le nombre de photos</td></tr>
</table></div>
<h2>Les clés d’un assemblage propre</h2>
<ol class="checks">
<li><b>Une largeur commune.</b> En vertical, toutes les photos doivent avoir la même largeur pour éviter les marges irrégulières.</li>
<li><b>Un ordre logique.</b> Chronologique pour une évolution, étape par étape pour un tutoriel.</li>
<li><b>Des coupes propres.</b> Pour des captures d’écran, recadrez les barres d’état et les zones répétées.</li>
<li><b>Un espacement discret ou nul.</b> Sans espace pour un panorama, un fin séparateur pour des étapes distinctes.</li>
<li><b>Une retouche homogène.</b> Si les photos viennent de moments différents, harmonisez exposition et chaleur.</li>
</ol>
<h2>Assembler des photos dans l’appli</h2>
<ol>
<li>Touchez le bouton <b>+</b>, puis <b>Assemblage</b> dans la fenêtre <b>Créer</b>, et choisissez <b>Vertical</b> ou <b>Horizontal</b>.</li>
<li>Sélectionnez vos photos dans l’ordre voulu.</li>
<li>Réorganisez-les d’un appui long si besoin.</li>
<li>Utilisez <b>Rogner</b> pour retirer les parties inutiles, notamment sur les captures d’écran.</li>
<li>Harmonisez avec <b>Ajuster</b> : exposition, contraste, chaleur.</li>
<li>Touchez <b>Exporter</b>.</li>
</ol>
<h2>Export : attention aux images très longues</h2>
<p>Une image assemblée peut être très haute ou très large. Certaines plateformes la recadrent ou la réduisent fortement, ce qui rend le texte illisible. Pour un fil social, mieux vaut parfois découper l’assemblage en carrousel. Pour garder des captures d’écran nettes, préférez le PNG, qui conserve le texte sans flou. Pour un tutoriel destiné à l’impression ou au partage par message, le PDF est une bonne option.</p>
<h2>Et la confidentialité ?</h2>
<p>Les captures d’écran contiennent souvent des noms, numéros ou messages privés. Recadrez ou masquez ce qui ne doit pas être partagé avant d’exporter. L’appli traite tout sur votre appareil, mais l’image exportée, elle, sera vue par ceux à qui vous l’envoyez.</p>
<h2>Petites astuces</h2>
<p>Pour un panorama maison, prenez vos photos en gardant le téléphone à la même hauteur et en faisant chevaucher chaque image d’environ un tiers avec la précédente : les raccords seront plus faciles à aligner. Pour une recette, numérotez les étapes avec un petit texte dans un coin de chaque photo.</p>""",
     faq=[("Comment assembler des captures d’écran sans marges ?", "Donnez-leur la même largeur, recadrez les barres d’état avec Rogner et mettez l’espacement à zéro avant d’exporter."),
          ("Quel format d’export pour des captures d’écran ?", "Le PNG garde le texte net, sans artefacts de compression. Le JPEG suffit pour des photos."),
          ("Mon image assemblée est recadrée sur les réseaux, que faire ?", "Les images très longues sont souvent réduites ou recadrées. Découpez l’assemblage en plusieurs diapositives de carrousel au même format.")],
     related=["instagram-carousel", "before-and-after", "photo-grid"]),

dict(key="scrapbook-collage", kind="k1", lang="fr", path="/fr/collages/collage-scrapbooking/",
     title="Collage scrapbooking : un carnet de souvenirs sur Android",
     desc="Créez un collage façon scrapbooking sur Android : fonds papier, photos encadrées, stickers, texte manuscrit. Idées de pages, composition et impression réussie.",
     h1="Le collage façon scrapbooking",
     intro="Le scrapbooking numérique garde le charme des pages de carnet, sans colle ni ciseaux. Fonds papier, photos inclinées et petits mots : voici comment composer une page vivante.",
     img="still-trio",
     body="""<h2>L’esprit scrapbooking</h2>
<p>Le scrapbooking, c’est l’art de raconter des souvenirs en page : des photos, mais aussi des dates, des tickets, des petites notes et des décorations. En version numérique, on retrouve cette chaleur avec des fonds papier, des photos bordées de blanc, des ombres douces qui imitent le relief, des stickers et des textes au ton personnel.</p>
<p>Collage Builder propose des modes <b>Scrapbook</b>, <b>Magazine</b> et <b>Souvenirs</b>, et son mode <b>Libre</b> offre tout ce qu’il faut pour composer une page sur mesure.</p>
<h2>Les ingrédients d’une belle page</h2>
<ul>
<li><b>Un fond papier</b> : kraft, papier crème, quadrillé ou légèrement texturé.</li>
<li><b>Des photos « tirages »</b> : bordure blanche, légère inclinaison, ombre douce.</li>
<li><b>Du texte</b> : un titre, une date, une phrase entendue ce jour-là.</li>
<li><b>Des stickers et formes</b> : étoiles, cœurs, flèches, étiquettes, en petite quantité.</li>
<li><b>Une histoire</b> : une journée, un voyage, une saison, un an de bébé.</li>
</ul>
<h2>Composer sans faire fouillis</h2>
<ol class="checks">
<li><b>Choisissez une photo héros.</b> Plus grande, au centre ou légèrement décalée.</li>
<li><b>Inclinez peu.</b> Quelques degrés suffisent ; tout incliner donne le tournis.</li>
<li><b>Superposez avec intention.</b> Un coin qui chevauche une autre photo crée de la profondeur ; une photo à moitié cachée frustre.</li>
<li><b>Regroupez les décorations.</b> Trois stickers ensemble près d’un coin valent mieux que dix dispersés.</li>
<li><b>Restez dans une palette.</b> Reprenez les couleurs des photos pour le fond et les stickers.</li>
</ol>
<h2>Idées de pages</h2>
<div class="table-scroll"><table>
<tr><th>Thème</th><th>Photos</th><th>Petits plus</th></tr>
<tr><td>Vacances d’été</td><td>Plage, repas, paysages</td><td>Nom du lieu, dates, carte stylisée</td></tr>
<tr><td>Premier jour d’école</td><td>Portrait, cartable, sortie</td><td>Âge, classe, une phrase de l’enfant</td></tr>
<tr><td>Week-end entre amis</td><td>Groupe, détails, instants drôles</td><td>Citation, stickers</td></tr>
<tr><td>Noël en famille</td><td>Table, sapin, cadeaux</td><td>Liste des invités, menu</td></tr>
</table></div>
<h2>Créer une page scrapbook dans l’appli</h2>
<ol>
<li>Touchez le bouton <b>+</b>, puis <b>Scrapbook</b> dans la fenêtre <b>Créer</b>, ou choisissez <b>Libre</b> pour partir de zéro.</li>
<li>Choisissez un fond papier.</li>
<li>Ajoutez vos photos, appliquez une <b>Bordure</b> blanche et une <b>Ombre</b> douce.</li>
<li>Inclinez légèrement certaines photos et alignez les autres grâce aux repères.</li>
<li>Ajoutez un titre et quelques textes avec une police manuscrite ou élégante.</li>
<li>Terminez par quelques stickers, puis touchez <b>Exporter</b>.</li>
</ol>
<h2>Imprimer ses pages</h2>
<p>Le scrapbooking numérique prend tout son sens une fois imprimé. Exportez chaque page en grande taille ou en PDF, au format de votre album : un format carré pour un album photo carré, un A4 pour un classeur. Visez 300 DPI, soit 2480×3508 px pour un A4. Gardez une marge autour du texte pour qu’il ne soit pas rogné à l’impression.</p>
<p>Vos pages restent dans Projets : pratique pour garder le même style d’une page à l’autre et compléter l’album au fil des mois.</p>
<h2>Une histoire, pas un inventaire</h2>
<p>La meilleure page de scrapbooking n’est pas celle qui contient le plus de photos, mais celle qui raconte quelque chose. Avant de commencer, résumez la page en une phrase : « le jour où il a nagé seul », « notre dernier été dans cette maison ». Gardez seulement les photos qui servent cette phrase.</p>""",
     faq=[("Peut-on imiter le relief d’un vrai scrapbook ?", "Oui, en ajoutant une ombre douce et une bordure blanche aux photos et en choisissant un fond papier texturé."),
          ("Quel format pour imprimer un album scrapbook ?", "Exportez au format de votre album, en grande taille ou en PDF, en visant 300 DPI. Pour un A4, cela correspond à 2480×3508 px."),
          ("Combien de photos par page ?", "Trois à six photos par page laissent assez de place pour le texte et les décorations.")],
     related=["freestyle-collage", "baby-month-by-month", "print-a-photo-collage"]),

dict(key="magazine-collage", kind="k1", lang="fr", path="/fr/collages/collage-magazine/",
     title="Collage magazine : une couverture et des pages de revue",
     desc="Créez un collage façon magazine sur Android : couverture, titre, typographie et styles Éditorial, Magazine et Mode. Choix des photos et export soigné.",
     h1="Le collage façon magazine",
     intro="Une photo pleine page, un grand titre, quelques accroches : le style magazine donne un air professionnel à vos photos. Idéal pour un anniversaire, une rétrospective ou un portrait.",
     img="magazine",
     body="""<h2>Les codes d’une page de magazine</h2>
<p>Une couverture de magazine repose sur quelques règles simples : une photo forte qui occupe toute la page, un titre en haut en grandes lettres, des accroches courtes sur les côtés et beaucoup de soin dans la typographie. Les pages intérieures, elles, alternent grandes images, colonnes de texte et petites photos de détail. Appliqués à vos photos, ces codes transforment un simple portrait en objet de fierté.</p>
<p>Collage Builder propose un mode <b>Magazine</b>, avec couvertures et doubles pages éditoriales, ainsi que les styles <b>Magazine</b>, <b>Éditorial</b>, <b>Mode</b> et <b>Luxe</b> dans Smart Collage et les modèles.</p>
<h2>Quel style choisir</h2>
<div class="table-scroll"><table>
<tr><th>Style</th><th>Ambiance</th><th>Pour</th></tr>
<tr><td>Magazine</td><td>Couverture grand public, titre fort</td><td>Anniversaires, cadeaux, humour</td></tr>
<tr><td>Éditorial</td><td>Revue élégante, mise en page aérée</td><td>Portraits, voyages, récits</td></tr>
<tr><td>Mode</td><td>Magazine de mode, cadrages audacieux</td><td>Tenues, looks, shootings</td></tr>
<tr><td>Luxe</td><td>Sobre et raffiné</td><td>Mariages, produits, intérieurs</td></tr>
</table></div>
<h2>Les photos qui fonctionnent</h2>
<ol class="checks">
<li><b>Une photo de couverture verticale.</b> Un portrait net, avec de l’espace en haut pour le titre.</li>
<li><b>Un fond simple.</b> Le texte doit rester lisible : ciel, mur uni, flou d’arrière-plan.</li>
<li><b>Un regard vers l’objectif.</b> Comme sur les vraies couvertures, il accroche immédiatement.</li>
<li><b>Des photos de détail.</b> Pour les pages intérieures : mains, objets, lieux.</li>
</ol>
<h2>Écrire comme un magazine</h2>
<p>Le texte fait la moitié du charme. Donnez un nom à votre magazine, souvent le prénom de la personne fêtée ou un jeu de mots. Ajoutez trois ou quatre accroches courtes et drôles : « Spécial 40 ans », « Ses meilleures recettes enfin dévoilées », « L’interview exclusive ». Ajoutez une date ou un numéro, et le tour est joué.</p>
<ul>
<li>Un titre en capitales, très grand.</li>
<li>Des accroches de cinq à huit mots.</li>
<li>Deux polices au maximum, dont une très lisible.</li>
<li>Une couleur d’accent reprise de la photo.</li>
</ul>
<h2>Créer un collage magazine dans l’appli</h2>
<ol>
<li>Touchez le bouton <b>+</b>, puis <b>Magazine</b> dans la fenêtre <b>Créer</b>. Vous pouvez aussi ouvrir <b>Modèles</b> et filtrer par style, par exemple <b>Éditorial</b> ou <b>Luxe</b>, ou laisser Smart Collage proposer des designs Magazine et Mode.</li>
<li>Choisissez la taille : 4:5 pour un fil, 2:3 pour un tirage ou une épingle.</li>
<li>Placez votre photo de couverture et recadrez-la pour laisser de l’espace au titre.</li>
<li>Modifiez le titre et les accroches ; ajustez couleur et taille du texte.</li>
<li>Appliquez un filtre discret, par exemple <b>Mono</b> pour un rendu noir et blanc chic.</li>
<li>Touchez <b>Exporter</b>.</li>
</ol>
<h2>Export et impression</h2>
<p>Un magazine-cadeau mérite d’être imprimé. Exportez en grande taille ou en PDF et visez 300 DPI : 2480×3508 px pour un A4. Pour un partage en ligne, le portrait 4:5 en 1080×1350 convient au fil Instagram ; ce format recommandé peut changer, vérifiez sur la plateforme. Si votre couverture contient beaucoup de texte fin, le PNG garde les lettres bien nettes.</p>
<h2>Aller plus loin : un vrai petit magazine</h2>
<p>Pourquoi s’arrêter à la couverture ? Créez trois ou quatre pages dans le même style : un sommaire, une double page de photos, une « interview » avec les mots de proches. Exportez chaque page en PDF et faites-les imprimer ensemble : vous obtenez un cadeau unique pour un anniversaire ou un départ à la retraite.</p>""",
     faq=[("Quelle photo choisir pour une couverture ?", "Un portrait vertical net, avec un fond simple et de l’espace en haut de l’image pour le titre."),
          ("Peut-on changer le texte d’un modèle magazine ?", "Oui. Le titre et les accroches se modifient dans l’éditeur, comme la police, la taille et la couleur."),
          ("Quel format pour imprimer une couverture ?", "Un PDF ou une grande taille d’export, en visant 300 DPI, par exemple 2480×3508 px pour un A4.")],
     related=["smart-collage", "birthday-collage", "print-a-photo-collage"]),

dict(key="year-in-review", kind="k1", lang="fr", path="/fr/collages/retrospective-annee/",
     title="Rétrospective de l’année en photos : Mon année en neuf et plus",
     desc="Faites la rétrospective de votre année en photos : Mon année en neuf, Mois par mois ou Rétro anniversaire. Comment trier et composer votre bilan annuel.",
     h1="Votre année en photos",
     intro="En décembre, la pellicule du téléphone déborde de souvenirs. Une rétrospective en collage permet d’en garder l’essentiel, en neuf photos ou en douze mois.",
     img="project",
     body="""<h2>Pourquoi faire une rétrospective en collage</h2>
<p>Faire le bilan de l’année en images, c’est à la fois un joli rituel et un excellent moyen de trier ses photos. On redécouvre des moments oubliés, on mesure le chemin parcouru, et on obtient une image à partager ou à imprimer pour la famille. Le format s’est imposé sur les réseaux sociaux en fin d’année, mais il fonctionne tout aussi bien pour un anniversaire ou une rentrée.</p>
<p>Collage Builder propose une section <b>Rétrospective</b> avec trois formules : <b>Mon année en neuf</b>, <b>Mois par mois</b> et <b>Rétro anniversaire</b>. Vous choisissez des photos de l’année, et la meilleure de chaque mois est sélectionnée directement sur votre appareil.</p>
<h2>Trois formules</h2>
<div class="table-scroll"><table>
<tr><th>Formule</th><th>Photos</th><th>Idéal pour</th></tr>
<tr><td>Mon année en neuf</td><td>9</td><td>Un best-of percutant, en grille carrée</td></tr>
<tr><td>Mois par mois</td><td>12, une par mois</td><td>Raconter l’année dans l’ordre</td></tr>
<tr><td>Rétro anniversaire</td><td>Variable</td><td>Une année de vie, d’un anniversaire au suivant</td></tr>
</table></div>
<h2>Trier ses photos efficacement</h2>
<ol class="checks">
<li><b>Parcourez mois par mois.</b> La galerie du téléphone classe les photos par date : notez un ou deux favoris par mois.</li>
<li><b>Gardez les moments, pas seulement les belles photos.</b> Une photo floue d’un fou rire peut valoir plus qu’un coucher de soleil parfait.</li>
<li><b>Variez les sujets.</b> Des personnes, des lieux, des plats, des détails : l’année n’en sera que plus vivante.</li>
<li><b>Évitez les doublons.</b> Trois photos du même voyage, c’est déjà beaucoup pour un récap en neuf.</li>
<li><b>Demandez l’accord.</b> Si d’autres personnes apparaissent et que vous publiez, assurez-vous qu’elles sont d’accord.</li>
</ol>
<h2>Composer son récap</h2>
<p>Pour Mon année en neuf, placez la photo la plus forte au centre de la grille : c’est là que le regard se pose en premier. Pour un récap mois par mois, respectez l’ordre chronologique et ajoutez le nom des mois en petit texte. Un fond uni et un espacement fin gardent l’ensemble lisible malgré le nombre de photos. Un même filtre à faible intensité donne de l’unité à des photos prises en toutes saisons.</p>
<h2>Créer une rétrospective dans l’appli</h2>
<ol>
<li>Touchez le bouton <b>+</b> : la fenêtre <b>Créer</b> s’ouvre.</li>
<li>Dans la section <b>Rétrospective</b>, touchez <b>Mon année en neuf</b>, <b>Mois par mois</b> ou <b>Rétro anniversaire</b>.</li>
<li>Choisissez des photos de l’année : la meilleure de chaque mois est sélectionnée sur votre appareil.</li>
<li>Échangez les photos d’un appui long et recadrez chaque case. Les légendes peuvent être modifiées dans l’éditeur, par exemple pour ajouter un titre comme « Mon année » suivi de l’année.</li>
<li>Uniformisez les couleurs avec <b>Filtres</b> et le curseur <b>Intensité</b>.</li>
<li>Touchez <b>Exporter</b>.</li>
</ol>
<h2>Partager ou imprimer</h2>
<p>Pour un fil Instagram, une grille de neuf photos en carré 1:1 (1080×1080) ou en portrait 4:5 (1080×1350) fonctionne bien ; pour une story, choisissez 9:16 (1080×1920). Ces formats peuvent changer : vérifiez sur la plateforme. Un récap mois par mois imprimé en grand format fait aussi un très beau cadeau pour les grands-parents ; exportez alors en PDF ou en grande taille.</p>
<p>Vos rétrospectives restent dans Projets : l’année prochaine, vous pourrez repartir de la même mise en page pour garder une collection cohérente.</p>""",
     faq=[("Qu’est-ce que Mon année en neuf ?", "C’est une rétrospective en neuf photos : une grille qui résume les plus beaux moments de votre année. Touchez le bouton +, puis Mon année en neuf dans la section Rétrospective."),
          ("Combien de photos pour un récap mois par mois ?", "Douze, une par mois, idéalement dans l’ordre chronologique avec le nom de chaque mois."),
          ("Comment harmoniser des photos prises en toutes saisons ?", "Appliquez le même filtre à toutes les photos avec une intensité faible, et ajustez la chaleur si certaines sont trop froides ou trop chaudes.")],
     related=["photo-grid", "instagram-carousel", "choosing-photos-for-a-collage"]),

dict(key="birthday-collage", kind="k2", lang="fr", path="/fr/idees/collage-anniversaire/",
     title="Collage photo anniversaire : idées et mises en page réussies",
     desc="Idées de collage photo pour un anniversaire : une photo par année, couverture de magazine, grille de souvenirs. Choix des photos, texte, impression et partage.",
     h1="Idées de collage photo pour un anniversaire",
     intro="Un collage d’anniversaire fait toujours son effet, qu’il s’affiche sur un écran pendant la fête ou qu’il soit offert encadré. Voici des idées concrètes et la marche à suivre.",
     img="fashion",
     body="""<h2>Cinq idées de collages d’anniversaire</h2>
<h3>1. Une photo par année</h3>
<p>Pour des 18, 30 ou 50 ans, rassemblez une photo de chaque année ou de chaque décennie. Une grille dans l’ordre chronologique montre la personne grandir d’une case à l’autre. C’est l’idée la plus émouvante, et souvent celle qui fait le plus parler pendant la fête.</p>
<h3>2. La couverture de magazine</h3>
<p>Un grand portrait, le prénom en titre, et des accroches drôles : « Spécial 40 ans », « Ses secrets enfin révélés ». Le style Magazine fait sourire tout le monde et s’imprime très bien.</p>
<h3>3. Le chiffre de l’âge</h3>
<p>Une grille dont le nombre de cases correspond à l’âge fêté, jusqu’à cent photos dans une grille classique : 30 photos pour 30 ans. Spectaculaire en grand format.</p>
<h3>4. Les messages des proches</h3>
<p>Une page en mode Libre avec des photos de chaque invité et une courte phrase de chacun. Parfait quand les proches sont loin.</p>
<h3>5. Le récap de l’année écoulée</h3>
<p>Douze photos, une par mois, de l’anniversaire précédent jusqu’à aujourd’hui. Idéal pour le premier anniversaire d’un enfant.</p>
<h2>Rassembler les bonnes photos</h2>
<ol class="checks">
<li><b>Commencez tôt.</b> Demandez des photos à la famille et aux amis une à deux semaines avant.</li>
<li><b>Numérisez les anciennes photos.</b> Photographiez les tirages papier à la lumière du jour, bien à plat, sans reflet.</li>
<li><b>Mélangez les époques et les personnes.</b> Seul, en famille, entre amis, en vacances.</li>
<li><b>Privilégiez les sourires.</b> Les photos où la personne rit fonctionnent mieux que les poses figées.</li>
<li><b>Restez bienveillant.</b> Une photo gênante peut être drôle, mais pas humiliante.</li>
</ol>
<h2>Faire le collage dans l’appli</h2>
<p>Avec Collage Builder sur Android, tout se fait sur le téléphone :</p>
<ol>
<li>Touchez le bouton <b>+</b>, puis <b>Grille</b> pour une grille, ou <b>Rétro anniversaire</b> dans la section <b>Rétrospective</b> pour les anniversaires au fil des ans ; pour un design prêt à l’emploi, ouvrez <b>Modèles</b> ou essayez le <b>Collage intelligent</b>.</li>
<li>Sélectionnez vos photos, jusqu’à 100 dans une grille.</li>
<li>Réorganisez-les d’un appui long, par exemple dans l’ordre chronologique.</li>
<li>Uniformisez les vieilles photos avec <b>Ajuster</b> ou un filtre noir et blanc comme <b>Mono</b>.</li>
<li>Ajoutez un titre : le prénom, l’âge, la date.</li>
<li>Touchez <b>Exporter</b>.</li>
</ol>
<h2>Quel format pour quel usage</h2>
<div class="table-scroll"><table>
<tr><th>Usage</th><th>Format</th></tr>
<tr><td>Message de vœux en story</td><td>9:16, 1080×1920</td></tr>
<tr><td>Publication dans le fil</td><td>4:5, 1080×1350</td></tr>
<tr><td>Projection pendant la fête</td><td>16:9, en haute définition</td></tr>
<tr><td>Cadre ou affiche</td><td>A4 ou A3 en PDF, 300 DPI</td></tr>
</table></div>
<p>Les formats recommandés par les plateformes peuvent changer : vérifiez sur la plateforme. Pour une affiche A3, visez 3508×4961 px ; l’export au-delà de 2160 px fait partie de Pro.</p>
<h2>Petites touches qui font la différence</h2>
<p>Ajoutez la date de naissance en petit sous le titre, reprenez la couleur préférée de la personne pour le fond, ou terminez la grille par une case vide « à suivre ». Si le collage est une surprise, gardez-le dans Projets jusqu’au jour J pour y ajouter les dernières photos reçues.</p>
<h2>Le jour de la fête</h2>
<p>Pour une projection, préparez une version paysage en 16:9 et testez-la à l’avance sur l’écran ou le vidéoprojecteur. Pour un affichage sur une table, un tirage A3 posé sur un chevalet fait toujours son petit effet. Et pensez à garder une version au format story pour que les invités puissent la partager.</p>""",
     faq=[("Combien de photos pour un collage d’anniversaire ?", "Cela dépend de l’idée : neuf à douze pour un best-of, autant que l’âge fêté pour une grille spectaculaire, jusqu’à cent photos dans une grille classique."),
          ("Comment intégrer de vieilles photos papier ?", "Photographiez-les à plat, à la lumière du jour et sans reflet, puis recadrez-les et ajustez l’exposition dans l’éditeur."),
          ("Quel format pour imprimer une affiche d’anniversaire ?", "Un PDF ou une grande taille d’export à 300 DPI, par exemple 3508×4961 px pour un A3.")],
     related=["magazine-collage", "year-in-review", "print-a-photo-collage"]),

dict(key="travel-collage", kind="k2", lang="fr", path="/fr/idees/collage-voyage/",
     title="Collage photo de voyage : idées pour garder vos souvenirs",
     desc="Idées de collage photo de voyage : carnet de route, panorama en carrousel, grille par étape, style cinéma. Bien choisir ses photos et réussir son montage photo.",
     h1="Idées de collage photo de voyage",
     intro="Au retour de vacances, des centaines de photos dorment dans le téléphone. Un collage de voyage en garde le meilleur et raconte le trajet en une seule image.",
     img="single-frame",
     body="""<h2>Six idées pour vos photos de voyage</h2>
<ul>
<li><b>Le carnet de route</b> : une page en mode Libre façon carnet, avec fond papier, nom des villes, dates et quelques stickers.</li>
<li><b>Une grille par étape</b> : un collage par ville ou par journée, avec la même mise en page pour toute la série.</li>
<li><b>Le panorama en carrousel</b> : un paysage large découpé en diapositives continues qui défilent.</li>
<li><b>L’ambiance cinéma</b> : le style Cinéma de Smart Collage, au format large, pour un road trip.</li>
<li><b>Les détails du voyage</b> : uniquement des gros plans, plats, portes, carrelages, panneaux.</li>
<li><b>Le best-of en neuf</b> : les neuf meilleures photos du séjour dans une grille carrée.</li>
</ul>
<h2>Choisir les photos du séjour</h2>
<ol class="checks">
<li><b>Un plan large pour situer.</b> Un paysage, une vue de la ville ou de la plage.</li>
<li><b>Des moments humains.</b> Les compagnons de voyage, les repas, les fous rires.</li>
<li><b>Des détails.</b> Une assiette, une enseigne, un ticket de musée : ils racontent le lieu autrement.</li>
<li><b>Une lumière cohérente.</b> Les photos de fin de journée vont bien ensemble ; évitez de mélanger midi écrasant et heure dorée.</li>
<li><b>Pas de doublons.</b> Gardez une seule photo de chaque scène, la meilleure.</li>
</ol>
<h2>Trouver la bonne mise en page</h2>
<p>Un voyage se raconte souvent dans l’ordre. Pour une grille, placez le plan large en grand, puis les moments et les détails autour. Pour un carnet de route, suivez l’itinéraire de haut en bas. Si vos photos sont surtout horizontales, une mise en page paysage 16:9 ou le style Cinéma les met en valeur ; si elles sont verticales, préférez le portrait 4:5 ou 2:3.</p>
<h2>Faire votre collage de voyage dans l’appli</h2>
<ol>
<li>Sur l’accueil, touchez <b>Essayer</b> dans l’encart <b>Collage intelligent</b> pour laisser l’appli proposer des designs, ou touchez le bouton <b>+</b>, puis <b>Grille</b> pour une grille classique.</li>
<li>Sélectionnez les photos du voyage.</li>
<li>Avec Smart Collage, touchez <b>Aléatoire</b> pour d’autres variantes, puis <b>Utiliser le meilleur</b>.</li>
<li>Harmonisez les couleurs avec un filtre, par exemple <b>Golden</b> pour une lumière chaude ou <b>Nordic</b> pour des tons froids, et réglez l’intensité.</li>
<li>Ajoutez le nom du lieu et l’année en texte.</li>
<li>Touchez <b>Exporter</b>.</li>
</ol>
<h2>Formats conseillés</h2>
<div class="table-scroll"><table>
<tr><th>Destination</th><th>Format</th></tr>
<tr><td>Fil Instagram</td><td>4:5, 1080×1350</td></tr>
<tr><td>Carrousel panorama</td><td>Diapositives 4:5 ou 1:1 identiques</td></tr>
<tr><td>Épingle Pinterest</td><td>2:3, 1000×1500</td></tr>
<tr><td>Tirage 20×25 cm</td><td>2400×3000 px à 300 DPI</td></tr>
</table></div>
<p>Ces formats peuvent changer : vérifiez sur la plateforme avant de publier.</p>
<h2>Créer en voyage, sans connexion</h2>
<p>Bonne nouvelle pour les zones sans réseau : Collage Builder traite vos photos sur l’appareil, sans compte et sans envoi en ligne. Vous pouvez composer vos collages le soir à l’hôtel ou dans le train, et les retrouver plus tard dans Projets pour les terminer au retour.</p>
<h2>Un album de voyage à imprimer</h2>
<p>Si vous faites un collage par étape avec la même mise en page, vous obtenez naturellement une série cohérente. Exportez chaque page en PDF ou en grande taille et faites-les imprimer ensemble : un petit album de voyage, bien plus souvent regardé qu’un dossier de photos sur un disque dur.</p>""",
     faq=[("Comment harmoniser des photos de voyage prises à des moments différents ?", "Appliquez le même filtre à toutes les photos avec une intensité modérée, puis ajustez la chaleur et l’exposition des photos qui détonnent."),
          ("Peut-on faire un collage sans connexion internet ?", "Oui. Collage Builder traite les photos sur votre appareil, sans compte ni envoi en ligne."),
          ("Quel format pour un panorama de voyage sur Instagram ?", "Un carrousel continu, avec toutes les diapositives au même format, par exemple 4:5 en 1080×1350. Ces formats peuvent changer.")],
     related=["instagram-carousel", "smart-collage", "scrapbook-collage"]),

dict(key="wedding-collage", kind="k2", lang="fr", path="/fr/idees/collage-mariage/",
     title="Collage photo de mariage : idées élégantes pour le grand jour",
     desc="Idées de collage photo de mariage : faire-part, remerciements, souvenir encadré, livre d’or. Styles Luxe et Éditorial, choix des photos et impression soignée.",
     h1="Idées de collage photo pour un mariage",
     intro="Avant, pendant et après le mariage, un collage photo trouve toujours sa place : save the date, cartes de remerciement, cadeau aux témoins. Voici comment rester élégant.",
     img="luxury",
     body="""<h2>Un collage pour chaque étape</h2>
<div class="table-scroll"><table>
<tr><th>Moment</th><th>Idée de collage</th><th>Style conseillé</th></tr>
<tr><td>Annonce</td><td>Save the date avec deux ou trois photos du couple</td><td>Minimal, Éditorial</td></tr>
<tr><td>Préparatifs</td><td>Moodboard de la décoration et des tenues</td><td>Minimal, palette</td></tr>
<tr><td>Jour J</td><td>Photos des invités affichées à l’entrée</td><td>Polaroid, grille</td></tr>
<tr><td>Après</td><td>Cartes de remerciement</td><td>Luxe, Éditorial</td></tr>
<tr><td>Souvenir</td><td>Grand tirage encadré, cadeau aux témoins</td><td>Grille, Magazine</td></tr>
</table></div>
<h2>Choisir les photos</h2>
<ol class="checks">
<li><b>Une photo du couple en vedette.</b> Le regard complice, l’échange des alliances ou la sortie de la cérémonie.</li>
<li><b>Les détails.</b> Les alliances, le bouquet, la table, les chaussures, le gâteau.</li>
<li><b>Les invités.</b> Quelques photos de groupe et des instants spontanés.</li>
<li><b>Une cohérence de couleurs.</b> Les photos du photographe ont souvent une retouche commune ; évitez de les mélanger à des photos de téléphone très différentes, ou harmonisez-les.</li>
<li><b>L’accord du photographe et des invités.</b> Vérifiez que vous pouvez utiliser les photos professionnelles et demandez l’accord des invités avant de publier.</li>
</ol>
<h2>Rester élégant</h2>
<p>Le collage de mariage supporte mal la surcharge. Préférez beaucoup d’espace blanc, une ou deux polices raffinées et une palette reprise de la décoration. Le noir et blanc unifie instantanément des photos très différentes et donne un caractère intemporel. Les coins droits et une fine bordure évoquent un tirage d’art ; les coins arrondis, un style plus bohème.</p>
<ul>
<li>Trois à cinq photos pour un save the date ou une carte.</li>
<li>Neuf à quinze photos pour un tirage souvenir.</li>
<li>Un texte court : prénoms, date, lieu, ou un simple « Merci ».</li>
</ul>
<h2>Créer le collage dans l’appli</h2>
<ol>
<li>Ouvrez <b>Modèles</b> et filtrez par style <b>Luxe</b>, <b>Minimal</b> ou <b>Éditorial</b> ; des modèles sobres comme <b>Quiet Pair</b> ou <b>White Room</b> conviennent bien à quelques photos.</li>
<li>Choisissez la taille : 2:3 pour une carte imprimée, 4:5 pour un partage en ligne.</li>
<li>Ajoutez vos photos et recadrez chacune dans sa case.</li>
<li>Appliquez un filtre discret ou <b>Mono</b> pour un noir et blanc chic.</li>
<li>Modifiez le texte : prénoms, date, message.</li>
<li>Touchez <b>Exporter</b>, puis choisissez <b>PDF</b> ou <b>Impression</b> pour imprimer.</li>
</ol>
<h2>Imprimer cartes et tirages</h2>
<p>Pour des cartes de remerciement au format 10×15 cm, exportez en 1200×1800 px au minimum, soit 300 DPI. Pour un tirage A4 encadré, visez 2480×3508 px ; pour un A3, 3508×4961 px. Le PDF est pratique pour l’imprimeur. Les exports au-delà de 2160 px font partie de Pro, l’abonnement facultatif de Collage Builder. Prévoyez une petite marge autour du texte : les imprimeurs rognent parfois quelques millimètres sur les bords.</p>
<h2>Une idée pour les invités</h2>
<p>Après la fête, créez un collage par table avec les photos des invités qui y étaient assis, et envoyez-le à chacun avec vos remerciements. Une attention simple, très appréciée, et bien plus personnelle qu’une carte générique.</p>
<h2>Les erreurs à éviter</h2>
<p>Trop de photos tue l’élégance : un collage de mariage n’est pas un album complet. Évitez aussi les stickers fantaisie et les polices trop chargées, qui vieillissent mal. Enfin, relisez soigneusement les prénoms et la date avant d’imprimer une centaine de cartes : une faute coûte cher à corriger après coup.</p>""",
     faq=[("Quel style choisir pour un collage de mariage ?", "Les styles Luxe, Minimal et Éditorial donnent un rendu élégant. Le noir et blanc unifie facilement des photos de sources différentes."),
          ("Quelle résolution pour des cartes de remerciement ?", "Pour un format 10×15 cm, au moins 1200×1800 px, ce qui correspond à 300 DPI."),
          ("Peut-on utiliser les photos du photographe ?", "Vérifiez votre contrat ou demandez-lui : la plupart des photographes autorisent un usage personnel, mais les conditions varient.")],
     related=["moodboard", "print-a-photo-collage", "family-collage"]),

dict(key="baby-month-by-month", kind="k2", lang="fr", path="/fr/idees/bebe-mois-par-mois/",
     title="Collage bébé mois par mois : la première année en photos",
     desc="Créez un collage bébé mois par mois pour sa première année : photos régulières, même décor, une case par mois, texte et impression. Idées et étapes détaillées.",
     h1="Le collage bébé mois par mois",
     intro="De la naissance au premier anniversaire, bébé change à toute vitesse. Un collage mois par mois réunit ces douze étapes en une seule image, que toute la famille adore.",
     img="quiet-pair",
     body="""<h2>Le principe</h2>
<p>Chaque mois, à la même date, on photographie bébé dans les mêmes conditions : même décor, même cadrage, parfois avec le même doudou à côté pour mesurer la croissance. Au bout d’un an, on assemble les douze photos dans une grille, souvent avec une photo de naissance en plus. Le résultat est saisissant, et c’est l’un des collages les plus imprimés et offerts aux grands-parents.</p>
<p>Collage Builder propose justement une formule <b>Mois par mois</b>, une photo pour chaque mois, dans la section <b>Rétrospective</b> de la fenêtre <b>Créer</b>, à côté des grilles classiques.</p>
<h2>Réussir les photos mensuelles</h2>
<ol class="checks">
<li><b>Une date fixe.</b> Le jour du mois de la naissance, ou le plus proche possible. Une alarme dans le téléphone aide.</li>
<li><b>Le même décor.</b> Une couverture unie, le même fauteuil ou le même coin de lit. Un fond clair et simple met bébé en valeur.</li>
<li><b>La même lumière.</b> Près d’une fenêtre, en journée, sans flash. Évitez le plein soleil direct.</li>
<li><b>Le même cadrage.</b> Photographiez du dessus ou à la même hauteur, à la même distance.</li>
<li><b>Un repère de taille.</b> Un doudou ou un coussin toujours identique montre la croissance.</li>
<li><b>Plusieurs essais.</b> Bébé bouge : prenez une rafale et gardez la meilleure.</li>
</ol>
<h2>Mises en page possibles</h2>
<div class="table-scroll"><table>
<tr><th>Mise en page</th><th>Photos</th><th>Rendu</th></tr>
<tr><td>Grille 3×4</td><td>12</td><td>Classique, idéale en portrait</td></tr>
<tr><td>Grille 4×3</td><td>12</td><td>Pour un cadre paysage</td></tr>
<tr><td>Naissance au centre</td><td>13</td><td>Grande photo de naissance entourée des douze mois</td></tr>
<tr><td>Avant/après</td><td>2</td><td>Naissance et premier anniversaire côte à côte</td></tr>
</table></div>
<h2>Faire le collage dans l’appli</h2>
<ol>
<li>Touchez le bouton <b>+</b>, puis <b>Mois par mois</b> dans la section <b>Rétrospective</b>, ou <b>Grille</b> si vous préférez sélectionner vous-même douze ou treize photos.</li>
<li>Placez les photos dans l’ordre chronologique ; échangez-les d’un appui long si besoin.</li>
<li>Recadrez chaque case pour que bébé ait toujours la même taille apparente.</li>
<li>Harmonisez les couleurs avec <b>Ajuster</b> : la chaleur varie souvent d’un mois à l’autre.</li>
<li>Ajoutez un petit texte dans chaque case : « 1 mois », « 2 mois »… et le prénom en titre.</li>
<li>Touchez <b>Exporter</b>.</li>
</ol>
<h2>Imprimer et offrir</h2>
<p>Un collage mois par mois se regarde de près : imprimez-le assez grand. Pour un tirage 20×25 cm, exportez en 2400×3000 px ; pour un A4, en 2480×3508 px, soit 300 DPI. Le PDF est pratique pour l’imprimeur. Pensez à en commander plusieurs : grands-parents, parrain et marraine en voudront souvent un. Vous pouvez aussi utiliser le mode <b>Avant et après</b> pour montrer en une image la naissance et le premier anniversaire.</p>
<h2>Confidentialité</h2>
<p>Les photos de bébé sont précieuses. Collage Builder fonctionne sans compte, sans publicité et sans pistage, et traite les photos sur votre appareil : rien n’est envoyé en ligne tant que vous ne partagez pas vous-même. Avant de publier sur les réseaux, réfléchissez à ce que vous souhaitez rendre public ; un tirage pour la famille est parfois la meilleure destination.</p>
<h2>Et après la première année ?</h2>
<p>Beaucoup de parents continuent avec un collage par an, à chaque anniversaire, en gardant le même décor. Conservez votre mise en page dans Projets : vous la retrouverez d’une année sur l’autre pour une collection parfaitement cohérente.</p>""",
     faq=[("Que faire si j’ai raté un mois ?", "Utilisez la photo la plus proche de la date, ou laissez une case avec simplement le nom du mois. Personne ne vous en voudra."),
          ("Comment garder bébé à la même taille dans chaque case ?", "Prenez les photos à la même distance, puis recadrez et zoomez dans chaque case de la grille pour ajuster."),
          ("Quelle taille pour imprimer le collage ?", "Au moins 2400×3000 px pour un 20×25 cm, ou 2480×3508 px pour un A4, ce qui correspond à 300 DPI.")],
     related=["year-in-review", "family-collage", "print-a-photo-collage"]),

dict(key="family-collage", kind="k2", lang="fr", path="/fr/idees/collage-famille/",
     title="Collage photo famille : idées pour réunir tous vos souvenirs",
     desc="Idées de collage photo de famille : générations, arbre généalogique, grande grille, cadeau pour les grands-parents. Choix des photos, mise en page, impression.",
     h1="Idées de collage photo de famille",
     intro="Un collage de famille réunit sur une même page ceux que la vie disperse parfois. Pour la fête des mères, Noël ou un anniversaire de mariage, voici des idées faciles à réaliser.",
     img="white-room",
     body="""<h2>Six idées de collages de famille</h2>
<ul>
<li><b>Les générations</b> : arrière-grands-parents, grands-parents, parents, enfants, chacun à un âge similaire. Les ressemblances sautent aux yeux.</li>
<li><b>Le portrait de chacun</b> : une case par membre de la famille, avec son prénom.</li>
<li><b>La grande grille</b> : des dizaines de souvenirs réunis, jusqu’à cent photos dans une grille classique.</li>
<li><b>Une tradition</b> : le repas de Noël, les vacances chez les grands-parents, année après année.</li>
<li><b>Hier et aujourd’hui</b> : une ancienne photo de famille reprise au même endroit, en avant/après.</li>
<li><b>La maison de famille</b> : les pièces, le jardin, les détails, avant une vente ou un déménagement.</li>
</ul>
<h2>Rassembler et préparer les photos</h2>
<ol class="checks">
<li><b>Mobilisez la famille.</b> Chacun a des photos sur son téléphone ; fixez une date limite.</li>
<li><b>Numérisez les albums.</b> Photographiez les anciens tirages bien à plat, à la lumière du jour, sans reflet.</li>
<li><b>Équilibrez la place de chacun.</b> Personne n’aime être absent du collage familial.</li>
<li><b>Harmonisez les époques.</b> Un passage en noir et blanc réconcilie photos anciennes et récentes.</li>
<li><b>Demandez l’accord.</b> Surtout pour les adolescents et si le collage est publié.</li>
</ol>
<h2>Quelle mise en page choisir</h2>
<div class="table-scroll"><table>
<tr><th>Nombre de photos</th><th>Mise en page</th><th>Usage</th></tr>
<tr><td>2 à 4</td><td>Modèle sobre (Quiet Pair, White Room)</td><td>Carte, cadre de bureau</td></tr>
<tr><td>6 à 12</td><td>Grille avec une photo vedette</td><td>Cadeau, fête des pères ou des mères</td></tr>
<tr><td>20 à 100</td><td>Grande grille, espacement fin</td><td>Affiche pour une réunion de famille</td></tr>
</table></div>
<h2>Créer le collage dans l’appli</h2>
<ol>
<li>Touchez le bouton <b>+</b>, puis <b>Grille</b> pour une grille ou <b>Souvenirs</b> pour une mise en page famille ; vous pouvez aussi ouvrir <b>Modèles</b> pour un modèle prêt à l’emploi.</li>
<li>Sélectionnez les photos ; la grille les répartit automatiquement.</li>
<li>Placez la photo de groupe la plus réussie dans la plus grande case.</li>
<li>Échangez les photos d’un appui long pour équilibrer les générations.</li>
<li>Appliquez <b>Mono</b> ou un filtre commun pour unifier les époques.</li>
<li>Ajoutez un titre : le nom de famille, une date, un mot affectueux.</li>
<li>Touchez <b>Exporter</b>, puis <b>Impression</b> ou <b>PDF</b> si vous imprimez.</li>
</ol>
<h2>Un cadeau pour les grands-parents</h2>
<p>Les grands-parents préfèrent souvent un tirage à une image sur un téléphone. Exportez en grande taille ou en PDF : 2400×3000 px pour un 20×25 cm, 3508×4961 px pour une affiche A3, à 300 DPI. Les exports au-delà de 2160 px font partie de Pro. Un cadre simple, blanc ou bois clair, mettra le collage en valeur.</p>
<h2>Faire vivre le collage</h2>
<p>Un collage de famille peut devenir un rendez-vous annuel. Gardez la mise en page dans Projets et mettez-la à jour chaque année : nouvelles naissances, enfants qui grandissent, nouvelle maison. Collage Builder garde vos projets sur l’appareil, sans compte à créer, pour reprendre l’édition quand vous voulez.</p>
<h2>Un mot sur les photos anciennes</h2>
<p>Les vieux tirages ont souvent jauni ou pâli. Avant de les intégrer, corrigez l’exposition et la chaleur avec les réglages ; un léger grain peut même renforcer leur charme. Si une photo est vraiment abîmée, placez-la dans une petite case : elle garde sa valeur sentimentale sans attirer l’œil sur ses défauts.</p>""",
     faq=[("Comment mélanger photos anciennes et récentes ?", "Un passage en noir et blanc avec le filtre Mono, ou un même filtre à faible intensité, unifie facilement des photos de différentes époques."),
          ("Combien de photos pour un collage de famille ?", "De deux à cent : quelques photos pour une carte, six à douze pour un cadeau, jusqu’à cent pour une grande affiche."),
          ("Quel format pour une affiche de réunion de famille ?", "Un A3 en PDF ou en grande taille, soit 3508×4961 px à 300 DPI.")],
     related=["baby-month-by-month", "print-a-photo-collage", "photo-grid"]),

dict(key="pet-collage", kind="k2", lang="fr", path="/fr/idees/collage-animaux/",
     title="Collage photo animaux : idées pour chien, chat et compagnie",
     desc="Idées de collage photo pour votre chien, votre chat ou un autre animal : chiot à adulte, portraits, bêtises du quotidien. Photos nettes, mise en page, partage.",
     h1="Idées de collage photo pour vos animaux",
     intro="Chiens, chats, lapins ou chevaux : nos animaux remplissent la galerie du téléphone. Un collage permet enfin de mettre en valeur les meilleures photos, au lieu de les laisser dormir.",
     img="still-trio",
     body="""<h2>Idées de collages pour animaux</h2>
<ul>
<li><b>De bébé à adulte</b> : le chiot ou le chaton à son arrivée, puis aux différentes étapes. Une grille chronologique ou un avant/après.</li>
<li><b>Le portrait officiel</b> : une couverture de magazine avec le nom de l’animal en titre, très drôle à offrir.</li>
<li><b>Les bêtises</b> : coussin éventré, sieste dans le panier à linge, vol de chaussette.</li>
<li><b>Les siestes</b> : une série de photos d’animal endormi, dans toutes les positions.</li>
<li><b>Les balades</b> : une grille par saison, forêt, plage, neige.</li>
<li><b>L’hommage</b> : un collage tendre pour un compagnon disparu, à imprimer et encadrer.</li>
</ul>
<h2>Prendre de bonnes photos d’animaux</h2>
<ol class="checks">
<li><b>À leur hauteur.</b> Accroupissez-vous : les photos prises d’en haut écrasent l’animal.</li>
<li><b>De la lumière.</b> Près d’une fenêtre ou dehors ; les animaux bougent, et la lumière évite le flou.</li>
<li><b>Le regard.</b> Un bruit ou une friandise près de l’objectif attire le regard vers vous.</li>
<li><b>La rafale.</b> Pour un animal qui court ou joue, prenez une série et gardez la plus nette.</li>
<li><b>Le pelage.</b> Un chat noir se perd sur fond sombre, un chien blanc sur fond clair : jouez le contraste.</li>
</ol>
<h2>Choisir la bonne mise en page</h2>
<p>Pour trois photos fortes, un modèle comme <b>Still Trio</b> met chacune en valeur. Pour une série de bêtises ou de siestes, une grille régulière souligne la répétition et fait sourire. Pour un portrait officiel, une seule grande photo avec un titre, façon <b>Single Frame</b>, suffit. Smart Collage mesure aussi la netteté et les sujets de vos photos pour proposer des designs adaptés : pratique quand la moitié des photos sont un peu floues.</p>
<h2>Faire le collage dans l’appli</h2>
<ol>
<li>Sur l’accueil, touchez <b>Essayer</b> dans l’encart <b>Collage intelligent</b>, ou touchez le bouton <b>+</b>, puis <b>Grille</b> pour une grille.</li>
<li>Sélectionnez vos photos préférées.</li>
<li>Recadrez chaque case pour centrer la tête de l’animal.</li>
<li>Améliorez les photos avec <b>Ajuster</b> : un peu d’exposition pour les pelages sombres, un peu moins pour les blancs.</li>
<li>Ajoutez le nom de l’animal et quelques stickers.</li>
<li>Touchez <b>Exporter</b>.</li>
</ol>
<h2>Formats pour partager</h2>
<div class="table-scroll"><table>
<tr><th>Usage</th><th>Format</th></tr>
<tr><td>Fil Instagram</td><td>4:5, 1080×1350</td></tr>
<tr><td>Story</td><td>9:16, 1080×1920</td></tr>
<tr><td>Publication carrée</td><td>1:1, 1080×1080</td></tr>
<tr><td>Cadre 10×15 cm</td><td>1200×1800 px, 300 DPI</td></tr>
</table></div>
<p>Ces formats peuvent changer : vérifiez sur la plateforme.</p>
<h2>Un collage pour les fêtes</h2>
<p>Le collage animalier fait aussi une très jolie carte de vœux : votre chien en bonnet, votre chat au pied du sapin, et un petit message de toute la famille. Exportez en 2:3 ou en 10×15 cm pour l’impression, et le tour est joué. Avec Collage Builder, tout se fait sur votre téléphone, sans compte et sans publicité.</p>
<h2>Les photos des autres animaux</h2>
<p>Si vous faites un collage des chiens du club canin ou des chats d’une association, demandez l’accord des propriétaires avant de publier. Les photos d’animaux font souvent apparaître aussi des personnes, des maisons ou des plaques de rue.</p>""",
     faq=[("Comment éviter les photos floues d’animaux ?", "Photographiez en pleine lumière, utilisez la rafale et gardez la photo la plus nette. Dans le collage, placez les photos un peu floues dans les petites cases."),
          ("Quelle mise en page pour trois photos ?", "Un modèle comme Still Trio met trois photos fortes en valeur ; une grille de trois cases fonctionne aussi."),
          ("Peut-on faire un collage hommage à imprimer ?", "Oui. Exportez en PDF ou en grande taille, en visant 300 DPI pour le format de tirage choisi.")],
     related=["photo-grid", "smart-collage", "choosing-photos-for-a-collage"]),

dict(key="how-to-make-a-photo-collage", kind="k3", lang="fr", path="/fr/guides/faire-un-collage-photo/",
     title="Comment faire un collage photo sur Android : le guide complet",
     desc="Comment faire un collage photo sur Android, étape par étape : choisir les photos, la mise en page, le format, retoucher, ajouter du texte, exporter en qualité.",
     h1="Comment faire un collage photo, étape par étape",
     intro="Faire un collage photo réussi n’a rien de compliqué quand on suit le bon ordre. Ce guide reprend chaque étape, de la sélection des photos jusqu’à l’export.",
     img="editor",
     body="""<h2>Étape 1 : définir l’objectif</h2>
<p>Avant d’ouvrir une appli, posez-vous deux questions : où le collage sera-t-il vu, et que doit-il raconter ? Un collage pour une story, une carte imprimée ou une affiche n’a ni le même format ni le même nombre de photos. De même, un souvenir de vacances, une comparaison avant/après ou un moodboard n’appellent pas la même mise en page.</p>
<h2>Étape 2 : sélectionner les photos</h2>
<ol class="checks">
<li><b>Triez sans pitié.</b> Mieux vaut neuf excellentes photos que trente moyennes.</li>
<li><b>Choisissez une photo vedette.</b> Elle occupera la plus grande case.</li>
<li><b>Variez les cadrages.</b> Plans larges, plans moyens, gros plans.</li>
<li><b>Vérifiez la netteté.</b> Zoomez sur les visages avant de valider.</li>
<li><b>Respectez les droits.</b> Utilisez vos photos ou celles que vous avez le droit d’utiliser, et demandez l’accord des personnes photographiées.</li>
</ol>
<h2>Étape 3 : choisir le type de collage</h2>
<div class="table-scroll"><table>
<tr><th>Type</th><th>Quand l’utiliser</th></tr>
<tr><td>Grille</td><td>Plusieurs photos de même importance, de 1 à 100</td></tr>
<tr><td>Libre</td><td>Composition libre avec texte, stickers, masques</td></tr>
<tr><td>Smart Collage</td><td>Laisser l’appli proposer des designs adaptés</td></tr>
<tr><td>Carrousel</td><td>Publication en plusieurs diapositives continues</td></tr>
<tr><td>Modèle</td><td>Un design prêt à l’emploi, à remplir avec vos photos</td></tr>
</table></div>
<h2>Étape 4 : choisir le format</h2>
<p>Décidez du format avant de placer les photos : changer de proportion à la fin oblige à tout recadrer. Pour un fil Instagram, le portrait 4:5 (1080×1350) prend le plus de place ; pour une story, le 9:16 (1080×1920) ; pour un tirage 10×15 cm, le 2:3. Ces formats peuvent changer : vérifiez sur la plateforme. Dans Modèles, des filtres de taille (4:5, 1:1, 9:16, 16:9, 2:3) aident à trouver un modèle au bon format.</p>
<h2>Étape 5 : composer dans l’appli</h2>
<p>Voici le déroulé avec Collage Builder, sur Android :</p>
<ol>
<li>Touchez le bouton <b>+</b> orange : dans la fenêtre <b>Créer</b>, choisissez <b>Grille</b>, <b>Libre</b>, <b>Carrousel</b>, <b>Collage intelligent</b> ou <b>Modèle</b>. Vous pouvez aussi partir d’un modèle depuis l’onglet <b>Modèles</b>.</li>
<li>Sélectionnez vos photos.</li>
<li>Échangez deux photos d’un appui long ; recadrez et zoomez dans chaque case.</li>
<li>Réglez l’espacement, les marges et les coins arrondis.</li>
<li>Utilisez les outils du bas : <b>Remplacer</b>, <b>Rogner</b>, <b>Ajuster</b>, <b>Filtres</b>, <b>Masque</b>, <b>Bordure</b>.</li>
<li>Ajoutez du texte ou des stickers si besoin ; annulez une action avec <b>Annuler</b>.</li>
</ol>
<h2>Étape 6 : harmoniser les couleurs</h2>
<p>Des photos prises à des moments différents n’ont pas la même couleur. Corrigez d’abord l’exposition et la chaleur des photos qui détonnent avec <b>Ajuster</b>, puis appliquez éventuellement un filtre commun, par exemple <b>Clean</b> ou <b>Golden</b>, à faible intensité grâce au curseur <b>Intensité</b>. Le noir et blanc avec <b>Mono</b> reste la solution la plus radicale pour unifier un ensemble disparate.</p>
<h2>Étape 7 : exporter</h2>
<ol>
<li>Touchez <b>Exporter</b>.</li>
<li>Choisissez le format : JPEG pour partager, PNG pour du texte fin, PDF pour imprimer. Le ZIP regroupe plusieurs fichiers, par exemple les diapositives d’un carrousel.</li>
<li>Choisissez la taille : Standard (1080×1350) pour les réseaux, Élevé ou plus pour l’impression. Au-delà de 2160 px, il faut Pro.</li>
<li>Réglez la <b>Qualité</b>, puis enregistrez dans la galerie, partagez ou touchez <b>Impression</b>.</li>
</ol>
<h2>Étape 8 : garder une trace</h2>
<p>Le collage reste dans l’onglet Projets, où vous pouvez le retrouver, le trier par date ou par nom, et le modifier plus tard. Pratique pour corriger une faute repérée après coup ou décliner le même collage dans un autre format.</p>""",
     faq=[("Combien de temps faut-il pour faire un collage ?", "Cela dépend surtout du tri des photos. Une fois la sélection faite, une grille ou un design Smart Collage se compose rapidement."),
          ("Quel format choisir si je ne sais pas où je vais publier ?", "Le carré 1:1 est le plus universel. Pour un fil Instagram, le portrait 4:5 occupe plus de place."),
          ("Peut-on modifier un collage après l’avoir exporté ?", "Oui, s’il est encore dans Projets : ouvrez-le, modifiez-le et exportez-le à nouveau.")],
     related=["choosing-photos-for-a-collage", "collage-design-tips", "photo-grid"]),

dict(key="collage-sizes-for-social-media", kind="k3", lang="fr", path="/fr/guides/tailles-collage-reseaux-sociaux/",
     title="Taille d’un collage pour les réseaux sociaux : formats exacts",
     desc="Les bonnes tailles de collage pour Instagram, Facebook, Pinterest, X et YouTube : pixels, proportions et zones sûres, pour éviter les recadrages et le flou.",
     h1="Les tailles de collage pour les réseaux sociaux",
     intro="Un collage au mauvais format se fait recadrer, et une photo importante disparaît. Voici les dimensions recommandées pour chaque plateforme et comment les appliquer.",
     img="export",
     body="""<h2>Pourquoi la taille compte</h2>
<p>Chaque plateforme affiche les images selon ses propres proportions. Si votre collage ne correspond pas, il est recadré automatiquement, parfois en plein milieu d’un visage, ou réduit avec des bandes vides. À l’inverse, une image trop petite paraît floue sur les grands écrans. Choisir la bonne taille dès le départ évite ces mauvaises surprises.</p>
<h2>Le tableau des formats</h2>
<div class="table-scroll"><table>
<tr><th>Plateforme et usage</th><th>Proportion</th><th>Taille recommandée</th></tr>
<tr><td>Instagram, publication portrait</td><td>4:5</td><td>1080×1350</td></tr>
<tr><td>Instagram, publication carrée</td><td>1:1</td><td>1080×1080</td></tr>
<tr><td>Instagram, story et reel</td><td>9:16</td><td>1080×1920</td></tr>
<tr><td>Facebook, publication paysage</td><td>environ 1.91:1</td><td>1200×630</td></tr>
<tr><td>Facebook, publication carrée</td><td>1:1</td><td>1080×1080</td></tr>
<tr><td>Pinterest, épingle</td><td>2:3</td><td>1000×1500</td></tr>
<tr><td>X (Twitter), publication</td><td>16:9</td><td>1600×900</td></tr>
<tr><td>YouTube, miniature</td><td>16:9</td><td>1280×720</td></tr>
</table></div>
<p>Ces recommandations courantes peuvent changer : vérifiez sur la plateforme avant une publication importante.</p>
<h2>Bien choisir selon l’usage</h2>
<ul>
<li><b>Le fil Instagram</b> : le portrait 4:5 occupe le plus de hauteur sur l’écran, donc attire davantage l’attention qu’un carré.</li>
<li><b>La story</b> : en 9:16, gardez les éléments importants loin du haut et du bas, où s’affichent le nom et la zone de réponse.</li>
<li><b>Pinterest</b> : les épingles verticales 2:3 ressortent mieux dans le fil.</li>
<li><b>Le carrousel</b> : toutes les diapositives doivent avoir exactement la même taille.</li>
<li><b>Un seul collage pour tout</b> : le carré 1:1 est le compromis le plus sûr.</li>
</ul>
<h2>Les zones sûres</h2>
<ol class="checks">
<li><b>Marges intérieures.</b> Laissez un peu d’espace autour du texte, qui peut être rogné à l’affichage.</li>
<li><b>Aperçu dans la grille de profil.</b> Sur certains profils, les publications portrait s’affichent recadrées : gardez le sujet principal au centre.</li>
<li><b>Interface des stories.</b> Le haut et le bas de l’écran sont occupés par des boutons.</li>
<li><b>Miniatures.</b> Une miniature YouTube est vue en petit : un visage et peu de mots.</li>
</ol>
<h2>Régler la taille dans l’appli</h2>
<ol>
<li>Dans <b>Modèles</b>, utilisez les filtres de taille : <b>4:5</b>, <b>1:1</b>, <b>9:16</b>, <b>16:9</b>, <b>2:3</b>, ou <b>Toutes tailles</b>.</li>
<li>Pour une grille ou un collage en mode Libre, choisissez la proportion avant de placer les photos.</li>
<li>Pour partir directement du bon format, touchez le bouton <b>+</b>, puis <b>Formats sociaux</b> dans la fenêtre <b>Créer</b> : des tailles exactes pour publications, stories et épingles.</li>
<li>À l’export, la taille <b>Standard · 1080×1350</b> correspond au portrait 4:5 ; <b>Élevé · 1728×2160</b> offre plus de définition.</li>
<li>Choisissez JPEG pour les photos, PNG si le collage contient beaucoup de texte fin.</li>
</ol>
<h2>Faut-il exporter plus grand ?</h2>
<p>Pour les réseaux sociaux, inutile d’exporter en 4K : les plateformes redimensionnent les images à leur taille d’affichage. Une largeur de 1080 px est la référence la plus courante. Une version plus grande se justifie si vous comptez aussi imprimer le collage ou le recadrer plus tard. Dans ce cas, exportez deux versions : une Standard pour publier, une grande pour l’archive.</p>
<h2>Erreur classique : un format pour un autre</h2>
<p>Publier un collage 9:16 dans le fil ou un 16:9 en story donne de grandes bandes vides ou un recadrage brutal. Mieux vaut décliner le même collage en deux formats : la plupart des mises en page se réadaptent en quelques secondes en changeant la proportion, puis en recadrant les photos.</p>""",
     faq=[("Quelle est la meilleure taille de collage pour Instagram ?", "Le portrait 4:5 en 1080×1350 pour le fil, le 9:16 en 1080×1920 pour les stories. Ces recommandations peuvent changer, vérifiez sur la plateforme."),
          ("Pourquoi mon collage est-il flou après publication ?", "Souvent parce que l’image était trop petite ou très compressée. Exportez au moins en 1080 px de large, avec une qualité élevée."),
          ("Quel format choisir pour publier partout ?", "Le carré 1:1 en 1080×1080 est le compromis le plus sûr entre plateformes.")],
     related=["instagram-carousel", "print-a-photo-collage", "how-to-make-a-photo-collage"]),

dict(key="print-a-photo-collage", kind="k3", lang="fr", path="/fr/guides/imprimer-collage-photo/",
     title="Imprimer un collage photo : résolution, formats et conseils",
     desc="Imprimez un collage photo net : règle des 300 DPI, tailles en pixels pour 10×15, 20×25, A4 et A3, choix du PDF ou du JPEG, marges et papier. Guide pratique.",
     h1="Imprimer un collage photo en haute qualité",
     intro="Un collage qui paraît parfait sur l’écran peut décevoir une fois imprimé. Tout se joue sur la résolution, le format et quelques précautions simples.",
     img="single-frame",
     body="""<h2>La règle des 300 DPI</h2>
<p>Pour une impression nette vue de près, la référence est de 300 points par pouce (DPI). Concrètement, on multiplie la taille du tirage en pouces par 300 pour obtenir le nombre de pixels nécessaire. Un tirage 10×15 cm, soit environ 4×6 pouces, demande donc 1200×1800 px. En dessous, l’image risque d’être floue ou pixellisée, surtout sur le texte et les visages.</p>
<h2>Tailles en pixels pour les formats courants</h2>
<div class="table-scroll"><table>
<tr><th>Format de tirage</th><th>Pixels à 300 DPI</th><th>Usage</th></tr>
<tr><td>10×15 cm (4×6 in)</td><td>1200×1800</td><td>Carte, petit cadre</td></tr>
<tr><td>20×25 cm (8×10 in)</td><td>2400×3000</td><td>Cadre, cadeau</td></tr>
<tr><td>A4 (21×29,7 cm)</td><td>2480×3508</td><td>Affiche, page d’album</td></tr>
<tr><td>A3 (29,7×42 cm)</td><td>3508×4961</td><td>Grande affiche</td></tr>
</table></div>
<p>Pour un très grand format regardé de loin, comme une affiche au mur, une résolution un peu inférieure reste acceptable, mais 300 DPI garantit le meilleur résultat.</p>
<h2>Préparer le collage pour l’impression</h2>
<ol class="checks">
<li><b>Choisissez la proportion du tirage dès le départ.</b> Un 10×15 cm est en 2:3 ; un A4 ou un A3 en proportion √2, proche de 5:7.</li>
<li><b>Utilisez des photos d’origine.</b> Les photos récupérées dans une messagerie sont souvent compressées et petites.</li>
<li><b>Gardez une marge.</b> Laissez quelques millimètres autour du texte et des visages : l’imprimeur peut rogner les bords.</li>
<li><b>Évitez les textes trop fins.</b> Une police très fine et petite peut disparaître à l’impression.</li>
<li><b>Éclaircissez légèrement.</b> Les tirages paraissent souvent un peu plus sombres qu’un écran rétroéclairé.</li>
</ol>
<h2>Exporter pour l’impression dans l’appli</h2>
<ol>
<li>Ouvrez votre collage et touchez <b>Exporter</b>.</li>
<li>Dans <b>Format</b>, choisissez <b>PDF</b> pour un imprimeur ou un document, <b>PNG</b> ou <b>JPEG</b> avec une qualité élevée pour un laboratoire photo.</li>
<li>Dans <b>Taille</b>, choisissez une grande taille : <b>Élevé · 1728×2160</b> pour un petit tirage, <b>4K</b> ou plus pour un A4 ou un A3. Collage Builder exporte de 1080 px jusqu’en 8K ; au-delà de 2160 px, il faut Pro.</li>
<li>Montez le curseur <b>Qualité</b>.</li>
<li>Touchez <b>Impression</b> pour imprimer directement, ou enregistrez le fichier pour l’envoyer à un service d’impression.</li>
</ol>
<h2>PDF, JPEG ou PNG ?</h2>
<div class="table-scroll"><table>
<tr><th>Format</th><th>Avantage</th><th>Pour</th></tr>
<tr><td>PDF</td><td>Mise en page conservée, accepté par les imprimeurs</td><td>Affiches, cartes, pages d’album</td></tr>
<tr><td>JPEG</td><td>Fichier léger, universel</td><td>Tirages photo en laboratoire</td></tr>
<tr><td>PNG</td><td>Sans perte, texte très net</td><td>Collages avec beaucoup de texte</td></tr>
</table></div>
<h2>Le choix du papier</h2>
<p>Le papier brillant donne des couleurs éclatantes mais reflète la lumière, ce qui gêne derrière une vitre. Le papier mat ou satiné convient mieux aux collages encadrés et aux photos en noir et blanc. Pour un collage avec beaucoup de blanc, un papier bien blanc évite l’effet jauni. En cas de doute, faites d’abord un petit tirage d’essai avant d’imprimer un grand format.</p>
<h2>Imprimer chez soi ou en laboratoire</h2>
<p>Une imprimante domestique suffit pour une carte ou un essai. Pour un cadeau ou une affiche, un laboratoire photo ou un service d’impression en ligne offrira des couleurs plus fidèles et un papier de meilleure qualité. Vérifiez les dimensions demandées par le service et exportez exactement à ce format pour éviter un recadrage automatique.</p>""",
     faq=[("Quelle résolution pour imprimer un collage en A4 ?", "2480×3508 px, ce qui correspond à 300 DPI. Pour un A3, visez 3508×4961 px."),
          ("Pourquoi mon tirage est-il plus sombre que l’écran ?", "Un écran est rétroéclairé, pas le papier. Éclaircissez légèrement le collage avant l’impression et faites un tirage d’essai."),
          ("Vaut-il mieux exporter en PDF ou en JPEG ?", "Le PDF convient aux imprimeurs et aux affiches ; le JPEG en haute qualité est le plus courant pour les laboratoires photo.")],
     related=["collage-sizes-for-social-media", "family-collage", "scrapbook-collage"]),

dict(key="choosing-photos-for-a-collage", kind="k3", lang="fr", path="/fr/guides/choisir-photos-collage/",
     title="Bien choisir les photos d’un collage : la méthode simple",
     desc="Comment choisir les photos d’un collage : photo vedette, variété des cadrages, netteté, couleurs, orientation, nombre idéal. Une méthode simple pour trier vite.",
     h1="Comment choisir les photos d’un collage",
     intro="Un bon collage commence bien avant la mise en page : il se joue au moment du tri. Voici une méthode pour sélectionner rapidement les bonnes photos.",
     img="smart",
     body="""<h2>Pourquoi le tri compte autant</h2>
<p>La plus belle mise en page ne sauvera pas une sélection confuse. Trop de photos, des doublons, des images floues ou des couleurs qui jurent entre elles : c’est ce qui rend la plupart des collages brouillons. À l’inverse, une sélection resserrée et cohérente donne un résultat soigné, même dans une grille très simple.</p>
<h2>La méthode en cinq passes</h2>
<ol class="checks">
<li><b>Première passe : tout ce qui compte.</b> Parcourez la galerie et marquez en favori toutes les photos liées au sujet.</li>
<li><b>Deuxième passe : les doublons.</b> Pour chaque scène, ne gardez que la meilleure prise.</li>
<li><b>Troisième passe : la netteté.</b> Zoomez sur les yeux et le sujet principal ; écartez les photos floues, sauf si l’émotion l’emporte.</li>
<li><b>Quatrième passe : la variété.</b> Vérifiez que vous avez des plans larges, des plans moyens et des gros plans.</li>
<li><b>Cinquième passe : la vedette.</b> Désignez la photo la plus forte, celle qui occupera la plus grande case.</li>
</ol>
<h2>Combien de photos ?</h2>
<div class="table-scroll"><table>
<tr><th>Usage</th><th>Nombre conseillé</th></tr>
<tr><td>Story, carte, couverture</td><td>1 à 4</td></tr>
<tr><td>Publication dans le fil</td><td>4 à 9</td></tr>
<tr><td>Récapitulatif d’un voyage ou d’une année</td><td>9 à 12</td></tr>
<tr><td>Grande affiche imprimée</td><td>20 à 100</td></tr>
</table></div>
<p>Plus le collage est vu en petit, moins il doit contenir de photos. Sur un téléphone, au-delà de neuf images, chacune devient minuscule.</p>
<h2>Les critères qui font la différence</h2>
<h3>La lumière et les couleurs</h3>
<p>Des photos prises sous la même lumière vont naturellement ensemble. Si vous mélangez intérieur jaune et extérieur bleuté, prévoyez de corriger la chaleur ou d’unifier avec un filtre.</p>
<h3>L’orientation</h3>
<p>Notez la proportion de photos verticales et horizontales. Une mise en page doit en tenir compte : forcer une photo paysage dans une case très haute coupe une grande partie de l’image.</p>
<h3>Les visages</h3>
<p>Un collage de personnes fonctionne mieux quand les visages sont visibles et assez grands. Écartez les photos où quelqu’un a les yeux fermés ou est coupé par le bord.</p>
<h3>Le rythme</h3>
<p>Alternez moments calmes et moments animés, personnes et décors. C’est ce qui donne envie de regarder chaque case.</p>
<h2>Se faire aider par l’appli</h2>
<p>Si le tri vous paraît fastidieux, Smart Collage peut prendre le relais pour la mise en page. Dans Collage Builder, touchez <b>Essayer</b> dans l’encart <b>Collage intelligent</b> de l’accueil et sélectionnez vos photos : l’appli mesure sur votre appareil les visages, les sujets, la netteté, l’orientation et les couleurs, puis classe des designs selon leur adéquation. Les photos les plus nettes et les mieux cadrées vont naturellement aux cases importantes. Touchez <b>Aléatoire</b> pour d’autres propositions, ou <b>Utiliser le meilleur</b> pour ouvrir le design en tête.</p>
<h2>Une question de droits et de respect</h2>
<p>Utilisez uniquement des photos que vous avez le droit d’utiliser. Si d’autres personnes apparaissent, en particulier des enfants, demandez leur accord ou celui de leurs parents avant de publier. Et dans le doute, une photo gênante a toujours sa place… dans la galerie, pas dans le collage.</p>""",
     faq=[("Combien de photos mettre dans un collage Instagram ?", "Entre quatre et neuf pour une publication dans le fil. Au-delà, chaque photo devient trop petite sur un téléphone."),
          ("Peut-on garder une photo un peu floue ?", "Oui si elle porte une émotion forte, mais placez-la dans une petite case et réservez les grandes cases aux photos nettes."),
          ("Comment mélanger photos verticales et horizontales ?", "Choisissez une mise en page qui combine cases hautes et cases larges, ou laissez Smart Collage proposer des designs selon l’orientation de vos photos.")],
     related=["collage-design-tips", "smart-collage", "how-to-make-a-photo-collage"]),

dict(key="collage-design-tips", kind="k3", lang="fr", path="/fr/guides/conseils-design-collage/",
     title="Conseils de design pour un collage photo réussi et harmonieux",
     desc="Conseils de design pour réussir un collage photo : hiérarchie, espacement, alignement, couleurs, typographie et filtres, plus les erreurs à éviter.",
     h1="Dix conseils de design pour un collage réussi",
     intro="Ce qui distingue un collage soigné d’un collage brouillon tient souvent à quelques règles de design. Les voici, avec la façon de les appliquer concrètement.",
     img="fashion",
     body="""<h2>Les dix règles</h2>
<ol class="checks">
<li><b>Créez une hiérarchie.</b> Une photo nettement plus grande que les autres donne un point d’entrée au regard. Sans vedette, tout se vaut et rien ne ressort.</li>
<li><b>Laissez respirer.</b> Un espacement régulier et des marges autour du collage le rendent plus lisible et plus élégant.</li>
<li><b>Alignez.</b> Même dans un collage libre, quelques bords alignés suffisent à donner une impression d’ordre.</li>
<li><b>Limitez la palette.</b> Trois à cinq couleurs dominantes, reprises des photos, pour le fond, le texte et les stickers.</li>
<li><b>Unifiez la retouche.</b> Un même filtre à faible intensité relie des photos prises dans des conditions différentes.</li>
<li><b>Deux polices au maximum.</b> Une pour le titre, une pour le reste. Une police très décorative ne se lit qu’en grand.</li>
<li><b>Variez les cadrages.</b> Plan large, plan moyen, gros plan : le contraste d’échelle crée du rythme.</li>
<li><b>Orientez les regards.</b> Placez les personnes de façon à ce qu’elles regardent vers le centre du collage plutôt que vers l’extérieur.</li>
<li><b>Évitez les coupes malheureuses.</b> Pas de visage tranché par un bord, pas de tête coupée au niveau du menton.</li>
<li><b>Simplifiez.</b> En cas de doute, retirez une photo ou un sticker. Le collage gagne presque toujours en clarté.</li>
</ol>
<h2>Espacement et coins : quel effet ?</h2>
<div class="table-scroll"><table>
<tr><th>Réglage</th><th>Effet</th><th>Idéal pour</th></tr>
<tr><td>Sans espacement</td><td>Mosaïque dense, énergique</td><td>Beaucoup de photos, récapitulatifs</td></tr>
<tr><td>Espacement fin blanc</td><td>Propre, aéré</td><td>La plupart des collages</td></tr>
<tr><td>Espacement large et marges</td><td>Galerie, tirage encadré</td><td>Peu de photos fortes, impression</td></tr>
<tr><td>Coins arrondis</td><td>Doux, ludique</td><td>Enfants, famille, animaux</td></tr>
<tr><td>Coins droits</td><td>Sobre, graphique</td><td>Mariage, déco, portfolio</td></tr>
</table></div>
<h2>Le fond et la couleur</h2>
<p>Le blanc met en valeur les couleurs et donne un rendu net. Le noir rend l’ensemble plus spectaculaire, idéal pour des photos de soirée. Une couleur tirée d’une des photos, par exemple le bleu de la mer ou le rose d’une robe, relie tout le collage. Un fond papier texturé, enfin, apporte de la chaleur aux collages souvenirs.</p>
<h2>Le texte</h2>
<p>Un titre court vaut mieux qu’une longue phrase. Placez-le sur une zone calme de la photo ou sur le fond, jamais sur un visage. Vérifiez la lisibilité en regardant le collage en petit, comme dans un fil d’actualité : si le texte ne se lit plus, agrandissez-le ou supprimez-le.</p>
<h2>Appliquer ces conseils dans l’appli</h2>
<p>Dans Collage Builder, les réglages de la grille permettent de jouer sur l’espacement, les marges et les coins arrondis. En mode Libre, les repères d’alignement et le magnétisme aident à aligner les éléments, et les calques à gérer les superpositions. Pour la retouche, l’outil <b>Ajuster</b> corrige exposition, contraste, chaleur, hautes lumières et ombres, tandis que <b>Filtres</b> propose des filtres comme <b>Clean</b>, <b>Golden</b>, <b>Nordic</b> ou <b>Mono</b>, avec un curseur <b>Intensité</b>. Si vous manquez d’inspiration, les styles de Smart Collage, de Minimal à Cinéma, montrent des compositions toutes faites que vous pouvez ensuite ajuster.</p>
<h2>Les erreurs les plus fréquentes</h2>
<ul>
<li><b>Trop de photos</b> pour un collage vu sur téléphone.</li>
<li><b>Des filtres différents</b> sur chaque photo.</li>
<li><b>Des stickers partout</b> pour combler les vides.</li>
<li><b>Un texte illisible</b> posé sur une zone chargée.</li>
<li><b>Un mauvais format</b> qui entraîne un recadrage par la plateforme.</li>
</ul>
<p>Avant d’exporter, prenez du recul : regardez le collage en miniature, puis en grand. S’il fonctionne dans les deux cas, il est prêt.</p>""",
     faq=[("Quelle couleur de fond choisir pour un collage ?", "Le blanc est le choix le plus sûr. Le noir convient aux photos de soirée, et une couleur tirée des photos donne de l’unité."),
          ("Faut-il mettre de l’espace entre les photos ?", "Un espacement fin rend la plupart des collages plus lisibles. Sans espacement, on obtient une mosaïque dense, adaptée aux grands nombres de photos."),
          ("Combien de polices utiliser ?", "Deux au maximum : une pour le titre, une pour les textes secondaires.")],
     related=["choosing-photos-for-a-collage", "freestyle-collage", "photo-grid"]),
]
