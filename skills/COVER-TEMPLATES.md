# Cover Templates — Carousels Ceasar.ia

Bibliothèque de **"covers signature"** : couples slide 1 (hook) + slide N (CTA) qui définissent l'identité visuelle reconnaissable de tous les carousels Ceasar.ia.

## Le concept

Chaque carousel = **3 zones** :

```
┌──────────┬──────────────────────────┬──────────┐
│ SLIDE 1  │ SLIDES 2 → N-1           │ SLIDE N  │
│ (Hook)   │ (Contenu : varie)        │ (CTA)    │
│          │                          │          │
│ COVER    │ BODY                     │ COVER    │
│ TEMPLATE │ (selon sujet + DA body)  │ TEMPLATE │
└──────────┴──────────────────────────┴──────────┘
       ↑                                    ↑
       └────────── BOOKEND SIGNATURE ───────┘
```

- **Cover Template** = slide 1 + slide N, toujours dans le même langage visuel → c'est ta **signature reconnaissable** sur le feed
- **Body** = slides du milieu, layout/DA s'adapte au type de contenu (3 piliers ? actu ? framework ? comparaison ?) — voir `DA-LIBRARY.md` pour les systèmes body

**Tu choisis 2-4 covers max** et tu les fais tourner. Au feed, ton compte devient reconnaissable.

---

## Cover Template 01 — "Cinematic Claude"

**Statut :** ✅ validé (carousel final-006 — "3 skills design")

### Vibe
Poster cinéma d'agence. Le buste 3D Claude est le héros récurrent, dans des poses/états différents selon le sujet du carousel. Drame, contraste, golden-hour, fisheye. Texte cream + accent rouge orange.

### Palette
| Rôle | Couleur |
|---|---|
| Subject (buste) | `#E55B3C` terracotta orange |
| Background photo | golden hour / black moody / deep blue |
| Texte primaire | `#F5F0E5` cream (sur photo sombre) |
| Accent | `#E55B3C` rouge orangé (matches subject) |
| Frame technique | `#E55B3C` rouge orangé |

### Typographie
- **Title** : Anton (heavy condensed sans-serif, fallback Bebas Neue) — `~150px` uppercase
- **Caption / accent émotionnel** : Playfair Display Italic 900 (italic serif rouge) — `~60px`
- **Frame text** : Inter 800 — `~20px` uppercase tracking `0.14em` cream
- **CTA button** : Inter 900 — `~44px` uppercase tracking `0.2em`

### Frame technique (constant slide 1 + slide N)
- 4 équerres rouges `4px` aux coins (64×64px)
- top-left : `@ceasar.ia`
- top-right : `01 / 0N` (slide 1) ou `0N / 0N` (slide N)
- bottom-left : `CEASAR.IA • [TOPIC]`
- bottom-right : `SWIPE →` (slide 1) ou `END →` (slide N)
- Texte du frame en cream sur photo sombre

### Slide 1 (Hook) — spec layout

```
┌────────────────────────────────────────────┐
│ ┌─┐  @CEASAR.IA              01/0N  ┌─┐    │
│ └─┘                                  └─┘   │
│                                            │
│         [TITLE HEAVY CONDENSED]            │
│         [ACCENT WORD IN RED]               │
│         [TITLE LINE 2]                     │
│                                            │
│      ███ FULL-BLEED CINEMATIC BUST ███     │
│      ███ (variation selon sujet)    ███    │
│      ███                            ███    │
│                                            │
│      [Caption Playfair italic rouge]       │
│                                            │
│ ┌─┐  CEASAR.IA • [TOPIC]      SWIPE → ┌─┐  │
│ └─┘                                   └─┘  │
└────────────────────────────────────────────┘
```

- Photo cinéma full-bleed avec dark vignette top + bottom pour lisibilité
- Title `top: 142px`, cream + accent word en rouge
- Caption `bottom: 168px`, Playfair italic rouge

### Slide N (CTA) — spec layout

```
┌────────────────────────────────────────────┐
│ ┌─┐  @CEASAR.IA              0N/0N  ┌─┐    │
│ └─┘                                  └─┘   │
│                                            │
│         [TITLE: TU VEUX ?]                 │
│         [Accent CTA italic serif rouge]    │
│                                            │
│      ███ CINEMATIC BUST CALM POSE ███      │
│      ███ (subdued, eye-level)      ███     │
│                                            │
│       ┌─────────────────┐                  │
│       │  [KEYWORD]      │   ← outlined red │
│       └─────────────────┘                  │
│       [Body explanation cream]             │
│                                            │
│ ┌─┐  CEASAR.IA • [TOPIC]      END →  ┌─┐   │
│ └─┘                                  └─┘   │
└────────────────────────────────────────────┘
```

- Photo cinéma full-bleed (buste pose plus calme/résolu vs slide 1)
- Title cream + 1 mot en italic serif rouge (le mot émotionnel : "gratuit", "complet", "secret", etc.)
- Bouton outlined rouge avec UN SEUL mot à commenter
- Body cream petit en bas

### Image prompts — pattern réutilisable

**Slide 1 (hook)** — formule de base :
> Cinematic 3D render, photoreal, [angle: low-angle hero / fisheye / dramatic side]: a giant terracotta-orange Claude AI mascot bust [STATE: cracked/dripping/glowing/intact/etc.] in [SETTING: urban alley / sunset sky / studio dark / etc.], [LIGHTING: golden-hour backlight / red rim light / dramatic top-down]. Square 1:1, negative space at top for headline. Color palette: terracotta orange #E55B3C + [secondary mood color] + deep shadows.

**Slide N (CTA)** — formule de base :
> Cinematic 3D render, eye-level medium shot: a giant terracotta-orange Claude AI mascot bust intact and pristine, calm confident pose, in a moody studio space with soft cinematic side-lighting, deep black background, atmospheric haze. Bust centered with negative space above for title and below for CTA button. High contrast poster style. Square 1:1.

### Variations du buste selon sujet (catalogue à enrichir)
| Sujet du carousel | État du buste (slide 1) |
|---|---|
| "Claude est nul en X" | Fissuré, dripping orange, glitch artefacts |
| "Claude vient de tuer X" | Glowing halo doré, debout victorieux |
| "Les N erreurs que tout le monde fait" | Face caméra, low-angle menaçant |
| "Comment je fais X par jour" | Écrans/objets flottants autour, busy hero |
| "Anthropic vient de release X" | Buste tenant l'objet (.md, CLI, papier) hero shot |
| "Claude vs GPT" | Bust orange + figure adverse bleue/grise, duel poster |
| Manifesto / opinion | Statue statique, ciel orageux, ambiance cathédrale |

### Quand utiliser Cover Template 01
- ✅ Sujets émotionnels, opinions, takes, hooks agressifs
- ✅ Carousels éducatifs où on veut quand même un impact poster
- ✅ Quand on veut planter le brand visuellement (ton "look reconnaissable")
- ❌ News drops factuels (préférer DA-02 "News Drop" si on relaye une autorité)

---

## Cover Template 02 — "AI Breakthrough"

**Statut :** ✅ validé (référence : `output/template-02-example/`)

### Vibe
Surreal poster cinéma. Une **main 3D terracotta qui jaillit d'un écran noir** flottant (slide 1 = chaos avec éclats de verre et sparks, slide N = main paume ouverte en offrande). Métaphore visuelle directe : "l'IA sort du virtuel". Studio sombre, fumée, rim light chaud.

### Palette
| Rôle | Couleur |
|---|---|
| Subject (main + sparks) | `#E55B3C` terracotta orange |
| Écran | `#000000` noir profond |
| Background studio | `#0A0A0A` noir + atmospheric haze |
| Texte primaire | `#F5F0E5` cream |
| Accent | `#E55B3C` rouge orangé (matches subject) |
| Frame technique | `#E55B3C` équerres rouges |

### Typographie
**Identique à Template 01** (brand continuity) :
- **Title** : Anton heavy condensed sans-serif, ~138px uppercase cream
- **Accent émotionnel** : Playfair Display Italic 900, ~156px rouge
- **Caption / body** : Playfair italic 700 (~54px) ou Inter 700 (~22px)
- **Frame text** : Inter 800, ~20px uppercase tracking `0.14em` cream
- **CTA button** : Inter 900, ~44px uppercase tracking `0.22em`

### Frame technique
**Identique à Template 01** : 4 équerres rouges aux coins + handle TL + page TR + brand BL + SWIPE/END BR.

### Slide 1 (Hook) — spec layout

```
┌────────────────────────────────────────────┐
│ ┌─┐  @CEASAR.IA              01/0N  ┌─┐    │
│ └─┘                                  └─┘   │
│                                            │
│         [TITLE HEAVY CONDENSED CREAM]      │
│         [ACCENT ITALIC SERIF RED]          │
│                                            │
│      ███ ÉCRAN NOIR + MAIN BURST ███       │
│      ███ verre brisé + sparks       ███    │
│      ███ rim light chaud            ███    │
│                                            │
│      [Caption Playfair italic cream]       │
│                                            │
│ ┌─┐  CEASAR.IA • [TOPIC]      SWIPE → ┌─┐  │
│ └─┘                                   └─┘  │
└────────────────────────────────────────────┘
```

- Photo full-bleed avec vignette top + bottom pour lisibilité texte
- Title `top: 142px`, cream + accent word italic serif rouge
- Caption `bottom: 168px`, Playfair italic cream + accent rouge

### Slide N (CTA) — spec layout

```
┌────────────────────────────────────────────┐
│ ┌─┐  @CEASAR.IA              0N/0N  ┌─┐    │
│ └─┘                                  └─┘   │
│                                            │
│         [TITLE: TU VEUX ?]                 │
│         [Accent italic serif rouge]        │
│                                            │
│      ███ ÉCRAN + MAIN PAUME OUVERTE ███    │
│      ███ pose calme/offrande         ███   │
│                                            │
│       ┌──────────────┐                     │
│       │  [KEYWORD]   │  ← outlined red     │
│       └──────────────┘                     │
│       [Body explanation cream]             │
│                                            │
│ ┌─┐  CEASAR.IA • [TOPIC]      END →  ┌─┐   │
│ └─┘                                  └─┘   │
└────────────────────────────────────────────┘
```

- Photo full-bleed (main paume ouverte en offrande, plus calme que le burst de slide 1)
- Title cream + 1 mot italic serif rouge
- Bouton outlined rouge avec UN SEUL mot à commenter
- Body cream petit en bas

### Image prompts — pattern réutilisable

**Slide 1 (hook)** — formule de base :
> Cinematic 3D render, dramatic poster shot: a black [monitor / screen / tablet] floating in a moody dark studio space, the screen surface is shattering with cracks radiating outward, a [terracotta-orange ceramic / glowing / metallic] hand bursts through the broken screen reaching forward [or holding object: a .md file / a prompt / a key], glass shards exploding outward with [warm sparks / glowing embers / floating particles], dramatic rim lighting in warm tones, deep black background with volumetric haze. Negative space at top for headline placement. Square 1:1. Color palette: terracotta orange #E55B3C + deep black + warm cream highlights.

**Slide N (CTA)** — formule de base :
> Cinematic 3D render, eye-level shot: a black [monitor / screen / tablet] sitting on an invisible pedestal in a moody dark studio space, a [terracotta-orange ceramic] hand emerges through a cracked opening in the screen with palm facing up in an offering gesture, calm resolved composition, soft warm rim light on the hand, deep black background with atmospheric haze. Negative space above for title and below for CTA button. Square 1:1. Color palette: terracotta orange + deep black + warm cream highlights.

### Variations de la main selon sujet (catalogue à enrichir)
| Sujet du carousel | Slide 1 (burst) | Slide N (offre) |
|---|---|---|
| "L'IA n'est plus dans ton écran" | Main qui jaillit, verre éclaté | Paume ouverte offrande |
| "Anthropic vient de release X" | Main qui jaillit en tenant l'objet | Main offrant l'objet |
| "L'IA va remplacer ton métier?" | Main menaçante qui pointe vers nous | Main offrant un choix |
| "Comment échapper à l'IA slop" | Main qui se débat contre des cordes | Main libre en paume ouverte |
| "Le secret de [outil]" | Main qui sort en tenant une clé | Main qui dépose la clé |
| Manifesto IA / opinion | Main fissurée/dripping qui jaillit | Main pristine en offrande |

### Quand utiliser Cover Template 02
- ✅ Sujets sur l'**émergence/transformation** ("L'IA change tout", "Le futur est là")
- ✅ Carousels **insider / décryptage** ("Voici ce qui arrive vraiment")
- ✅ Sujets où on veut signaler **"big drop / révélation"**
- ❌ Sujets éducatifs purs (préférer Template 01 + DA-01 body)
- ❌ News drops factuels (préférer DA-02 News Drop)

### Différentiation avec Template 01
| | Template 01 (Cinematic Claude) | Template 02 (AI Breakthrough) |
|---|---|---|
| Hero | Buste 3D humain Claude | Écran + main qui jaillit |
| Métaphore | "Le personnage Claude" | "L'IA qui sort du virtuel" |
| Vibe | Drame poster ciné | Surreal scroll-stopper |
| Quand | Émotion / opinion / tuto | Émergence / transformation / drop |
| Brand commun | ✅ même palette + typo + frame + bookend chaos→résolu |

---

## Cover Template 03 — "Sentinel"

**Statut :** ✅ validé (référence : `output/template-03-sentinel/`)

### Vibe
**Monumental scale poster cinéma.** Statue colossale terracotta de 80m dans un paysage dramatique (désert, sunset orageux), **yeux qui glow orange** (braises à l'intérieur de la tête), tiny humans au pied pour l'échelle. Awe + scale + gaze. Vibe Denis Villeneuve / Christopher Nolan key art × Anthropic sentinel.

### Palette
| Rôle | Couleur |
|---|---|
| Statue | `#E55B3C` terracotta orange |
| Glow eyes | orange braise lumineux (intensité variable) |
| Sky (slide 1) | sunset orageux orange-red + mammatus clouds |
| Sky (slide N) | pastel peach → lavender |
| Sand | warm tan |
| Texte primaire overlay | `#F5F0E5` cream |
| Accent | `#E55B3C` |

### Image prompt — pattern slide 1 (hook, dramatic)
> Cinematic poster shot, ultra-wide landscape: a colossal terracotta-orange ceramic statue 80 meters tall in vast desert at dramatic sunset. Giant minimalist humanoid bust, smooth glossy ceramic finish. **FACE DETAIL: two deep hollow eye sockets emanating bright glowing orange light from within (embers inside the head), light spilling onto bridge of nose, no mouth.** Statue dominates upper half, 3 tiny silhouettes at base for scale. Background: dramatic orange-red sunset sky, thick volumetric mammatus clouds, distant mountains, sand dunes. Golden-hour rim light, deep purple shadows. Denis Villeneuve key art style. Square 1:1, negative space at top. Color palette: terracotta + warm sunset + deep shadows + intense orange eye glow. No text, no logo.

### Image prompt — pattern slide N (CTA, calm)
> Cinematic wide landscape, eye-level: same colossal statue half-submerged in smooth sand dunes (only upper torso above sand), calm dignified pose. **FACE DETAIL: hollow eye sockets with soft dim warm glow (calmer than dramatic version, like dying embers).** 2-3 tiny silhouettes walking toward monument. Background: soft pastel sky (peach to lavender), distant mountains. Peaceful inviting mood, significant negative space above and below. Square 1:1. Color palette: terracotta + soft pastel + warm sand + dim eye glow.

### Variations selon sujet (catalogue à enrichir)
| Sujet du carousel | Variation slide 1 |
|---|---|
| "Ce qui arrive en 2026" | Yeux glow intense, ciel orageux |
| "L'IA te regarde" | Œil unique cyclope, regard fixe caméra |
| "Le danger qu'on ignore" | Yeux rouge sang, lumière froide bleutée |
| "Le futur s'écrit maintenant" | Yeux glow + traînée de lumière qui s'élève |
| Manifesto opinion | Statue silhouette en contre-jour, yeux seuls visibles |

### Quand utiliser Cover Template 03
- ✅ Sujets sur le **futur / l'échelle de l'IA** ("Plus grand que tu ne crois", "Ce qui arrive vraiment")
- ✅ Carousels **prédictifs / visionnaires** (long-form takes sur l'avenir)
- ✅ Sujets **mystérieux / inquiétants** (le sentinel qui regarde)
- ❌ Sujets éducatifs concrets (préférer Template 01)
- ❌ News drops factuels

---

## Cover Template 04 — "Genesis"

**Statut :** ✅ validé (référence : `output/template-04-genesis/`)

### Vibe
**Monumental awakening.** Même échelle colossale que Sentinel mais la statue est **fissurée avec de la lumière qui s'échappe** des cracks (lave/ember intérieur). Métaphore de l'IA qui se brise, naît, transforme. Yeux fermés sereins. Sacré + transformation + rupture.

### Palette
| Rôle | Couleur |
|---|---|
| Statue | `#E55B3C` terracotta orange |
| Cracks glow | orange lumineux qui transparaît à travers les fissures |
| Sky (slide 1) | sunset orageux orange-red + clouds dramatiques |
| Sky (slide N) | pastel peach → lavender (calme) |
| Sand | warm tan |
| Texte primaire overlay | `#F5F0E5` cream |
| Accent | `#E55B3C` |

### Image prompt — pattern slide 1 (hook, dramatic awakening)
> Cinematic poster shot, ultra-wide landscape: a colossal terracotta-orange ceramic statue 80 meters tall in vast desert at dramatic sunset. Giant humanoid bust, glossy ceramic finish, **but heavily cracked with deep fissures across face and chest, bright glowing orange molten light spilling out from within the cracks (forehead, face, neck, chest)**, some smaller chunks of ceramic chipped off and floating slightly in the air around the head. Closed peaceful eyes. Statue dominates upper half, 3 tiny silhouettes at base for scale. Background: dramatic orange-red sunset sky, volumetric clouds, distant mountains, sand dunes. Golden-hour rim light. Square 1:1, negative space at top. Color palette: terracotta + warm sunset + intense glowing crack light + deep shadows. No text, no logo.

### Image prompt — pattern slide N (CTA, calm awakening)
> Cinematic wide landscape, eye-level: same colossal cracked statue half-submerged in smooth sand dunes. Deep cracks across face and chest still glowing softly (dim warm light leaking gently, like dying embers vs roaring fire), closed peaceful eyes carved into face, no floating chunks (more intact). Calm dignified pose. 2-3 tiny silhouettes walking toward monument. Background: soft pastel sky (peach to lavender), distant mountains. Peaceful sacred mood, significant negative space above and below. Square 1:1.

### Variations selon sujet (catalogue à enrichir)
| Sujet du carousel | Variation slide 1 |
|---|---|
| "L'IA se transforme sous nos yeux" | Cracks majeures + chunks qui s'envolent |
| "Anthropic vient de release X" | Cracks récentes, lumière vive et neuve |
| "Le moment qu'on attendait" | Cracks intenses au front (révélation/éveil) |
| "Le brisement de [paradigme]" | Statue plus fissurée, sky orageux |
| "Ce que l'IA libère" | Cracks rayonnant comme un soleil |

### Quand utiliser Cover Template 04
- ✅ Sujets sur la **transformation / le changement / la rupture** ("L'IA se transforme", "Le breaking")
- ✅ **Annonces de release / drops** ("X vient de sortir Y")
- ✅ Sujets **sacrés / révélation / awakening**
- ❌ Sujets éducatifs concrets (préférer Template 01)

---

## Cover Template 05 — "Chrome Halo"

**Statut :** ✅ validé (référence : `output/template-05-chrome-halo/`)

### Vibe
**Saint cyborg sci-fi premium.** Buste 3D chrome liquide hyper-réfléchissant (surface mercure iridescent rainbow) avec **halo néon terracotta orange** glowing derrière la tête. Fond studio noir absolu, gouttes mercure flottantes. Vibe Apple Vision Pro reveal × Hajime Sorayama × icône religieuse moderne. Premium luxe avec une touche sacrée.

### Palette
| Rôle | Couleur |
|---|---|
| Buste | chrome silver poli + reflets iridescents (bleu, magenta, doré) |
| Halo | `#E55B3C` terracotta orange néon |
| Background | `#000000` noir absolu studio |
| Mercury drips | chrome / silver |
| Texte primaire overlay | `#F5F0E5` cream |
| Accent | `#E55B3C` |

### Image prompt — pattern slide 1 (hook, dramatic)
> Cinematic product photography, dark studio: a sleek 3D sculpture of a liquid chrome humanoid bust filling 75 percent of the frame (hero shot), hyper-reflective polished mercury chrome surface with iridescent rainbow reflections. Mercury chrome dripping from chin and shoulders, floating chrome droplets levitating around the head. Background: deep absolute black studio with **warm TERRACOTTA ORANGE NEON rim light glowing intensely from behind the bust like a halo backlight**, casting warm orange reflections on the chrome. Volumetric haze. Apple Vision Pro × Hajime Sorayama aesthetic. Square 1:1, negative space at top. Color palette: chrome silver + iridescent rainbow + terracotta orange neon halo + deep black. No text, no logo.

### Image prompt — pattern slide N (CTA, calm)
> Cinematic product photography, dark studio: same chrome bust filling 65 percent of the frame, calm dignified resolved pose with eye-level forward gaze. Soft minimal mercury drips, fewer floating droplets. Background: deep black studio with **softer warm terracotta orange neon halo** glowing gently behind the head (dimmer than dramatic, more sacred icon feel). Calmer 'offer' mood vs dramatic. Negative space at top for headline and below for CTA. Square 1:1.

### Variations selon sujet (catalogue à enrichir)
| Sujet du carousel | Variation slide 1 |
|---|---|
| "L'icône Anthropic" | Halo cercle parfait, pose face caméra |
| "Tu n'as encore rien vu" | Halo intense + gouttes mercure abondantes |
| "Le nouveau standard" | Halo plus petit, lumière froide bleue ajoutée |
| "L'IA culte" | Halo + auréole supplémentaire au-dessus (double cercle) |
| "Le futur a un visage" | Buste 3/4 profil, halo en arrière |

### Quand utiliser Cover Template 05
- ✅ Sujets **premium / luxe / reveal** ("Le nouveau standard", "L'icône")
- ✅ Carousels **sacrés / iconiques** (l'IA comme religion moderne)
- ✅ Sujets **product / outil prestigieux** (annonces Apple-vibe)
- ❌ Sujets éducatifs concrets ou humoristiques

---

## Cover Template 06 — "Chrome Genesis"

**Statut :** ✅ validé (référence : `output/template-06-chrome-genesis/`)

### Vibe
**Transformation horror premium.** Buste 3D chrome qui se **fissure**, avec de la **lave terracotta orange qui transparaît à travers les cracks** (intérieur en feu). Yeux qui glow blanc-orange intense (slide 1) ou fermés sereins (slide N). Le chrome extérieur révèle un noyau terracotta. Disturbing, transformation, naissance. Variant chrome du Template 04 Genesis.

### Palette
| Rôle | Couleur |
|---|---|
| Buste | chrome silver poli + iridescent |
| Cracks glow | `#E55B3C` terracotta orange intense (lave/embers) |
| Yeux slide 1 | glow blanc-orange brûlant (creux) |
| Yeux slide N | fermés sereins (chrome) |
| Background | `#000000` noir absolu + rim light terracotta subtil |
| Texte primaire overlay | `#F5F0E5` cream |
| Accent | `#E55B3C` |

### Image prompt — pattern slide 1 (hook, dramatic awakening)
> Cinematic product photography, dark studio: 3D sculpture of a liquid chrome humanoid bust filling 75 percent of the frame, hyper-reflective polished mercury chrome surface with iridescent reflections. **SURFACE DETAIL: the chrome is cracking open with deep fissures across the forehead, face, neck and chest — through the cracks, bright glowing terracotta orange molten material is visible inside the bust** (as if fire burns within the chrome shell). FACE: **two deep hollow eye sockets emanating intense glowing terracotta orange light from within**. Some chrome fragments floating. Mercury drips. Background: deep absolute black studio with warm terracotta orange neon glow rim-lighting from behind. Disturbing transformation horror aesthetic. Square 1:1, negative space at top. Color palette: chrome silver + intense terracotta orange glowing interior and eyes + terracotta neon backlight + deep black. No text, no logo.

### Image prompt — pattern slide N (CTA, calm awakening)
> Cinematic product photography, dark studio: same chrome bust filling 65 percent of the frame. **Visible cracks across face, neck and chest with soft glowing terracotta orange light leaking gently from within** (calmer than roaring fire — like dying embers). FACE: **closed peaceful eyes** (resolved, not blazing). Subtle mercury drips. Background: deep black with soft warm terracotta neon glow rim-lighting from behind. 'Storm has passed, embers remain' aesthetic. Negative space at top and below for CTA. Square 1:1.

### Variations selon sujet (catalogue à enrichir)
| Sujet du carousel | Variation slide 1 |
|---|---|
| "Le grand brisement" | Cracks profondes + chunks chrome qui s'envolent |
| "Ce qu'on a libéré" | Lave terracotta qui jaillit des yeux et bouche |
| "L'IA devient consciente" | Crack centrale qui descend du sommet, yeux ouverts brûlants |
| "Le moment 0" | Lave + chrome qui se rétracte, premier instant |
| Manifesto rupture | Buste 3/4 profil, crack diagonale, glow vif |

### Quand utiliser Cover Template 06
- ✅ Sujets **transformation / rupture premium** (vs Template 04 Genesis qui est plus terrien/sacré)
- ✅ **Annonces "breaking" / disruption tech** ("L'IA vient de tuer X")
- ✅ Sujets **sci-fi horror premium** (un cran plus disturbing que les autres)
- ❌ Sujets éducatifs ou positifs feel-good

---

## Cover Template 07 — "Authority Drop"

**Statut :** ✅ validé (référence : `output/template-07-authority-drop/`)

**Note :** version cover du DA-02 News Drop de [DA-LIBRARY.md](DA-LIBRARY.md). Cible spécifiquement les carousels de **relais d'autorité** (X vient de release Y).

### Vibe
**News drop éditorial.** Expert tech (archétype) en talking head studio sombre + **product card terracotta floating** dans le coin du frame, ambiance interview cinéma. Slide N = la même card produit en hero shot centré. Format directement inspiré de @artificialintelligencecountry / @artificialintelligenceupdater.

### Palette
| Rôle | Couleur |
|---|---|
| Background | `#0A0A0A` noir studio profond + haze chaud |
| Sujet (expert) | flesh tones + costume dark suit + cravate noire + chemise blanche |
| Light | warm side rim light (un côté chaud, autre côté shadow) |
| Product card | `#E55B3C` terracotta orange + texte noir bold |
| Star icon | noir abstrait |
| Texte overlay (slide 1) | `#F5F0E5` cream MASSIVE caps bold (Inter Black ou Helvetica Bold uppercase) |
| Accent | `#E55B3C` |

### Image prompt — pattern slide 1 (hook, expert + card)
> Cinematic studio portrait, dark moody background: a male tech executive archetype in his mid 30s-40s, short brown hair, neat short beard, professional confident appearance, wearing a sharp dark suit with white shirt and dark tie, captured mid-speech with both hands raised in an explanatory gesture (open palms), warm dramatic side-lighting carving features, deep black studio background, atmospheric haze. **Floating product card overlay in the upper-right portion**: small minimalist square card with solid terracotta-orange cover showing placeholder title '[REPORT TITLE]' in bold black uppercase sans-serif and '[Subtitle line]' as smaller subtext, plus a small abstract star icon at the bottom of the card. Card at slight 3D tilt, lit like a premium product mockup. Cinematic news report aesthetic. Significant negative space at the bottom of the frame for massive headline text overlay. Square 1:1. Color palette: deep black + warm flesh tones + warm rim light + terracotta orange card. No text outside the card.

### Image prompt — pattern slide N (CTA, product hero)
> Cinematic dark studio product photography, hero shot: a single small minimalist product card centered, terracotta-orange cover with the placeholder title '[REPORT TITLE]' in bold black uppercase sans-serif and '[Subtitle line]' subtext, plus a small abstract star icon at the bottom. Card at subtle 3D tilt, dramatic warm side-lighting carving the edges. Deep absolute black studio background, subtle atmospheric haze. Fine art product photography. Negative space at top for headline and below for CTA button. Square 1:1.

### Typographie overlay (slide 1)
- **Massive headline en bas** : Inter Black 900 ou Helvetica Bold uppercase, ~120-140px, cream/blanc, 3-5 lignes serrées (line-height 0.92), occupe 40-50% du slide
- **Pattern de headline** : `[ENTITY] [VERBE] [QUANTITÉ] [RESSOURCE] ON [SUJET]`
  - Ex : "ANTHROPIC HAS DROPPED / A 23-PAGE GUIDE ON / BUILDING AI AGENTS / FOR THE ENTERPRISE"
- **Handle** : petit en haut centré, Inter small caps cream `~22px`
- **Bottom** : "Swipe for more →" cream petit
- **Pas d'équerres rouges** (différent des autres templates) — épuré news

### Typographie overlay (slide N)
- **Title overlay** : sous-titre catchy + accent terracotta
- **CTA** : `Comment "[KEYWORD]" for link.` style direct, autoritaire, sec

### Variations selon sujet (catalogue à enrichir)
| Sujet du carousel | Face archetype | Card placeholder |
|---|---|---|
| Anthropic release | Tech exec mid 30s suit | "REPORT 2026 / Best practices from industry leaders" |
| OpenAI release | Tech exec dark turtleneck | "STATE OF AI / Annual research report" |
| Google release | Tech exec casual blazer | "AI INDEX / Year in review" |
| GitHub / Anthropic dev | Tech exec hoodie + tshirt | "DEV REPORT / The state of code" |
| Insider leak | Tech exec dramatic side-lit | "INSIDER / What they didn't tell you" |

### Quand utiliser Cover Template 07
- ✅ **News drops** (X vient de release Y) — c'est SA niche principale
- ✅ Carousels courts (2-3 slides max — pas besoin de body éducatif)
- ✅ Sujets où on veut signaler **"actu chaude"** ou **"breaking"**
- ✅ Repost d'autorité (relayer un guide / paper / rapport)
- ❌ Sujets éducatifs longs (préférer Template 01 + DA-01 body)
- ❌ Sujets émotionnels / takes / manifestos (préférer Templates 03/04/06)

### Différentiation
| | Template 02 AI Breakthrough | Template 07 Authority Drop |
|---|---|---|
| Hero | Main qui jaillit de l'écran | Expert humain + product card |
| Métaphore | "L'IA sort du virtuel" | "L'autorité relaie l'info" |
| Vibe | Surreal scroll-stopper | News report éditorial |
| Frame | Équerres rouges | Épuré (juste handle + headline) |
| Quand | Émergence/transformation | Actu/news/release |

---

## Comment invoquer un Cover Template dans un carousel

Lors du lancement d'un nouveau carousel, on précise :

```
Topic        : [sujet du carousel]
Cover        : COVER-01 à COVER-06 selon mood (voir tableau ci-dessous)
Body DA      : DA-01 (mockups éducatifs) / DA-02 (news drop) / pure CSS / etc.
Slide count  : 5-7 idéalement
```

| Cover | DA | Quand l'utiliser |
|---|---|---|
| 01 Cinematic Claude | Terracotta cinéma | Émotion, opinion, tuto, brand assertion |
| 02 AI Breakthrough | Terracotta surreal | Émergence, drop, transformation |
| 03 Sentinel | Terracotta monumental | Futur, échelle, mystère |
| 04 Genesis | Terracotta monumental cracked | Awakening, transformation sacrée |
| 05 Chrome Halo | Chrome + halo néon | Premium, luxe, iconique, sacred sci-fi |
| 06 Chrome Genesis | Chrome cracked + lava | Transformation premium disruption, sci-fi horror |

Le skill `/ceasar:carousel-copy` génère la copy.
Le skill `/ceasar:carousel-preprod` lit le Cover Template ET le Body DA pour générer les bonnes images.
Le skill `/ceasar:carousel-prod` applique le Cover Template aux slides 1 + N et le Body DA aux slides du milieu.

---

## Évolution de cette bibliothèque

À chaque nouveau carousel qui marche bien :
- Si le cover est nouveau et qu'on veut le réutiliser → on le promeut en template (passe de `⏳ candidat` à `✅ validé`)
- Si une variation du buste sur Cinematic Claude marche bien → on l'ajoute au catalogue de variations
- Si une typo/palette ne sert jamais → on retire (ne pas garder du bruit dans la library)

Garde 4-6 covers max actifs. Au-delà, le compte perd sa signature visuelle.
