# Scripts Karuta

Ces scripts sont conçus pour assister à la gestion et à la création de decks Karuta.

**Attention :** Si le deck n'est pas dans le dossier parent des scripts, utilisez le paramètre `--deck-path CHEMIN_DU_DECK`.

## Scripts Disponibles

### download-audio.py

Télécharge et normalise les fichiers audio pour le deck à partir des URLs YouTube spécifiées dans `deck.json`.

**Dépendances :**
- `pip install yt-dlp`
- ffmpeg (installation système : sur Windows `winget install ffmpeg`, sur Debian-like `apt install ffmpeg`)

**Arguments :**
- `--deck-path CHEMIN` : Chemin vers le dossier du deck (défaut : dossier parent des scripts)
- `-f, --force` : Force le re-téléchargement même si le fichier existe déjà

**Utilisation :**
```bash
python download-audio.py [--deck-path CHEMIN] [--force]
```

### gen-readme.py

Génère automatiquement le fichier README.md du deck basé sur les informations dans `deck.json`.

**Dépendances :** Aucune (utilise uniquement la bibliothèque standard Python)

**Arguments :**
- `--deck-path CHEMIN` : Chemin vers le dossier du deck (défaut : dossier parent des scripts)

**Utilisation :**
```bash
python gen-readme.py [--deck-path CHEMIN]
```

### gen-cards-pdf.py

Génère un PDF contenant toutes les cartes du deck, prêtes pour l'impression.

**Dépendances :**
- `pip install fpdf2`

**Arguments :**
- `--deck-path CHEMIN` : Chemin vers le dossier du deck (défaut : dossier parent des scripts)
- `--output-path CHEMIN` : Chemin vers le dossier de sortie (défaut : `../build`)
- `--include LISTE_IDS` : Liste séparée par des virgules des IDs de cartes à inclure (ex: `1,3,5`)

**Utilisation :**
```bash
python gen-cards-pdf.py [--deck-path CHEMIN] [--output-path CHEMIN] [--include 1,2,3]
```

### new-to-old-convert.py

Convertit un deck au nouveau format vers l'ancien format compatible avec les applications existantes.

**Dépendances :**
- `pip install pillow numpy`

**Arguments :**
- `--deck-path CHEMIN` : Chemin vers le dossier du deck (défaut : dossier parent des scripts)
- `--output-path CHEMIN` : Chemin vers le dossier de sortie (défaut : `../build`)

**Utilisation :**
```bash
python new-to-old-convert.py [--deck-path CHEMIN] [--output-path CHEMIN]
```