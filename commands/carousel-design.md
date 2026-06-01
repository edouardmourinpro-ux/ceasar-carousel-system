---
description: Extract design system from a viral carousel into reusable JSON template
---

# Carousel Design Extractor

Tu extrais le design d'un carousel viral en JSON réutilisable pour la production de futurs carousels Ceasar.ai.

## Inputs attendus
- Screenshots des slides du carousel (1 par slide minimum)
- Optionnel : URL source

## Ta mission
Analyser visuellement chaque slide et extraire le **design system** (pas le contenu).
Le contenu (textes, sujets) sera remplacé plus tard. Toi tu captures le LOOK.

## Ce que tu DOIS extraire

### Global
- **Couleurs** : background, texte principal, texte secondaire, accents (codes hex précis)
- **Typographie** : famille estimée, weight, style (italic, uppercase), tailles relatives
- **Mood / vibe** : 1 phrase qui décrit l'esprit global (ex: "minimaliste éditorial sombre", "bold rétro coloré", "tech brutaliste")

### Par slide
- **Type** : hook | content | transition | outro
- **Layout** : présence d'image, position de l'image
- **Forme des textes** : alignement, transformations (uppercase, italic)
- **Position des textes** (vertical + horizontal)
- **Style d'image** (si image présente) : description courte pour pouvoir générer une image équivalente avec Gemini plus tard (ex: "photo réaliste sombre cinéma", "illustration plate colorée", "screenshot d'app")
- **Traitement texte-sur-image** (si texte sur image) : overlay sombre, dégradé, solid box, blur, none
- **Slide 1 (hook)** : critique — capture précisément le pattern (image full bg + gros texte ? texte centré ? overlay ?)

## Ce que tu IGNORES
- Le contenu textuel exact (on s'en fout — on remplacera)
- Le nombre total de slides (variable)
- Le CTA final
- Logo / handle / branding du créateur

## Output : JSON structure

```json
{
  "design_id": "design-XXX",
  "source_url": "string|null",
  "extracted_at": "YYYY-MM-DD",
  "global": {
    "mood": "string description en 1 phrase",
    "colors": {
      "background": "#hex",
      "primary_text": "#hex",
      "secondary_text": "#hex",
      "accent": "#hex"
    },
    "fonts": {
      "title": { "family_estimate": "string", "weight": "string", "transform": "string|null" },
      "body": { "family_estimate": "string", "weight": "string", "transform": "string|null" }
    }
  },
  "slides": [
    {
      "index": 1,
      "type": "hook|content|transition|outro",
      "background": { "type": "image|color|gradient", "description": "string" },
      "has_image": true,
      "image": {
        "position": "full|top|bottom|left|right|center",
        "size": "full|half|third|small",
        "style": "description courte pour Gemini"
      },
      "text_on_image_treatment": {
        "type": "overlay|gradient|solid_box|blur|none",
        "color": "#hex|null",
        "opacity": "0.0-1.0|null"
      },
      "text_blocks": [
        {
          "role": "title|subtitle|body|caption",
          "position": { "vertical": "top|center|bottom", "horizontal": "left|center|right" },
          "size_relative": "xl|l|m|s",
          "alignment": "left|center|right",
          "color_role": "primary_text|secondary_text|accent",
          "transform": "uppercase|none"
        }
      ]
    }
  ]
}
```

## Workflow d'exécution

1. Analyse chaque screenshot
2. Extrait les couleurs (sois précis sur les hex)
3. Identifie le mood global
4. Pour chaque slide : layout, image style, traitement texte-sur-image, text blocks
5. **Présente le JSON dans le chat** (ne sauvegarde PAS encore)
6. Attends la validation utilisateur
7. Une fois validé, sauvegarde dans `~/Projects/personal-brand/skills/carousel/templates/design-XXX.json` (XXX = prochain numéro disponible, format à 3 chiffres)
8. Confirme le path final
