<h1 align="center">
  <img src="./assets/images/github/header.gif" alt="New Spotify Release" />
</h1>
<img src="./assets/images/github/star.gif" alt="star" />

---

# Spotify+ — Hub de Pierre

**PWA sans backend** : elle scanne tes artistes Spotify suivis, détecte leurs nouvelles sorties et garde tout **sur l'appareil** (SQLite + IndexedDB). Autour de la musique, un **hub perso** de modules activables.

👉 **https://pierre-portfolio.github.io/NewSpotifyRelease/** — rien à installer, tout est statique sur GitHub Pages.

> ⏱️ La première ouverture après une mise à jour prend quelques secondes (« Préparation du Hub… »), les suivantes sont instantanées. Sur réseau lent, la copie locale s'ouvre au bout de 1,5 s et un bandeau propose de recharger si une nouvelle version arrive.

> 💬 Chaque bouton s'explique : **survol** à la souris = infobulle immédiate ; sur mobile, **appui de 3 s** = infobulle, sans déclencher le bouton.

---

## Musique

- Connexion **OAuth PKCE** 100 % client. Chaque artiste suivi est scanné depuis **sa propre date de dernier scan** ; la première fois, il rapporte **toute sa discographie** (et compte pour autant d'artistes qu'il a lu de pages).
- **Quota de 100 artistes / 25 h glissantes** (chaque unité expire seule 25 h après ; bouton 🐢 Scrapping Lent = requêtes une par une, 0,4 s entre deux ; ⚡ Scrapping Violent = sans pause, plus rapide mais risque de 429), artistes scannés dans l'ordre de tes abonnements (au début de chaque boucle, 🎤 Artistes suivis liste aussi ceux jamais scannés), pause / reprise, plus aucune requête vers Spotify pendant 24 h dès la première limite (429), lecteur compris (À propos → 🔄 Réinitialiser le quota 24h lève ce blocage). **Scraping automatique** au lancement (À propos → ⏰ Lancement automatique).
- **Feed** jusqu'à 1000 titres, filtres et tri sur toute la base. Clic = lecture, **×** = retiré, compté écouté seulement s'il était en lecture (↩ Annuler 5 s), **❤** = like. Fin de titre ⇒ marqué écouté + **auto-avance**, sans voler une lecture lancée ailleurs.
- **🚗 Mode Voiture** (lecteur réduit à droite du ❤ ; à la verticale entre 🔁 et ⌄) : chaque clic avance d'un cran. 🔵 Bleu : page ouverte, tout changement fait sur l'autoradio (suivant, précédent, retour au début, saut) = flèche droite du site ; pause ignorée ; vérifie la lecture chaque seconde. 🔴 Rouge 5 → 10 → 15 : titre suivant automatique toutes les 5 / 10 / 15 s, démarré à 33 % (rien en pause) ; un clic de plus coupe ; passer de l'horizontale à la verticale coupe le rouge (le relancer à la verticale reste possible).
- **Découvertes de la semaine** : bouton violet dans ⚙ Scraping, ou simplement **lancer la playlist** — le Hub range ses titres dans « En attente ».
- **🎵 Musique Spotify** : tous les titres de tes playlists (un sous-collapse par playlist), mis à jour à chaque analyse 🔀 Delta. Note chaque titre de 0 à 10 : touche **NA** pour ouvrir les étoiles. Les notes sont sauvegardées.
- **💿 Musique locale** : importe tes fichiers audio (un par un ou un dossier) ; ils sont copiés sur l'appareil et se lisent hors ligne, sans Spotify. Pas dans les sauvegardes (trop lourds).
- **🎤 Artistes suivis & Delta** (dernier collapse) → filtre **🧹 Tri des Following** :
  - **🔀 Delta** : ▶ Analyser, artistes suivis sans titre rangé (⊘ pour te désabonner), artistes présents chez toi mais non suivis (➕).
  - **📦 Playlists, IA & exports** : likes absents de tes playlists (Delta Playlist), 🤖 10 artistes + 10 titres suggérés par l'IA. **🎤 Télécharger mes artistes suivis** : la liste complète en .txt, sans lancer l'analyse (base locale si Spotify ne répond pas). **❤ Télécharger mes titres likés** : tous tes likes en .txt (artiste, titre, durée, lien), gardés à chaque analyse Delta et téléchargeables à tout moment, même hors ligne. L'un comme l'autre reporte dans 🎤 Artistes suivis les (dés)abonnements faits dans Spotify.
  - Autres collapses du Tri : artistes sans sortie depuis N ans (🔎 cherche sur Spotify les dates manquantes) et sans titre liké depuis N ans (coche « ❤ Remplir Last son liké ? » dans Delta avant l'analyse), et nombre de titres likés par artiste, du moins liké au plus liké (mis à jour à chaque Delta), et **👂 nombre d'auditeurs par mois**, du plus petit au plus grand (au-dessus de 500 000, mis à jour 1×/jour par le scraping ; en dessous, relevé fait à la main, daté). Rien n'est automatique : ⊘ te désabonne, ↺ annule. Les artistes sans nom (compte supprimé) sont retirés.
- Se désabonner d'un artiste (⊘ dans 🎤 Artistes suivis ou dans Delta) ne l'efface jamais : il reste marqué **⊘ Désabonné** et, si tu te réabonnes, repart de sa dernière date.

---

## Les autres modules

| Module | Ce qu'il fait |
|---|---|
| **📰 Actu** | Résumé IA des dernières 24 h (refait à chaque arrivée dans Actu, heure du dernier résumé à côté du 🤖), actualité par rubrique, **Bug & pannes** (état officiel, sinon pastille déduite des signalements, sinon test direct du site depuis ton appareil — ce n'est pas une panne confirmée), **🐂 BullRun** (Crypto Bubbles, calendrier macro de la semaine, Rainbow Chart du bitcoin…), **🗺️ Cartographie** (aurores boréales en direct, séismes, électricité au quart d'heure (CO₂, mix, régions), commune, air, eau, pollens, conflits, jusqu'où en train en 5 h, tournages, ombre des bâtiments à toute heure, orbites, transports IDF… chaque fiche repliée ne charge rien), fuites de données, vidéos de tes abonnements YouTube (trait rouge « Fin des nouveautés ») |
| **🔔 Alertes** | Échéances par rubrique, récurrences, calendrier, et trois listes libres : **Mes rappels**, **Mes garanties**, **Mes anniversaires** (saisis en JJ/MM, prévenus le jour J et 3 jours avant). Dates choisies au calendrier du téléphone (comme la pesée de Santé), heure optionnelle tapée au clavier (930 = 09:30). Une alerte proche devient une tâche To do, qui suit la date si on la repousse |
| **🔌 API** | Toutes les API du Hub, saisie des clés, compteur d'appels, export JSON |
| **🏷️ Bon Plan** | Bons plans Dealabs et Le Dénicheur, recherche d'un produit ou d'un jeu, favoris re-cherchés 1×/jour à l'ouverture (pop-up si le prix baisse ou passe sous ta cible, + tâche To do), jeux offerts et promos PC (Steam, Epic, CheapShark), liste de souhaits Steam, astuces |
| **🗃️ Collection** | Cartes Pokémon & Magic, Displate, Funko Pop, jeux, pierres, montres, vins. Une seule barre : taper filtre, ⏎ cherche au catalogue. Magic : **import CSV** ManaBox / Delver Lens (les `.backup` / `.dlens` ne sont pas lisibles), cote Cardmarket, 🧙 **Deck Magic** : décris un deck (thème, tribu, couleurs à cocher, « commander »), 3 decks sont construits sur l'appareil avec tes cartes (×1 chacune), l'IA les commente en parallèle ; boutons 🧠 stratégie, 🖼️ cartes, 📜 liste, 📊 stats, ☆ sauvegarder (1re fois : lecture Scryfall de la collection, gardée ensuite), 🎲 **Cube** : un thème + une taille (180/360/540) ⇒ un cube équilibré avec tes cartes françaises (liste, images, copie, .txt), 🃏 analyse de ce qu'il manque à une extension. Chaque carte affiche sa **langue** (FR/EN, « ? » = inconnue jusqu'au prochain import CSV Magic ; Pokémon : bouton EN/FR de la barre pour les prochains ajouts). Cartes rangées par extension (`12 / 102`), une ouverte à la fois, manquantes en grisé en option |
| **📇 Contact** | Carnet d'adresses **chiffré** (son propre mot de passe, reverrouillé après 10 min) : collapses 📞 Téléphone, 📸 Instagram, 👻 Snapchat, 📘 Facebook — une fiche par personne, présente dans chaque réseau où elle a une coordonnée —, recherche, favoris, groupes. Un tap pour appeler, SMS, WhatsApp, profil ou e-mail ; anniversaires à venir (🔔 → Alertes). Import depuis le téléphone (Chrome Android) ou d'un `.vcf`, export `.vcf` ; restaurer une sauvegarde **fusionne** le carnet. ⚠ Mot de passe oublié = carnet perdu |
| **💼 Emploi** | Critères de l'emploi rêvé → offres de 6 sources filtrées puis classées par l'IA ; recherche en une phrase possible. 🔎 = recherche approfondie (jusqu'à 10 pages Adzuna par métier × lieu, ~2 min ; clé Adzuna gratuite indispensable pour la France) |
| **📈 Finance** | Cours en Light / Full avec **relevé quotidien automatique** ; sous PEPE, **🐸 PepeWatch** : PEPE obtenus en convertissant ton BTC (frais inclus), prix PEPE à attendre pour l'objectif, notification « CONVERTIR » quand il est atteint (⚙️ BTC, objectif, frais) ; calculette ; **Finance** = Mes Actifs (ton classeur **Finance.xlsx** du Google Drive, ou un Google Sheets « Finance » ; ses onglets Displate / Pop / Montre remplissent 🗃️ Collection dès qu'il change ; graphiques repris du classeur : revenus (hors ventes de placements) / dépenses (prêt immo à part), dépenses par groupe, pyramide réel vs cible, gains par actif, appartement et amortissement) ; **Prévision** = scénario budgétaire : trésorerie de départ, matelas de sécurité, rentrées et dépenses datées (ponctuelles ou tous les 1 / 3 / 6 / 12 / 24 mois) sur 3 mois → 5 ans : solde jour par jour, point bas, **combien placer aujourd'hui ou chaque mois** sans passer sous le matelas, plan mois par mois. Plusieurs scénarios comparables (⧉ pour tester « et si… »), grosses dépenses à provisionner, simulateur de prêt immo, échéances reprises d'Alertes, 📥 trésorerie reprise de Mes Actifs, analyse IA et saisie en une phrase ; 📊 Générer = fichier CSV téléchargé + copie Google Sheets dans Drive (HUB_Pierre/Finance), 3 derniers dans 🕘 Historique |
| **🧊 Frigo** | Contenu + péremptions, photo → ingrédients, recettes par IA (🛒 leurs ingrédients vont à la Liste de course, 💾 les garde dans Recette ; toutes les IA du module API servent, pas seulement Gemini), collapse **📖 Recettes** : celles de ton carnet faisables avec ce qu'il y a, ingrédients et préparation sur place ; un aliment qui périme dans 2 jours ou moins devient une tâche To do (retirée quand tu l'enlèves du frigo) |
| **💞 Goûts** | « Passion commune » : vos goûts en commun, en cartes photo à noter de 1 à 5 chacun en swipant (Wikipédia / Wikimedia Commons, affiches TMDB, jamais enregistrées ; 🔄 sur la carte pour une autre photo) : 250 ingrédients, 250 plats, 100 boissons, 100 destinations (pays, ni la France ni les pays dangereux), 300 **activités de couple** (cadeaux & attentions et vie à deux compris), **👶 prénoms d'enfant** (95 garçons, 105 filles, prénoms français) et **📺 séries vues à deux** (tirées de TV Time : seulement celles que vous avez vues tous les deux). « 💞 Match ! » quand vous aimez tous les deux. La première fois, le module demande qui tu es : toi à gauche, l'autre à droite. **📤 Exporter / 📥 Importer** sous les avatars : chacun note sur son téléphone et envoie ses notes (et sa liste TV Time) à l'autre, par message ou fichier. **Voir les points communs** : compatibilité, ce que vous adorez, détestez ou qui vous divise, paquet par paquet (🎲 « Ce week-end, on fait… », « Notre prochain voyage… »), repas pour deux proposés par l'IA (🛒 vers la Liste de course). **🎯 Action concrète** : défi découverte de la semaine, repas avec le Frigo, restos des cuisines que vous aimez autour de vous (OpenStreetMap), séries à découvrir proposées par l'IA (ni dans ta liste ni dans la sienne, ➕ « À voir » dans TV Time). À l'approche de l'anniversaire de l'un de vous, Alertes affiche ses cadeaux préférés |
| **🏛️ Histoire** | Ville + photo → l'IA identifie l'œuvre et la raconte, fil de questions |
| **🤖 IA** | **« ✨ Demander à l'IA »** (accueil) : tu écris ou dictes ce que tu veux faire, l'IA prépare, **tu vois l'aperçu et tu valides**. 5 actions et 1 suppression max par demande, 10 dernières demandes annulables. Jamais : Mot de passe, Contact, API, notes cryptées |
| **🎮 Jeux** | 26 mini-jeux (2048, Dobble à deux en 5 modes, Doodle Jump (mode Chaos : biomes, coffres, boss), Motus, TierList (images, ou 📺 tes séries TV Time rangées de S à D selon ta note), Osu, Puissance 4…), tous hors ligne, plus **Flip 7**, le tableau des scores de la partie de cartes (export CSV) |
| **🗺️ Maps** | Historique Google Timeline sur une carte, et **📸 Trouver un lieu par photo** : 1 à 4 photos → coordonnées et lien Google Maps (position GPS de la photo si elle l'a gardée, sinon estimation de l'IA avec sa confiance) |
| **🌤️ Météo** | 3 lieux, prévisions 3 ou 7 jours, **notification de pluie dans les 2 h** ; pluie prévue entre 8 h 30 et 10 h ou 17 h et 18 h ⇒ tâche « parapluie » dans To do |
| **🔐 Mot de passe** | Coffre chiffré (AES-GCM, PBKDF2 600 000), espaces **Perso / Pro**, criticité, expiration, verrouillage après 10 min. **🩺 Check-up** : réutilisations, faiblesses, fuites connues (seuls 5 caractères de l'empreinte sortent), sites piratés, puis un **graphe** (couleur = problème, contour = criticité, traits = mots de passe partagés ou variantes, regroupés par email ou par priorité), repris dans Stats. **✉ Connexion par mail** (sous le titre) : compte sans mot de passe, relié à la boîte qui reçoit le lien ; à côté, **🔗 Associé à l'adresse mail** : compte avec mot de passe rattaché à une adresse (celle qui le réinitialise), retrouvé par le filtre Email. ⚠ Mot de passe maître oublié = coffre perdu |
| **🗒️ Note** | Notes libres + espace **crypté**, notes vocales et photos jointes |
| **📖 Recette** | Carnet de recettes **permanent** rangé en listes (Entrées, Plats, Desserts, Apéro, Petit-déj, Boissons, Sauces + tes listes perso), étiquettes (végé, rapide…), ⭐ favoris et note, recherche par nom ou ingrédient. Ajout : un nom de plat ou une recette collée (l'IA la met en fiche), **🧊 une idée avec mon frigo**, ou à la main. Fiche : portions recalculées, 🧊 ce qui est déjà au frigo (⏳ ce qui périme), **👨‍🍳 pas à pas** (écran allumé) avec **⏲ minuteur**, 🛒 ce qui manque → Liste de course, 🍎 une portion → Santé, 📤 partage (relu sans IA sur l'autre téléphone). 🎲 « On mange quoi ? ». 💾 depuis le Frigo, la Liste de course et Goûts |
| **♻️ Revente** | Annonces Vinted / Leboncoin / eBay rédigées par l'IA ; bouton **🏷️** sur une fiche Vêtement ou Collection = brouillon d'annonce prérempli (une alerte le confirme avant) |
| **🩺 Santé** | Calories (Open Food Facts, IA, photo d'assiette ou d'addition), macros, favoris, repas corrigeables, **séances de sport** (capture Strava lue par l'IA) qui relèvent l'objectif du jour, pesées détaillées, **📉 prévision** de perte de poids ; **🧊** sur un repas = il vient du frigo : l'aliment choisi est retiré du Frigo (retoucher 🧊 le remet) ; tes trajets à pied / vélo du jour importés dans **Maps** sont proposés comme séances (+) ; **💡 Idée de plat** : l'IA propose un plat (photo, ingrédients, recette à la demande), tu acceptes ou refuses en disant pourquoi ; les idées suivantes suivent pour moitié tes avis, pour moitié tes notes de Goûts |
| **🏋️ Sport** | 70 exercices illustrés par groupe musculaire, planches gardées sur l'appareil (hors ligne) |
| **✅ To do** | 8 rubriques (quotidien → un jour, + à deux), puis la **🛒 Liste de course** : à la main ou par l'IA (un plat ⇒ ses ingrédients avec rayon et marques), tag 🧂 généraliste / 🍽️ repas, chance de le trouver en petite, moyenne ou grande surface (« je vais en… » signale ce qui risque de manquer), regroupée par rayon, magasin ou repas, budget estimé ; on barre (✓ caddie, 🏠 déjà à la maison), 🗑 supprime (↩ possible), 🏁 « J'ai fini mes courses » retire les barrés ; 📖 lien vers la recette, ⭐ habituels, historique, 📤 envoi ; **chaque alerte datée s'y affiche** dans la rubrique de son échéance. **Double tap** sur une tâche = 📍 Massy → 💼 Travail → 🏃 Sport → sans tag. Le bouton à gauche du ♻️ change la vue : **🏷️ Toutes** (défaut) → **⏳ Sans alertes** (alertes du mois seulement) → Travail → Massy → Sport. **↳** (à gauche de l'étoile) = ajouter des sous-tâches, cochables. ♻️ = 3 dernières supprimées. Le Quotidien se coche depuis Santé (pesée, repas, course) |
| **🎬 TV Time** | Séries et films (TMDB), chaînes YouTube (onglets YT / Short ; sous « Vus », 🔔 abonnements YouTube non suivis ici et 🔕 chaînes suivies sans abonnement), livres ; lecteur plein écran avec résumé IA (🙈 sur un Short : passer au suivant sans le marquer vu) ; ⭐ note de 1 à 10 sur la fiche d'une série ; 🔔 « Suivre cette série » = tâche et notification la veille d'un épisode ; 🧩 extension navigateur [YouTube → TV Time](extension/) (dossier `extension/`, à charger dans Chrome) : les vidéos vues sur le PC (25 %, ✨ résumé IA ou clic sur « Résumer avec Gemini » d'une autre extension) sont cochées ici via Google Drive (à connecter dans À propos) |
| **👕 Vêtement** | Garde-robe détaillée (coupe, ressenti, tag 👔), photos sur Google Drive **gardées sur l'appareil**, recherche par image, **📏 Mes tailles** avec conseil IA |
| **📊 Stats** | Écoutes, tâches, séries, poids, alertes, jeux, API ; volet 🏋️ Sport pour tes chronos de course ; 🔑 graphe de santé des mots de passe (coffre déverrouillé) |

---

## Configuration

Tout marche sans configuration, sauf les services tiers. **Les clés restent sur l'appareil**, aucune n'est dans le code.

| À renseigner | Où | Pour quoi |
|---|---|---|
| Compte Spotify | Bouton vert de connexion | Musique |
| Clés TMDB / YouTube | TV Time (⚙) ou module API | Séries, films, chaînes |
| Clé Gemini (+ Groq, OpenRouter, Mistral…) | Module API | Toutes les IA |
| SteamID64 (+ clé Web API) | Bon Plan ou module API | Steam |
| Twelve Data, Alpha Vantage | Module API | Actions et matières premières |
| Token GitHub **fine-grained** « Dependabot alerts » en lecture | Module API | Failles de tes dépôts |
| Client ID pCloud | À propos | Sauvegarde pCloud |

**Bon à savoir**
- **403 à la connexion Spotify** : ton compte doit figurer dans *User Management* du [Dashboard développeur](https://developer.spotify.com/dashboard). **📴 Continuer sans Spotify** ouvre le hub sans la musique.
- **Google Drive** se connecte en pop-up ; depuis l'**app installée** ça échoue : connecte-toi une fois depuis un onglet Chrome normal. YouTube a sa propre connexion.
- **Autorisations** au même endroit : À propos → 🔐 Autorisations (cocher accorde, décocher retire).
- **Tes clés ne passent jamais par un relais public**, sauf si tu coches « Relais publics pour les clés » (module API).
- **Ordre des IA** : À propos → 🤖 Ordre des IA. Une IA qui ne répond plus passe la main à la suivante (badge orange **⤵ Gemini → Groq**).
- **Stockage saturé ?** À propos → 📦 Limite data montre le poids de chaque module.
- **Liens entre modules** : À propos → 🔗 Liens modules, graphe des échanges (touche une bulle ou un trait, fais glisser une bulle pour la déplacer ; tous les modules y sont à l'ouverture, même désactivés ; 👁 Bulles en masque ou réaffiche avec leurs liens).
- **Quoi de neuf ?** À propos → 📋 Release note : les 5 dernières versions et ce qu'elles changent.

---

## Sauvegarde & données

- Export / import JSON, complet ou par section ; **Dropbox, Google Drive, pCloud** en un bouton ; **sauvegarde Dropbox quotidienne** optionnelle (À propos → ⏰ Lancement automatique), faite par l'**appareil par défaut** choisi dans la Configuration générale.
- **Chiffrées par défaut** avec le **mot de passe maître du coffre 🔑** (rien n'est demandé à l'export ni à la restauration, Dropbox comprise, sur un appareil où le coffre a été déverrouillé une fois ; ailleurs, tape ce mot de passe). ⚠ Oublié = sauvegarde illisible.
- La restauration **fusionne** : les compteurs au maximum (jamais doublés), et elle te prévient si le stockage est plein. Exception : **Musique** et **TV Time** sont **remplacés** par le contenu du fichier. Photos et caches ne sont pas embarqués.

---

## Technologies

React 18, sql.js (SQLite WASM), Leaflet et polices auto-hébergés dans `vendor/` ; Babel Standalone (version épinglée + SRI) seulement à la première ouverture d'une version. CSP verrouillée, IndexedDB, GitHub Pages : aucun serveur. Toute l'app tient dans `index.html` ; `data/` est pré-rempli par GitHub Actions. Doc technique : `CLAUDE.md`.

<img src="./assets/images/github/UI.png" alt="Aperçu Spotify+" />

## Auteur

- [Pierre-Portfolio](https://github.com/Pierre-Portfolio/)
