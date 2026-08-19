# Bataille Navale — About

> **Bataille Navale GTK3** — Jeu de plateau naval 1 joueur vs IA, interface moderne, responsive et tour par tour strict.

![Icon](battleship-256.png)

---

## 1. Présentation

**Bataille Navale** est une réécriture complète de `battleshipPy-main` :

* **Avant** : `Tkinter` (`tk`, `ttk`), fenêtre fixe `1000x850`, `resizable(False)`, emojis.
* **Après** : `PyGObject GTK 3` (`gi.repository Gtk 3.0`), fenêtre **redimensionnable**, **responsive**, thème CSS navy, sans emojis, plateau lisible, package `.deb` et icône dédiée.

Règle classique : 5 navires à placer (Porte-avions 5, Croiseur 4, Sous-marin 3, Destroyer 3, Patrouilleur 2). Chaque joueur tire **une fois par tour** — toucher ne donne plus de tir supplémentaire. Le premier à couler toute la flotte adverse gagne.

---

## 2. Fonctionnalités

| Domaine | Détail |
|---|---|
| **Interface** | GTK 3 `HeaderBar`, `CssProvider` (gradient `#0f2540→#234876`), cartes `grid-frame` blanches arrondies, `status-banner`, `fleet-frame` |
| **Responsive** | `ScrolledWindow` + `size-allocate` — `< 980 px` grilles empilées verticalement, `< 700 px` flottes empilées. `Gtk.Grid` `hexpand/vexpand` + `homogeneous`, cellules `36 px min` (extensible) |
| **Plateau** | 2 grilles 10×10 `A-J / 1-10`, cellules `cell-water` `#4a9fd4→#2e6fa0`, `cell-ship` `#5b6b7e→#2c3e50`, `cell-hit` rouge, `cell-miss` bleu + **point jaune `#ffe600` 22 px**, `cell-sunk` bordeaux. Écriture **blanche** partout (`color: white` + `label white`) |
| **Lisibilité** | Codes 2 lettres `PA CR SM DE PT` en `15 px 900` `letter-spacing 0.7`, `38 px` mini, fond sombre contrasté |
| **Placement** | Clic gauche = poser, clic droit / touche `R` = pivoter `HORIZONTAL ↔ VERTICAL`, bouton `Réinitialiser` |
| **IA** | `ai_target_stack` — après un touché, empile les 4 voisins, vide la pile si coulé. Sinon tir aléatoire |
| **Tour par tour** | `self.player_turn` + `_set_player_turn()` — grille ennemie grisée hors tour, `GLib.timeout_add(800/900)` alternance stricte |
| **Packaging** | `.deb` `all` `1.0-1`, `Depends: python3, python3-gi, gir1.2-gtk-3.0`, `desktop` + icônes `hicolor 16→512 + scalable SVG` |

---

## 3. Installation

### Depuis le .deb (recommandé)

```bash
sudo dpkg -i battleship_1.0-1_all.deb
sudo apt-get install -f   # si dépendances manquantes

battleship                # lanceur /usr/bin/battleship
# ou menu Applications → Jeux → Bataille Navale
```

Désinstallation : `sudo dpkg -r battleship`

Contenu du `.deb` :

```
usr/bin/battleship
usr/share/battleship/battleship.py
usr/share/applications/battleship.desktop
usr/share/icons/hicolor/*/apps/battleship.png (16,32,48,64,128,256,512)
usr/share/icons/hicolor/scalable/apps/battleship.svg
usr/share/doc/battleship/{changelog.gz,copyright}
```

### Depuis les sources

```bash
sudo apt install python3 python3-gi gir1.2-gtk-3.0
python3 battleship.py
```

Test rapide : `python3 -m py_compile battleship.py && python3 -c "import gi; gi.require_version('Gtk','3.0'); from gi.repository import Gtk; print('GTK', Gtk.MAJOR_VERSION)"`

---

## 4. Utilisation

1. **Placement** — `Placez le Porte-avions (5) HORIZONTALEMENT - cliquez…` → clic gauche sur la grille gauche. `R` ou clic droit pour pivoter. `Réinitialiser` pour recommencer.
2. **Flotte déployée** — `Flotte deployee ! Cliquez sur la grille de droite…` → tour joueur activé (grille droite sensible).
3. **Tir** — clic sur zone ennemie :
   * `~` → eau → `A l'eau ! L'ordinateur reflechit...` (point **jaune**)
   * `✕` rouge → `TOUCHE ! A l'ordinateur de jouer...`
   * `COULE ! Vous avez detruit le …` → case `cell-sunk` bordeaux
4. **Tour IA** — `Touche en C4 ! A vous !` / `L'ordinateur a rate en … A vous !` — rendu de main automatique via `_set_player_turn(True)`.
5. **Fin** — `VICTOIRE !` / `DEFAITE !` → dialogue `Rejouer / Quitter`.

Raccourcis : `R` pivoter, `Nouvelle Partie` (HeaderBar + barre basse), `Quitter`.

---

## 5. Architecture

```
battleshipPy-main/
├── battleship.py          # 985 lignes — Ship + BattleshipWindow(Gtk.Window)
├── battleship.py: CSS     # 270 lignes — thème complet
├── battleship.py: build_ui() # HeaderBar, ScrolledWindow, grids_frame, fleet_container, action_bar
├── battleship.png / *.png / *.svg # icônes générées (Pillow)
├── battleship_1.0-1_all.deb
└── about.md              # ce fichier
```

Classes clés :

* `Ship(name, size, coords, hits, is_sunk())`
* `BattleshipWindow` — `GRID_SIZE=10`, `ship_codes`, `buttons[(gt,r,c)]`, `player_grid/computer_grid`, `player_shots/computer_shots`, `ai_target_stack`, `player_turn`

Méthodes : `reset_game()`, `_build_grid()`, `_make_grid_container()`, `_on_size_allocate()`, `attempt_place_ship()`, `player_shoot()`, `computer_turn()`, `get_smart_ai_shot()`, `add_adjacent_targets()`.

---

## 6. Icône

Générée avec **Pillow** (`512 → 16`) + SVG vectoriel.

* Fond `#0f2540` arrondi 92 px, reflet haut.
* Grille 5×5 blanche, eau `#4a9fd4`, navires `#2c3e50` bord `#162030`.
* Touches : `✕` rouge `#e74c3c`, ratés `•` jaune `#ffe600`.
* Texte `BATAILLE NAVALE` 28 px bold (≥256).

Fichiers : `battleship-*-*.png`, `battleship.svg` → `hicolor`.

---

## 7. Dépendances

```
python3
python3-gi
gir1.2-gtk-3.0
python3-pil (optionnel, génération icône uniquement)
```

GTK 3.24 testé sur Debian 13.

---

## 8. Licence & Crédit

* Source `battleshipPy-main` — réécriture GTK3 2026 par **P** <a@exemple.com>
* Licence **MIT** (`usr/share/doc/battleship/copyright`)
* Icône & CSS maison, police `DejaVuSans-Bold`

---

## 9. Roadmap

* Mode 2 joueurs / réseau
* Difficultés IA (aléatoire / chasse / probabilités)
* Son, animations `cell-hit` pulse, historique des tirs
* Sauvegarde `~/.config/battleship/`

---

