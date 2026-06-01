# 🎠 Ceasar.ia Carousel System

Pipeline complet pour produire des carousels Instagram à fort impact à partir d'un sujet, en utilisant **Claude Code** comme orchestrateur et **Higgsfield CLI / Gemini** pour la génération d'images.

`Sujet → copy → preprod (images) → prod (PNG 1080×1350)` — chaque étape avec des checkpoints validation pour éviter les pertes de temps et de crédits IA.

## 🔄 Pipeline en 1 image

```
   IDÉE / SUJET
        │
        ▼
┌─────────────────────────┐
│ /ceasar:carousel-copy   │  1. Écrit la copy (hook, slides, caption, CTA)
└─────────────────────────┘
        │ → output/preprod-XXX/content.json
        ▼
┌─────────────────────────┐
│ /ceasar:carousel-preprod│  2. Génère les images via IA
└─────────────────────────┘
        │ → output/preprod-XXX/images/slide-1...N.png
        ▼
┌─────────────────────────┐
│ /ceasar:carousel-prod   │  3. Render HTML → PNG 1080×1350
└─────────────────────────┘
        │ → output/final-XXX/slides/
        ▼
   POST INSTAGRAM
```

## 🧩 Structure du repo

```
ceasar-carousel-system/
├── commands/                    ← Skills Claude Code (à symlinker dans ~/.claude/commands/ceasar/)
│   ├── carousel-copy.md         ← étape 1 : copy
│   ├── carousel-preprod.md      ← étape 2 : images
│   ├── carousel-prod.md         ← étape 3 : rendu final
│   ├── carousel-design.md       ← extraction de DA depuis un viral
│   └── hook-gen.md              ← générateur de hooks FR
│
├── skills/                      ← Bibliothèques (à référencer depuis les skills)
│   ├── COVER-TEMPLATES.md       ← 6 covers signatures (slide 1 + slide N)
│   └── DA-LIBRARY.md            ← 3 body DAs (slides du milieu)
│
├── templates/                   ← Design specs JSON extraits de carousels viraux
│   ├── design-001.json
│   └── design-002.json
│
├── tools/
│   └── render.py                ← Playwright HTML → PNG 1080×1350
│
└── output/                      ← Exemples + référence visuelle
    ├── final-006/               ← Carousel complet shipped (6 slides "3 skills design")
    ├── template-02-example/     ← Template 02 — AI Breakthrough
    ├── template-03-sentinel/    ← Template 03 — Sentinel
    ├── template-04-genesis/     ← Template 04 — Genesis
    ├── template-05-chrome-halo/ ← Template 05 — Chrome Halo
    └── template-06-chrome-genesis/ ← Template 06 — Chrome Genesis
```

## 🚀 Setup

### Pré-requis

```bash
# Python + Playwright pour le rendu PNG
pip install playwright
playwright install chromium

# Higgsfield CLI (génération d'images primaire)
# Installation selon ta config : https://higgsfield.ai/

# Fallback Gemini via nano-banana CLI
bun install -g nano-banana
# Configurer GEMINI_API_KEY dans ~/.nano-banana/.env

# Claude Code
# https://docs.claude.com/claude-code
```

### Installation des skills

```bash
# Cloner le repo
git clone <repo-url> ~/Projects/ceasar-carousel-system
cd ~/Projects/ceasar-carousel-system

# Lier les skills à Claude Code (commandes /ceasar:*)
mkdir -p ~/.claude/commands/ceasar
ln -s ~/Projects/ceasar-carousel-system/commands/*.md ~/.claude/commands/ceasar/
```

Adapter les chemins dans les skills si tu héberges le système ailleurs (chercher `personal-brand/skills/carousel` dans les `.md` et remplacer par ton chemin).

## 🛠 Les 5 skills

| Skill | Rôle | Input | Output |
|---|---|---|---|
| `/ceasar:carousel-copy` | Écrit toute la copy du carousel | Sujet + cover (01-07) + body DA (01-03) + nb slides | `output/preprod-XXX/content.json` |
| `/ceasar:carousel-preprod` | Génère les images IA par slide | `preprod-XXX` | `output/preprod-XXX/images/slide-*.png` |
| `/ceasar:carousel-prod` | Render HTML → PNG 1080×1350 | `preprod-XXX` | `output/final-XXX/slides/slide-*.png` |
| `/ceasar:carousel-design` | Extrait une DA depuis un carousel viral | URL Instagram | Nouveau `templates/design-XXX.json` |
| `/ceasar:hook-gen` | Génère 10 hooks viraux FR | Idée + plateforme | 10 variations |

Chaque skill a des **checkpoints validation** pour que tu approuves avant que ça parte plus loin (copy avant images, prompts d'images avant génération, rendu slide 1 avant les autres).

## 🎨 Cover Templates (slide 1 + slide N — signature visuelle)

6 templates dans `skills/COVER-TEMPLATES.md`, chacun avec palette, fonts, layouts ASCII, prompts d'image type, catalogue de variations selon sujet :

| # | Nom | Hero visual | Quand |
|---|---|---|---|
| 01 | Cinematic Claude | Buste 3D close-up dramatique | Émotion, opinion, tuto |
| 02 | AI Breakthrough | Main qui jaillit d'un écran | Émergence, drop, transformation |
| 03 | Sentinel | Statue colossale yeux glow | Futur, échelle, mystère |
| 04 | Genesis | Statue cracked + lava terracotta | Awakening, transformation sacrée |
| 05 | Chrome Halo | Buste chrome + halo néon | Premium, luxe, iconique |
| 06 | Chrome Genesis | Chrome cracked + lava | Disruption, sci-fi horror premium |

**Brand commun** : palette terracotta `#E55B3C` + cream `#F5F0E5` + noir, typo Anton + Playfair Display Italic + équerres rouges. Tu peux mixer les 6 sur ton feed sans perdre la cohérence visuelle.

## 🧱 Body DAs (slides du milieu)

3 systèmes dans `skills/DA-LIBRARY.md` :

| # | DA | Format body | Quand |
|---|---|---|---|
| 01 | Editorial Cream | Mockups UI + framework | Tutos structurés (3-5 piliers) |
| 02 | News Drop | Talking head + product card | Relais d'autorité (2-3 slides max) |
| 03 | Cinematic Promo | Multi-mood narrative | Lancement produit |

## 💡 Exemple de workflow complet

```bash
# 1. Idée : "Les 3 skills design pour fix l'IA slop"
# Lancer Claude Code dans le projet
claude

# 2. Génère la copy
/ceasar:carousel-copy
# → On précise : sujet, cover 01 (Cinematic Claude), body DA-01 (Editorial Cream), 6 slides
# → Output : output/preprod-006/content.json
# → Checkpoint : tu valides la copy

# 3. Génère les images
/ceasar:carousel-preprod preprod-006
# → Génère 4 slides image (1 hook + 3 piliers), slides 5+6 en pure CSS
# → Checkpoints : prompts d'image, puis images générées

# 4. Render final
/ceasar:carousel-prod preprod-006
# → Écrit 6 HTML, render Playwright → PNG 1080×1350
# → Checkpoint : slide 1 d'abord, puis les autres
# → Output : output/final-006/slides/

# 5. Drag-drop dans Instagram + caption de content.json
```

L'exemple complet est dans `output/final-006/` — 6 slides PNG prêtes Instagram.

## 🛠 Stack technique

- **Orchestration** : [Claude Code](https://docs.claude.com/claude-code) (lit les skills `.md`, exécute le workflow)
- **Génération copy** : Claude (intégré aux skills)
- **Génération images** : Higgsfield CLI (Soul réaliste / Nano Banana 2 éditorial) → fallback Gemini via `nano-banana`
- **Render PNG** : Playwright Chromium (Python) via `tools/render.py`
- **Format final** : 1080×1350 (Instagram carousel 4:5)

## 🎯 Customisation

### Ajouter un cover template

1. Générer un slide 1 + slide N qui représentent ta signature
2. Documenter dans `skills/COVER-TEMPLATES.md` : palette, fonts, layouts ASCII, prompts d'image type, catalogue de variations
3. Sauvegarder les images de référence dans `output/template-XX-name/`

### Ajouter un body DA

1. Trouver un carousel viral à reproduire
2. Lancer `/ceasar:carousel-design <URL>` → extrait automatiquement la DA en JSON
3. Sauver dans `templates/design-XXX.json`
4. Documenter dans `skills/DA-LIBRARY.md`

### Mixer cover + body

Un carousel = 1 cover (01-06) + 1 body DA (01-03). Choisis selon le mood du sujet, le pipeline gère le reste.

## 🎬 Crédits

Système conçu et construit pour [Ceasar.ia](https://www.instagram.com/ceasar.ia/) — référence FR Claude Code & agents IA.

Open-sourced pour la communauté Claude Code FR.
