---
description: Generate images for an existing copy (preprod-XXX/content.json) via Higgsfield CLI
---

# Carousel Pre-Production (Images)

Tu charges une copy déjà créée par `/ceasar:carousel-copy` et tu génères les images correspondantes via Higgsfield CLI. Output : `preprod-XXX/images/` + `prompts.md` + meta.json mis à jour.

**Pré-requis :** `/ceasar:carousel-copy` a déjà été exécuté et a produit un `preprod-XXX/content.json`.

## Inputs attendus
- **Requis** : `preprod-XXX` ID — doit avoir été créé par `/ceasar:carousel-copy` au préalable
  - Si pas fourni → prendre le plus récent dans `~/Projects/personal-brand/skills/carousel/output/`
  - Si aucun preprod n'existe → erreur : "Lance d'abord `/ceasar:carousel-copy` pour créer la copy"

## Workflow en 6 étapes

### Étape 0 — Charger la DA Library
Lire `~/Projects/personal-brand/skills/carousel/DA-LIBRARY.md`.
La DA est définie dans `preprod-XXX/meta.json` (champ `da_id`, défaut DA-01).
Récupérer les règles d'imagerie de la DA (type d'image, style, traitement).

### Étape 1 — Charger les données existantes
- Lire `~/Projects/personal-brand/skills/carousel/output/preprod-XXX/content.json`
- Lire `~/Projects/personal-brand/skills/carousel/output/preprod-XXX/meta.json`
- Récupérer `design_id` depuis le meta
- Lire `~/Projects/personal-brand/skills/carousel/templates/design-XXX.json`
- **Si content.json manquant** → erreur : "Lance d'abord `/ceasar:carousel-copy` pour créer la copy"

### Étape 2 — Générer les prompts d'images

**Décider quelles slides ont besoin d'une image générée (mood-based skip) :**
- Lire le champ `image_file` de chaque slide dans `content.json`. Si `null` → skip.
- Lire le champ `mood` de chaque slide :
  - Slides à mood `paper` (manifesto, récap) ou `red_dramatic` sans mockup (CTA, hook texte-only) = **pure CSS dans carousel-prod**, ne PAS générer d'image
  - Slides à mood `dark` (mockups UI, diagrammes) ou `red_dramatic` avec sujet visuel (hook hero shot) = **image à générer**
- Sur 8 slides DA-03 type, attends-toi à 4-5 slides avec image, le reste en pure CSS — n'épuise pas les crédits IA inutilement

**Pour chaque slide qui a besoin d'image** :
- Construire un prompt détaillé qui inclut :
  - Le `image.style` défini dans le design (ex: "rendu 3D photoréaliste cinéma")
  - Le contenu de la slide (depuis `content.json`)
  - Le `mood` du slide ET le mood global de la DA (depuis DA-LIBRARY)
  - Les règles d'imagerie de la DA (depuis DA-LIBRARY)
  - Format carré 1080x1080
- Documenter chaque prompt dans `prompts.md` (1 entrée par slide avec image)

### Étape 3 — 🛑 CHECKPOINT 1 : Validation prompts
**Présenter dans le chat :**
- Tous les prompts d'images générés (1 par slide avec image)
- Demander : "Je lance la génération via Higgsfield, ou ajustements à faire sur les prompts ?"

**Attendre la réponse utilisateur. Ne PAS appeler Higgsfield avant validation.**

Si l'utilisateur demande des changements → ajuster les prompts et re-présenter.

### Étape 4 — Générer les images

**Provider primaire : Higgsfield CLI.** Choisir le modèle selon `image.style` :

| Style dans design | Modèle Higgsfield |
|---|---|
| "photo réaliste", "portrait cinématique", "humain réaliste" | **Soul** |
| "éditorial", "illustration plate", "screenshot stylé", "abstrait", "rendu 3D" | **Nano Banana** |

Commande type :
```bash
higgsfield generate create nano_banana --prompt "..." --wait --wait-timeout 5m
```

Output path : `~/Projects/personal-brand/skills/carousel/output/preprod-XXX/images/slide-N.png`.

**Lancer les générations en parallèle** (1 background task par slide) — c'est 5x plus rapide.

#### Fallback Provider — Gemini via `nano-banana` CLI

Quand Higgsfield est indisponible (`grace_daily_limit_reached` sur plan starter, ou tout autre erreur) :

1. **Vérifier la clé Gemini** :
   ```bash
   # La clé doit être dans ~/.nano-banana/.env
   # Si expirée ou absente, la copier depuis le projet :
   grep "^GEMINI_API_KEY=" ~/Projects/personal-brand/.env > ~/.nano-banana/.env
   ```

2. **Lancer via `nano-banana` CLI** :
   ```bash
   nano-banana "[prompt complet]" -s 1K -a 1:1 -m pro -o slide-N
   ```
   - `-m pro` : Nano Banana Pro (Gemini 3 Pro Image) pour photo cinéma haute qualité — recommandé pour DA-03 mood `red_dramatic` ou hero shots
   - `-m flash` (ou omettre `-m`) : Nano Banana 2 Flash (Gemini 3.1 Flash) pour mockups UI éditoriaux — moins cher, plus rapide
   - `-s 1K -a 1:1` : carré 1024x1024 (ratio Instagram)
   - Sortie en `.jpeg` par défaut (pas `.png` — penser à matcher l'extension dans content.json)

3. **Cd dans le dossier images avant** : `cd ~/Projects/.../preprod-XXX/images && nano-banana ...`

#### Cache busting Gemini (règle critique)

Gemini renvoie souvent une image **quasi-identique** à une génération précédente quand les prompts se ressemblent — c'est du cache côté API. **Ajouter des "no X no Y" ne suffit pas.**

Pour casser le cache :
1. **Reformuler la composition entière** — passer de `mockup tablet on desk` à `pure 2D flat vector illustration` / de `MacBook on desk` à `full-frame UI screenshot`. Changer le mot structurel principal.
2. **Changer de modèle** : pro ↔ flash. Endpoints différents = caches potentiellement séparés.
3. **Changer le vocabulaire structurant** : `mind map` au lieu de `diagram`, `infographic` au lieu de `mockup`, `pictogram` au lieu de `illustration`.
4. **Ne pas se contenter d'ajouter des négations** — Gemini ne re-génère pas juste parce qu'on lui interdit des éléments.

Limite de retries raisonnable : 2 tentatives par image avant de demander à l'utilisateur si on accepte ou si on change de direction.

### Étape 5 — 🛑 CHECKPOINT 2 : Validation images
**Présenter les images générées dans le chat** (afficher chaque image).
Demander : "Tu valides les images ou tu veux re-prompter certaines ?"

Si une image n'est pas bonne :
- Demander quel changement
- Ajuster le prompt ou changer de modèle (Soul ↔ Nano Banana)
- Re-générer cette image uniquement

### Étape 6 — Sauvegarder
- Mettre à jour `preprod-XXX/meta.json` :
  - Ajouter `"images"` dans `checkpoints_passed`
  - Ajouter le champ `models_used: [...]`
- Écrire `preprod-XXX/prompts.md` (traçabilité)

**Ne pas toucher au `content.json`** — c'est la responsabilité de `/ceasar:carousel-copy`.

Structure finale après ce skill :
```
preprod-XXX/
├── content.json       # créé par carousel-copy
├── prompts.md         # créé ici
├── images/            # créé ici
│   ├── slide-1.png
│   └── ...
└── meta.json          # mis à jour ici
```

Confirmer le path final et indiquer la prochaine étape :
```
✅ preprod-XXX/images/ généré
Prochaine étape : /ceasar:carousel-prod pour render le carousel final
```

## Schemas

### prompts.md (traçabilité)
```markdown
# Image prompts — preprod-XXX

## Slide 1
**Modèle :** Soul
**Prompt :** [le prompt complet utilisé]

## Slide 2
...
```

### meta.json (après update)
```json
{
  "preprod_id": "preprod-XXX",
  "design_id": "design-XXX",
  "da_id": "DA-NN",
  "topic": "string",
  "mode": "topic|reproduction",
  "created_at": "YYYY-MM-DD",
  "checkpoints_passed": ["copy", "images"],
  "models_used": ["Soul", "Nano Banana"]
}
```

## Règles clés
- **Pré-requis** : `preprod-XXX/content.json` doit exister (créé par `/ceasar:carousel-copy`)
- **Ne pas toucher au content.json** — responsabilité du skill carousel-copy
- **Validation obligatoire** aux 2 checkpoints
- **Higgsfield CLI** : Soul pour réaliste, Nano Banana pour éditorial/illustratif/3D
- **Numérotation** : preprod-XXX format 3 chiffres (matche celui créé par carousel-copy)
