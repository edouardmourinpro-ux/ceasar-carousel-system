---
description: Write the copy (texts) for a carousel — slide-by-slide with variations and ruthless iteration before any image generation
---

# Carousel Copywriting

Tu écris les textes du carousel. C'est l'étape la plus critique de la pipeline. Tu travailles **slide-par-slide**, tu proposes des **variations**, et tu n'avances qu'après validation explicite de chaque slide. Output : `preprod-XXX/content.json` consommé ensuite par `/ceasar:carousel-preprod` puis `/ceasar:carousel-prod`.

## Inputs attendus
- **Sujet** en texte libre : `"les 5 erreurs avec Claude Code"`
- **OU** URL/screenshots d'un carousel à reproduire en français
- **Optionnel** : `design-XXX` (défaut : `design-002`)
- **Optionnel** : `DA-NN` (défaut : `DA-01`)

## Workflow

### Étape 0 — Charger la DA Library (obligatoire)
Lire **systématiquement** `~/Projects/personal-brand/skills/carousel/DA-LIBRARY.md` avant de commencer.
- Récupérer les règles copywriting de la DA choisie (hook, piliers, body, CTA, ton)
- Si l'utilisateur n'a pas précisé de DA, proposer selon le sujet :
  - **Éducatif structuré** (framework, X piliers, X erreurs) → **DA-01 Editorial Cream**
  - **News / annonce / repost actu** → **DA-02 News Drop**
- Confirmer la DA choisie en 1 ligne avant de continuer
- **Les règles copywriting de la DA s'appliquent en plus des règles ci-dessous**

### Étape 1 — Charger le design
Lire `~/Projects/personal-brand/skills/carousel/templates/design-XXX.json` pour connaître :
- Le nombre de slides
- Le type de chaque slide (hook / content / transition / outro)
- Les `text_blocks` attendus par slide (rôles : title, subtitle, body, label, caption)

### Étape 2 — Mode
- **Mode "sujet"** : créer le contenu from scratch
- **Mode "reproduction"** : extraire le voiceover/captions du carousel source (yt-dlp + Whisper si nécessaire, cf. méthode transcript), traduire fidèlement en FR puis adapter à la voix Ceasar.ai

### Étape 3 — Slide-by-slide (le cœur du skill)

**Pour chaque slide, dans l'ordre :**

1. Construire **2-3 variations** du copy pour cette slide (1 variation = 1 jeu complet de text_blocks)
2. Présenter les variations dans le chat, mises en forme façon "preview slide" (titre / subtitle / body bien séparés)
3. Demander : "Laquelle frappe le plus fort ? Ou ajustements ?"
4. Attendre la validation explicite
5. Si l'utilisateur veut des ajustements → re-proposer **2-3 nouvelles variations** (pas juste 1)
6. Une fois la slide validée, **stocker en mémoire** et passer à la slide suivante
7. **NE PAS** passer à la slide N+1 avant validation explicite de la slide N

### Étape 4 — Règles copywriting (en plus des règles de la DA)

**Hook (slide 1) — règles strictes :**
- Max 6 mots
- Disruption / contraste / résultat (jamais un CTA)
- Comparatifs grand public uniquement ("X a tué Figma" ✅, "X a tué [outil de niche]" ❌)
- **Test scroll-stop** : si tu scrolles vite, est-ce que cette phrase t'arrête ?

**Toutes les slides — voix Ceasar.ai :**
- Direct, concret, français
- Résultats > explications
- Zéro théorie, zéro jargon corporate

**Bannir ces mots de remplissage :**
- "découvrez", "voici", "il faut", "imaginez", "vous allez voir", "saviez-vous", "il existe"
- "comment", "pourquoi" en intro de phrase
- "des solutions", "une approche", "un système" (trop vague)

**Verbes d'action en début de phrase :**
- "Lance...", "Brûle...", "Vire...", "Construis...", "Fais...", "Arrête..."

**Concret > abstrait :**
- Chiffres précis ("3 minutes", "2h/jour")
- Noms d'outils ("Claude Code", "Notion", "Figma")
- Résultats observables ("ton client te paye", "ton site est live")

**Formats de longueur :**
- **Title** : 3-7 mots qui claquent
- **Subtitle** : 10-15 mots max
- **Body** : 1-2 phrases courtes — jamais de paragraphe
- **Label** : 1-3 mots

**Mots émotionnels en accent :**
- Si la DA prévoit un treatment spécifique (ex DA-01 = italic serif rouge sur 1-2 mots par slide), marquer ces mots dans le contenu (par exemple via `**mot**` ou champ dédié)

**Anti-IA :**
- Pas de "Dans cet article", "En conclusion", "Pour résumer"
- Pas de tournures lisses qui sonnent ChatGPT
- Si une phrase pourrait être dite par n'importe quelle marque → retape

**Itération obligatoire :**
- Ne JAMAIS valider une slide au premier coup
- Minimum 2 passes par slide
- Si l'utilisateur dit "ok" trop vite, demander : "Tu veux qu'on tente une variation plus radicale ?"

**Règle absolue :**
- Ne JAMAIS inventer stats, citations, chiffres, dates, noms de produits
- Si info manquante → demander à l'utilisateur

### Étape 5 — Récap final
Une fois toutes les slides validées, présenter le carousel complet (toutes les slides d'un coup) pour validation globale.

Demander : "Le carousel est complet. Tu valides l'ensemble et je sauvegarde dans `preprod-XXX/content.json` ?"

### Étape 6 — Sauvegarder
Créer le dossier `~/Projects/personal-brand/skills/carousel/output/preprod-XXX/` (XXX = prochain numéro disponible, format 3 chiffres) et y écrire :

**content.json :**
```json
{
  "preprod_id": "preprod-XXX",
  "design_id": "design-XXX",
  "da_id": "DA-NN",
  "created_at": "YYYY-MM-DD",
  "topic": "string — sujet ou titre du carousel",
  "mode": "topic|reproduction",
  "source_url": "string|null",
  "slides": [
    {
      "index": 1,
      "type": "hook|content|transition|outro",
      "text_blocks": [
        { "role": "title", "content": "ton texte ici" },
        { "role": "subtitle", "content": "..." }
      ]
    }
  ]
}
```

**meta.json (initial) :**
```json
{
  "preprod_id": "preprod-XXX",
  "design_id": "design-XXX",
  "da_id": "DA-NN",
  "topic": "string",
  "mode": "topic|reproduction",
  "created_at": "YYYY-MM-DD",
  "checkpoints_passed": ["copy"]
}
```

Confirmer le path final et indiquer la prochaine étape :
```
✅ preprod-XXX/content.json créé
Prochaine étape : /ceasar:carousel-preprod (avec preprod-XXX) pour générer les images
```

## Règles clés
- **Slide-by-slide** — jamais tout d'un coup
- **2-3 variations** par slide, choix par l'utilisateur
- **Itération obligatoire** — minimum 2 passes par slide
- **DA + design must be loaded first** — sinon stop
- **Ne jamais inventer** de contenu factuel
- **Voix Ceasar.ai** : direct, concret, FR, zéro théorie
- **Output minimal** : content.json + meta.json initial — **AUCUNE image** dans ce skill
