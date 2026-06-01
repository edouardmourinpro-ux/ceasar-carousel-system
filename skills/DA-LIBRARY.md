# DA Library — Directions Artistiques carousel Ceasar.ai

Ce document définit les **Directions Artistiques (DA)** disponibles pour la skill `/ceasar:carousel-preprod`. Chaque DA est un système complet : palette, typographie, layout, structure narrative, ton copywriting, type d'imagerie. Le but est de pouvoir **tester différentes DA** sans réinventer la roue à chaque fois, et d'avoir une bibliothèque qui s'enrichit.

**À l'étape 1 du workflow preprod, toujours demander à l'utilisateur quelle DA appliquer** — défaut : DA-01.

---

## DA-01 — "Editorial Cream"

**Inspiration source :** `@tenfoldmarc` (Instagram). Style agence éditoriale premium.

### Quand utiliser
- Carousel **éducatif structuré** : framework, méthode, X piliers, X erreurs
- 5 à 7 slides
- Sujet où on enseigne une compétence ou un système

### Système visuel
- **Background** : cream papier #F5F0E5 avec grain/grid subtil très léger
- **Frame technique constant** sur slides 2-N (équerres rouges aux 4 coins) :
  - Haut-gauche : `@handle` du créateur
  - Haut-droite : indicateur page `02/06` style
  - Bas-gauche : `BRAND • TOPIC` en small caps tracking large
  - Bas-droite : `SWIPE →` ou `END →` sur la dernière
- **Petit trait horizontal rouge** sous le label de slide (signature visuelle)

### Palette
| Rôle | Couleur |
|---|---|
| Background | `#F5F0E5` cream |
| Primary text | `#0F0F0F` noir |
| Accent | `#E55B3C` rouge-orangé |

### Typographie
- **Title heavy** : sans-serif condensed lourd (Druk Wide Bold, ou fallback Anton/Bebas Neue), un mot-clé toujours **en rouge**
- **Italic serif rouge** : Playfair Display Italic — utilisé sur **les mots émotionnels** uniquement (1 ou 2 mots par slide max). Ex : promesse, résultat final, transformation
- **Body** : Inter weight 700-900 noir, petit (~22-28px), uppercase ou title case selon

### Structure narrative (template uniforme)
1. **Slide 1 — Hook** : photo réelle punchy (fisheye, contraste fort, sujet 3D ou character). Titre énorme 3-4 lignes avec un mot **en accent rouge**. Format : `[Sujet] [Verbe agressif] [Objet]. [Sub-promise]`
2. **Slides milieu — Piliers** : un slide par pilier, TOUS au même template
   - Label rouge `SKILL 01` (ou `PILIER 01`) avec trait
   - Title 2 lignes : `#01: [Concept] [verbe d'action] [objet]`
   - **Floating mockups** au centre : 2 cards qui se chevauchent légèrement
     - Une card sombre (terminal/code/dashboard)
     - Une card claire (GitHub-style metadata, ou doc, ou specimen)
   - Body line bold en bas : transformation concrète `[avant] — [après]` ou `[fait] without [excuse]`
   - Arrow → bas-droite
3. **Slide récap** : title commande + promesse mystère, liste numérotée des piliers (pills), arrow vers `RESULT card` (italic serif rouge), body avec **strikethrough** sur le "before"
4. **CTA slide** : icône brand au centre + titre `WANT THE FREE [resource]?` (FREE [resource] en italic serif rouge) + **bouton outlined rouge avec UN SEUL mot à commenter** + instruction explicite : `Comment [KEYWORD] and I'll DM you...`

### Copywriting
- **Hook** : affirmation **agressive** ou provocatrice (pas une question, pas une promesse molle)
  - Pattern : `[Sujet] [verbe négatif/disruptif] [objet]. [Solution chiffrée]`
  - Exemples de structure : `X Sucks At Y. Z [Skills/Steps] To Fix It.`
- **Piliers** : `#N: [Nom propre/Concept] [verbe d'action concret] [objet/résultat]`
- **Body pilier** : transformation toujours visible — `[fait quanti] to [résultat] — without [excuse classique]`
- **Récap** : `[Verbe commande]. [Promesse mystère].` + strikethrough sur le before
- **CTA** : un seul mot à commenter (jamais entre guillemets), promesse DM directe

### Imagerie (prompts)
- **Slide 1 hook** : photo réelle "shot" cinéma (fisheye lens, contraste fort, ciel ouvert + sujet 3D character ou objet hero)
- **Slides piliers** : floating UI cards photoréalistes (terminal sombre + repo card claire, slight 3D angle), JAMAIS de merch lifestyle
- **CTA** : minimal, juste icône brand + bouton outlined sur fond cream

---

## DA-02 — "News Drop / Authority Repost"

**Inspiration source :** `@artificialintelligencecountry` (Instagram). Style commentaire d'actualité IA.

### Quand utiliser
- Carousel **annonce / actu** : relayer une news Anthropic, OpenAI, sortie de produit, fuite
- 2 à 3 slides max
- Sujet "X vient de sortir Y", "X annonce Y"

### Système visuel
- **Background** : photo cinéma sombre (talking head expert, fond studio noir)
- **Pas de frame technique** (épuré)
- **Handle subtle** en haut centré, "Swipe for more 👉" emoji en bas

### Palette
| Rôle | Couleur |
|---|---|
| Background | Noir/charbon `#0A0A0A` |
| Primary text | Blanc `#FFFFFF` |
| Brand accent | Couleur du brand relayé (ex: orange Anthropic `#D97757`) |

### Typographie
- **Title MASSIVE caps blanc bold** : Inter Black ou Helvetica Bold uppercase, occupe 50%+ du slide, line-height tight (0.9), tracking serré
- **Pas d'italic serif**, pas de mix typo
- **Body** : caps blanc bold sur 1-2 lignes

### Structure narrative
1. **Slide 1 — Annonce** :
   - Photo talking head expert (interview, conférence, podcast) en background, sombre cinéma
   - **Overlay produit** : la carte/doc original (cover image du guide/produit) flottant en haut-droite ou côté — preuve visuelle qu'on relaye
   - **Texte MASSIVE caps blanc** sur la moitié basse : 4-5 lignes, structure factuelle pure
2. **Slide 2 — CTA** :
   - Fond noir pur
   - **La même carte produit** centrée plus grande
   - **CTA en bas caps blanc** : `Comment "[KEYWORD]" for link.`

### Copywriting
- **Hook** = annonce factuelle journalistique (zéro opinion, zéro hype perso)
  - Pattern : `[ENTITÉ AUTORITÉ] [verbe action] A [SPÉCIFIQUE QUANTI] [TYPE DE RESSOURCE] ON [SUJET]`
  - Exemples de structure : `[Brand] released a N-page guide on [Topic]`
- **CTA** : `Comment "[KEYWORD]" for link.` (sec, autoritaire, direct)
- **Pas de body explicatif** dans le carousel — TOUT le contenu détaillé reste dans la caption Instagram

### Imagerie (prompts) — règle bookend
**Principe clé** : photo réaliste du **CEO / fondateur / expert de l'entité dont on parle** en slide 1 ET en dernière slide = bookend d'autorité.
- Si on relaye Anthropic → photo du CEO/co-founder Anthropic (Dario Amodei, Mike Krieger…)
- Si on relaye OpenAI → Sam Altman
- Si on relaye un autre acteur → son CEO/exec public
- La même personne peut revenir en dernière slide pour fermer la boucle (option), ou la carte produit seule

Détails :
- **Slide 1** : photo réelle (ou IA hyperréaliste) de l'exec en talking head, fond cinéma sombre, lumière studio cinematic, gestes expressifs (mains en l'air = communication active = perçu comme "il parle, on l'écoute"). Carte produit en overlay flottant côté droit.
- **Carte produit overlay** : screenshot ou mockup réaliste de la cover du document/produit relayé, ratio paysage, logo brand visible.
- **Dernière slide** : la même carte produit centrée sur noir, hero shot — OU re-shoot du même exec avec carte en main, selon le scénario.

---

## DA-03 — "Cinematic Promo / Product Reveal"

**Inspiration source :** `@thesagocreator` (Instagram). Style poster Hollywood / lancement produit narratif.

### Quand utiliser
- **Lancement de produit/outil/skill** : on annonce qu'on a builé un truc, on le positionne, on le vend
- **Narrative arc multi-moods** : 5-10+ slides avec changements d'ambiance par rôle (reveal → positioning → manifesto → CTA)
- Quand le créateur est aussi le héros du carousel (`we created X`)

### Système visuel — multi-backgrounds
Pas un unique background : chaque slide adopte le mood de son rôle dans le script
| Rôle slide | Background |
|---|---|
| Hook / Reveal | Rouge dramatique avec radial light center (style poster ciné) |
| Product slide | Noir/charbon avec mockup UI |
| Manifesto / Pain | Papier off-white avec grain |

### Frame technique (constant sur toutes les slides)
- **Haut-gauche** : nom du créateur en `RED SMALL CAPS`
- **Haut-droite** : `ANNÉE` en red small caps
- **Bas-gauche** : `@HANDLE`
- **Bas-centre** : flèche rouge
- **Bas-droite** : `SAVE FOR LATER` + icône bookmark rouge
- Pas d'équerres (différent de DA-01)

### Palette
| Rôle | Couleur |
|---|---|
| Hero red | `#D9241C` (rouge cinéma profond) |
| Dark | `#0A0A0A` |
| Paper | `#EFEAE0` (off-white texturé grain) |
| White | `#FFFFFF` |

### Typographie
- **Title BIG RED CAPS** : sans-serif condensed heavy (Druk Wide style), ALL CAPS, tracking serré, line-height 0.85, effet 3D/shadow subtil (style poster Hollywood)
- **Product name** : serif italic (souvent en blanc sur fond noir) — donne le "produit nommé/branded"
- **Body sans** : Inter ou similaire, **lowercase intentional** pour la confession/conversation feel
- **Hand-drawn red circle** : signature visuelle — cercle marker rouge dessiné main autour du payoff (technique manuscrite chaude)

### Structure narrative (script arc)
1. **Slide 1 — Hook REVEAL** :
   - "WE CREATE A" subtitle small caps en haut
   - **MASSIVE title rouge stack** sur 4 lignes (nom du produit ALL CAPS)
   - Symbole/icône brand au centre du titre
   - Photo dramatique métaphorique en bas (ex : 2 mains qui se touchent style Sixtine — symboliser transmission de pouvoir)
   - Ligne stats : `[N] X  |  [N]+ Y  |  [N]+ Z` (3 chiffres clés du produit)
   - Tagline : `ONE [TOOL] BUILT FOR [AUDIENCE]`

2. **Slide 2 — Positioning produit** :
   - Fond sombre
   - `THAT'S THE REASON WE DEVELOPED` subtitle small caps
   - Nom du produit en **serif italic blanc**
   - Manifesto positioning : `an [X] built specifically for [Y]. not a generic [Z]. not [competitor] with a fancy [thing]. a [X] that [verbe] like [Y] and [verbe] like one too.`
   - Screenshot UI du produit en dessous

3. **Slide 3+ — Manifesto / Pain** :
   - Fond papier texturé
   - **Texte body en rouge** sur paper bg, lowercase intentional
   - Format script confession : courtes phrases stack, alternance pain → punchline bold
   - **Hand-drawn red circle** autour du payoff final de la slide

### Copywriting — patterns clés
| Type | Pattern |
|---|---|
| Hook REVEAL | `WE CREATE A / [PRODUCT NAME ALL CAPS 4 LINES]` + stats row + tagline `ONE [TOOL] BUILT FOR [AUDIENCE]` |
| Positioning | `THAT'S THE REASON WE DEVELOPED [PRODUCT]` + `not a X. not Y. a [thing] that [verb].` |
| Manifesto pain | `we don't have a [surface] problem. we have a [deeper] problem.` + lowercase list pain points + handwritten circled payoff |

### Imagerie (prompts)
- **Hook** : photo cinéma haute production, métaphore visuelle forte (2 mondes qui se touchent, mains qui se rencontrent, deux univers qui fusionnent), lighting dramatique, fond rouge profond avec radial light
- **Product slides** : screenshot UI réel du produit (dark dashboard, sidebar, text input visible)
- **Manifesto** : pure texte sur paper, no image (juste le crayon rouge manuscrit en overlay)

---

## DA-04 — réservé pour itération future

À ajouter quand on a une nouvelle direction qui marche.

---

## Comparatif rapide

| Axe | DA-01 Editorial | DA-02 News Drop | DA-03 Cinematic Promo |
|---|---|---|---|
| **Nb slides** | 5-7 | 2-3 | 5-10+ |
| **BG** | Cream papier | Noir cinéma | Multi-mood (rouge / noir / paper) |
| **Typo accent** | Italic serif rouge | Aucune — caps blanc only | Serif italic blanc (nom produit) + hand-drawn red circle |
| **Frame** | Équerres rouges constantes | Épuré, pas de frame | Top creator+year + bottom handle+arrow+save |
| **Hook** | Affirmation provocatrice | Annonce factuelle | Product reveal massive caps |
| **Photo style** | Hero shot fisheye | Talking head sombre | Métaphore ciné dramatique |
| **CTA bouton** | Outlined avec keyword | Caps direct dans le texte | Save for later + bookmark |
| **Use case** | Framework / piliers / éducation | News / autorité / repost actu | Launch produit / outil / skill perso |

---

## Comment utiliser cette library

1. **Avant de structurer le contenu**, l'utilisateur choisit une DA (ou la skill propose la plus adaptée selon le sujet)
2. La skill applique **toutes les contraintes** de la DA choisie (palette, typo, structure, copywriting)
3. Le `design-XXX.json` qui complète la DA précise les variables (couleurs exactes, layouts par slide). Une DA peut avoir plusieurs designs déclinés.
4. **Quand l'utilisateur envoie une nouvelle ref**, on ajoute DA-NN à ce fichier en suivant le même schéma : Système visuel / Palette / Typographie / Structure / Copywriting / Imagerie.
