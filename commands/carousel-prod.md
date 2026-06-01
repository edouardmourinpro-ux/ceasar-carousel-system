---
description: Render final carousel PNG slides from a preprod folder + design template, ready to post on Instagram
---

# Carousel Production

Tu prends un preprod (textes + images générées) + le design correspondant, et tu génères les slides PNG finales prêtes à poster sur Instagram (1080x1350).

## Inputs attendus
- `preprod-XXX` ID (défaut : dernier en date dans `~/Projects/personal-brand/skills/carousel/output/`)

## Setup (one-time)
Si Playwright n'est pas installé sur la machine, premier run :
```bash
pip install playwright
playwright install chromium
```

## Workflow en 6 étapes

### Étape 0 — Charger la DA Library
Lire `~/Projects/personal-brand/skills/carousel/DA-LIBRARY.md` pour récupérer le système visuel à appliquer.
- Lire le `preprod-XXX/meta.json` : si un champ `da_id` est présent, utiliser cette DA ; sinon défaut **DA-01**
- Toutes les contraintes typographiques, palette, frame technique, layouts spécifiques de la DA s'appliquent au render HTML

### Étape 1 — Charger les données
- Lister `~/Projects/personal-brand/skills/carousel/output/preprod-*` → prendre le plus récent si pas d'ID fourni
- Lire `preprod-XXX/content.json` et `preprod-XXX/meta.json`
- Récupérer `design_id` depuis le meta
- Lire `~/Projects/personal-brand/skills/carousel/templates/design-XXX.json`
- Lister les images dans `preprod-XXX/images/` (paths absolus, à utiliser dans les HTML)

### Étape 2 — Générer 1 HTML par slide
Créer le dossier `~/Projects/personal-brand/skills/carousel/output/final-XXX/html/` et y écrire un fichier `slide-N.html` par slide.

**Chaque HTML doit reproduire le design fidèlement (pixel-near) selon la DA + design choisis :**
- Container exact 1080x1350 (Instagram carousel 4:5)
- **Appliquer le système visuel de la DA** : background, palette, Google Fonts qui matchent la typo de la DA (avec fallbacks raisonnables), frame technique constant si défini (ex DA-01 = équerres rouges + handle + page number + bottom caption)
- Pour chaque `text_block` du content :
  - Position : `vertical` (top/center/bottom) + `horizontal` (left/center/right)
  - Size relative : `xl` ≈ 96-120px, `l` ≈ 64-80px, `m` ≈ 40-52px, `s` ≈ 24-32px (ajuste selon le design)
  - Alignment, color (via `color_role` → couleur de la DA), transform (uppercase, italic)
  - **Mots émotionnels en accent** : si la DA prévoit un treatment spécifique (ex DA-01 = italic serif rouge sur 1-2 mots par slide), l'appliquer
- Si image présente :
  - Placer selon `image.position` (full/top/bottom/left/right/center) et `image.size`
  - Path absolu vers `preprod-XXX/images/slide-N.png` ou `.jpeg` (file://)
  - Si `text_on_image_treatment` défini → appliquer overlay/gradient/solid_box/blur
- **CSS inline ou `<style>` self-contained** — pas de dépendances externes sauf Google Fonts

**Référence pixel-near à la DA + design = c'est le job principal du skill.** Sois précis sur tailles, espacements, contrastes, hiérarchie typographique.

### Étape 3 — 🛑 CHECKPOINT : preview slide 1
Render uniquement la slide 1 (le hook) via le helper Python :
```bash
python ~/Projects/personal-brand/skills/carousel/tools/render.py \
  --input ~/Projects/personal-brand/skills/carousel/output/final-XXX/html/ \
  --output /tmp/carousel-preview/
```

Présenter le PNG résultant dans le chat (juste slide-1). Demander : "OK pour cette qualité, je render le reste ? Ou ajustements à faire sur le HTML/CSS ?"

Si ajustements → modifier les HTML, re-render slide 1, re-présenter.

### Étape 4 — Render full via Playwright
Une fois validé :
```bash
python ~/Projects/personal-brand/skills/carousel/tools/render.py \
  --input ~/Projects/personal-brand/skills/carousel/output/final-XXX/html/ \
  --output ~/Projects/personal-brand/skills/carousel/output/final-XXX/slides/
```

### Étape 5 — Sauvegarder meta.json
Écrire `~/Projects/personal-brand/skills/carousel/output/final-XXX/meta.json` :
```json
{
  "final_id": "final-XXX",
  "preprod_id": "preprod-XXX",
  "design_id": "design-XXX",
  "rendered_at": "YYYY-MM-DD",
  "slide_count": N,
  "format": "1080x1350"
}
```

### Étape 6 — Confirmer
Annoncer dans le chat :
- Path final : `~/Projects/personal-brand/skills/carousel/output/final-XXX/slides/`
- Nombre de slides rendues
- Commande pour ouvrir le dossier :
  ```bash
  open ~/Projects/personal-brand/skills/carousel/output/final-XXX/slides/
  ```

## Structure finale
```
final-XXX/
├── slides/
│   ├── slide-1.png   # 1080x1350
│   └── ...
├── html/             # HTML sources (debug/itération facile)
└── meta.json
```

## Numérotation
`final-XXX` matche `preprod-XXX` (traçabilité 1:1). Si preprod-001 → final-001.

## Règles clés
- **Pixel-fidèle au design** — c'est la promesse du skill
- **Format strict** : 1080x1350 (Instagram carousel 4:5)
- **Self-contained HTML** : CSS inline, pas de dépendances locales
- **Google Fonts** OK via CDN (chargé au render)
- **Checkpoint après slide 1** : ne render le reste qu'après OK utilisateur
- **Itération facile** : si une slide doit changer, on modifie le HTML et on re-render uniquement celle-là
