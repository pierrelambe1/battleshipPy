#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import gi
gi.require_version("Gtk", "3.0")
from gi.repository import Gtk, Gdk, GLib, Pango
import random


CSS = """
window {
    background-color: #eef2f7;
}

headerbar {
    background: linear-gradient(to right, #0f2540, #1e3a5f, #234876);
    color: white;
    border: none;
    box-shadow: 0 2px 8px rgba(0,0,0,0.25);
}
headerbar label {
    color: white;
}
headerbar button {
    background: rgba(255,255,255,0.12);
    border: 1px solid rgba(255,255,255,0.2);
    color: white;
    border-radius: 8px;
    padding: 6px 14px;
    transition: all 200ms ease;
}
headerbar button:hover {
    background: rgba(255,255,255,0.2);
}
headerbar button:active {
    background: rgba(0,0,0,0.2);
}

.title-main {
    font-size: 22px;
    font-weight: 800;
    letter-spacing: 1.5px;
    color: #0f2540;
    margin-top: 8px;
}

.status-banner {
    background: linear-gradient(to right, #ffffff, #f8fafc);
    border: 1px solid #dbe4ef;
    border-radius: 12px;
    padding: 12px 18px;
    margin: 8px 0;
    box-shadow: 0 2px 6px rgba(15,37,64,0.06);
}
.status-label {
    font-size: 14px;
    font-weight: 700;
    color: #c0392b;
}

.orient-btn {
    background: linear-gradient(to bottom, #f39c12, #e67e22);
    color: white;
    font-weight: 800;
    font-size: 12px;
    border-radius: 10px;
    padding: 10px 18px;
    border: none;
    box-shadow: 0 3px 8px rgba(243,156,18,0.35);
    transition: all 200ms ease;
}
.orient-btn:hover {
    background: linear-gradient(to bottom, #f5b041, #eb984e);
    box-shadow: 0 4px 12px rgba(243,156,18,0.45);
}
.orient-btn:disabled {
    opacity: 0.45;
}

.secondary-btn {
    background: white;
    color: #34495e;
    border: 1px solid #d5dbdb;
    border-radius: 10px;
    padding: 10px 16px;
    font-weight: 700;
    transition: all 150ms ease;
}
.secondary-btn:hover {
    background: #f8f9fa;
    border-color: #aab7b8;
}

.grid-frame {
    background: white;
    border-radius: 14px;
    border: 1px solid #dbe4ef;
    box-shadow: 0 4px 18px rgba(15,37,64,0.08);
    padding: 10px;
}
.grid-frame label {
    color: #2c3e50;
}
.grid-title-player {
    font-size: 13px;
    font-weight: 800;
    color: #1a5276;
    padding: 6px 0 8px 0;
}
.grid-title-enemy {
    font-size: 13px;
    font-weight: 800;
    color: #7d3c98;
    padding: 6px 0 8px 0;
}
.coord-label {
    font-size: 11px;
    font-weight: 700;
    color: #5d6d7e;
    min-width: 24px;
    min-height: 24px;
}

.cell {
    border-radius: 9px;
    font-weight: 800;
    font-size: 14px;
    border: 1px solid transparent;
    transition: all 120ms ease;
    min-width: 36px;
    min-height: 36px;
    padding: 0;
    color: white;
}
.cell label {
    color: white;
}
.cell:hover {
    box-shadow: 0 2px 8px rgba(0,0,0,0.15);
    border-color: rgba(255,255,255,0.6);
}

.cell-water {
    background: linear-gradient(to bottom, #4a9fd4, #2e6fa0);
    color: white;
    border-color: #3a8abf;
    font-size: 16px;
    font-weight: 700;
}
.cell-water label {
    color: white;
}
.cell-water:hover {
    background: linear-gradient(to bottom, #5ab0e6, #3a84bc);
}

.cell-ship {
    background: linear-gradient(to bottom, #5b6b7e, #2c3e50);
    color: white;
    border-color: #1a252f;
    border-width: 1.6px;
    font-size: 15px;
    font-weight: 900;
    letter-spacing: 0.7px;
    box-shadow: inset 0 1px 0 rgba(255,255,255,0.22), 0 2px 6px rgba(0,0,0,0.28);
}
.cell-ship label {
    color: white;
}
.cell-ship:hover {
    background: linear-gradient(to bottom, #6a7d92, #34495e);
    border-color: #1a252f;
}

.cell-hit {
    background: linear-gradient(to bottom, #ff6b6b, #e74c3c);
    color: white;
    border-color: #c0392b;
    box-shadow: 0 2px 8px rgba(231,76,60,0.4);
    font-size: 17px;
    font-weight: 900;
}
.cell-hit label {
    color: white;
}
.cell-miss {
    background: linear-gradient(to bottom, #5dade2, #2e86c1);
    color: #ffe600;
    border-color: #3498db;
    font-size: 22px;
    font-weight: 900;
}
.cell-miss label {
    color: #ffe600;
}
.cell-sunk {
    background: linear-gradient(to bottom, #922b21, #641e16);
    color: white;
    border-color: #4a0f0a;
    box-shadow: 0 2px 10px rgba(100,30,22,0.5);
    font-size: 15px;
    font-weight: 900;
    letter-spacing: 0.7px;
}
.cell-sunk label {
    color: white;
}

.fleet-frame {
    background: white;
    border-radius: 14px;
    border: 1px solid #dbe4ef;
    box-shadow: 0 4px 16px rgba(15,37,64,0.06);
}
.fleet-frame > label {
    font-weight: 800;
    font-size: 13px;
}
.fleet-frame-player > label {
    color: #1a5276;
}
.fleet-frame-enemy > label {
    color: #6c3483;
}
.fleet-row {
    padding: 7px 12px;
    border-radius: 8px;
    margin: 2px 6px;
    background: #f8f9fa;
    border: 1px solid #eaf2f8;
}
.fleet-row-sunk {
    background: linear-gradient(to right, #fdedec, #fadbd8);
    border-color: #f5b7b1;
}
.fleet-name {
    font-weight: 700;
    font-size: 11px;
    color: #2c3e50;
}
.fleet-status-ok {
    font-size: 11px;
    color: #27ae60;
    font-weight: 700;
}
.fleet-status-sunk {
    font-size: 11px;
    color: #c0392b;
    font-weight: 800;
}
.fleet-status-intact {
    font-size: 11px;
    color: #7f8c8d;
}

.tip-label {
    color: #7f8c8d;
    font-style: italic;
    font-size: 11px;
    margin-top: 6px;
}

.action-bar button {
    border-radius: 10px;
    font-weight: 800;
    padding: 9px 18px;
}
.btn-new {
    background: linear-gradient(to bottom, #2e86c1, #1a5276);
    color: white;
    border: none;
    box-shadow: 0 3px 10px rgba(26,82,118,0.3);
}
.btn-new:hover {
    background: linear-gradient(to bottom, #3498db, #2471a3);
}
.btn-quit {
    background: white;
    color: #c0392b;
    border: 1px solid #e6b0aa;
}
.btn-quit:hover {
    background: #fdedec;
    border-color: #c0392b;
}
"""


class Ship:
    """Classe représentant un navire"""
    def __init__(self, name, size):
        self.name = name
        self.size = size
        self.coords = []
        self.hits = 0

    def is_sunk(self):
        return self.hits >= self.size


class BattleshipWindow(Gtk.Window):
    def __init__(self):
        super().__init__(title="Bataille Navale")
        self.set_default_size(1120, 860)
        self.set_position(Gtk.WindowPosition.CENTER)
        self.set_resizable(True)
        self.set_size_request(680, 620)
        self._breakpoint = 980
        self.connect("destroy", Gtk.main_quit)
        self.connect("size-allocate", self._on_size_allocate)

        # --- CSS ---
        provider = Gtk.CssProvider()
        provider.load_from_data(CSS.encode())
        Gtk.StyleContext.add_provider_for_screen(
            Gdk.Screen.get_default(), provider, Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION
        )

        # --- Config jeu ---
        self.GRID_SIZE = 10
        self.buttons = {}  # (grid_type, r, c) -> Gtk.Button
        self.ships_config = [
            ("Porte-avions", 5),
            ("Croiseur", 4),
            ("Sous-marin", 3),
            ("Destroyer", 3),
            ("Patrouilleur", 2),
        ]
        self.ship_codes = {
            "Porte-avions": "PA",
            "Croiseur": "CR",
            "Sous-marin": "SM",
            "Destroyer": "DE",
            "Patrouilleur": "PT",
        }
        self.player_ship_labels = {}
        self.computer_ship_labels = {}
        self.player_ship_rows = {}
        self.computer_ship_rows = {}
        self.ai_target_stack = []

        self.build_ui()
        self.reset_game()
        self.show_all()

    # ------------------------------------------------------------------ UI
    def build_ui(self):
        # HeaderBar
        hb = Gtk.HeaderBar()
        hb.set_show_close_button(True)
        hb.set_title("Bataille Navale")
        hb.set_subtitle("GTK3 - IA Avancee")
        self.set_titlebar(hb)

        btn_new_hb = Gtk.Button(label="Nouvelle Partie")
        btn_new_hb.connect("clicked", lambda *_: self.reset_game())
        hb.pack_start(btn_new_hb)

        btn_quit_hb = Gtk.Button(label="Quitter")
        btn_quit_hb.connect("clicked", lambda *_: Gtk.main_quit())
        hb.pack_end(btn_quit_hb)

        # ScrolledWindow pour le responsive (scroll si très petit écran)
        self.scrolled = Gtk.ScrolledWindow()
        self.scrolled.set_policy(Gtk.PolicyType.NEVER, Gtk.PolicyType.AUTOMATIC)
        self.scrolled.set_hexpand(True)
        self.scrolled.set_vexpand(True)
        # overlay pour éviter le flash des scrollbars
        self.scrolled.set_propagate_natural_height(True)
        self.add(self.scrolled)

        # Viewport interne pour permettre le centrage
        viewport_outer = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=0)
        viewport_outer.set_hexpand(True)
        viewport_outer.set_vexpand(True)
        self.scrolled.add(viewport_outer)

        # Conteneur principal (centré avec marges, expansible)
        outer = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=0)
        outer.set_border_width(14)
        outer.set_hexpand(True)
        outer.set_vexpand(True)
        outer.set_halign(Gtk.Align.FILL)
        outer.set_valign(Gtk.Align.FILL)
        viewport_outer.pack_start(outer, True, True, 0)
        self.outer = outer

        # Titre
        title = Gtk.Label(label="BATAILLE NAVALE")
        title.get_style_context().add_class("title-main")
        outer.pack_start(title, False, False, 0)

        # Bannière statut
        status_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=0)
        status_box.get_style_context().add_class("status-banner")
        outer.pack_start(status_box, False, False, 8)

        self.status_label = Gtk.Label(label="Préparez-vous à placer votre flotte !")
        self.status_label.get_style_context().add_class("status-label")
        self.status_label.set_line_wrap(True)
        self.status_label.set_justify(Gtk.Justification.CENTER)
        status_box.pack_start(self.status_label, False, False, 0)

        # Contrôles de placement
        self.placement_controls = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
        self.placement_controls.set_halign(Gtk.Align.CENTER)
        outer.pack_start(self.placement_controls, False, False, 4)

        self.orient_btn = Gtk.Button(label="HORIZONTAL - (R / Clic droit pour pivoter)")
        self.orient_btn.get_style_context().add_class("orient-btn")
        self.orient_btn.connect("clicked", lambda *_: self.toggle_orientation())
        self.placement_controls.pack_start(self.orient_btn, False, False, 0)

        self.reset_place_btn = Gtk.Button(label="Reinitialiser")
        self.reset_place_btn.get_style_context().add_class("secondary-btn")
        self.reset_place_btn.connect("clicked", lambda *_: self.reset_placement())
        self.placement_controls.pack_start(self.reset_place_btn, False, False, 0)

        # Zone des 2 grilles — responsive (HBOX → VBOX si étroit)
        self.grids_frame = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=16)
        self.grids_frame.set_halign(Gtk.Align.FILL)
        self.grids_frame.set_hexpand(True)
        self.grids_frame.set_vexpand(True)
        outer.pack_start(self.grids_frame, True, True, 10)

        # Fleet status container — responsive
        fleet_container = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=16)
        fleet_container.set_homogeneous(True)
        fleet_container.set_hexpand(True)
        fleet_container.set_halign(Gtk.Align.FILL)
        self.fleet_container = fleet_container
        outer.pack_start(fleet_container, False, False, 4)

        # Flotte joueur
        self.player_fleet_frame = Gtk.Frame(label="  Votre Flotte  ")
        self.player_fleet_frame.get_style_context().add_class("fleet-frame")
        self.player_fleet_frame.get_style_context().add_class("fleet-frame-player")
        self.player_fleet_frame.set_label_align(0.5, 0.5)
        fleet_container.pack_start(self.player_fleet_frame, True, True, 0)

        pf_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=2)
        pf_box.set_border_width(10)
        self.player_fleet_frame.add(pf_box)
        self.player_fleet_box = pf_box

        for name, size in self.ships_config:
            row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
            row.get_style_context().add_class("fleet-row")
            pf_box.pack_start(row, False, False, 1)

            dot = Gtk.Label(label="●")
            dot.get_style_context().add_class("fleet-name")
            # couleur par navire
            dot.set_markup(f'<span foreground="#2c3e50" weight="bold">●</span>')
            row.pack_start(dot, False, False, 0)

            name_lbl = Gtk.Label(label=f"{name}  ({size})")
            name_lbl.get_style_context().add_class("fleet-name")
            name_lbl.set_halign(Gtk.Align.START)
            name_lbl.set_hexpand(True)
            row.pack_start(name_lbl, True, True, 0)

            status_lbl = Gtk.Label(label="—  Intact")
            status_lbl.get_style_context().add_class("fleet-status-intact")
            status_lbl.set_halign(Gtk.Align.END)
            row.pack_start(status_lbl, False, False, 0)

            self.player_ship_labels[name] = status_lbl
            self.player_ship_rows[name] = row

        # Flotte ennemie
        self.computer_fleet_frame = Gtk.Frame(label="  Flotte Ennemie  ")
        self.computer_fleet_frame.get_style_context().add_class("fleet-frame")
        self.computer_fleet_frame.get_style_context().add_class("fleet-frame-enemy")
        self.computer_fleet_frame.set_label_align(0.5, 0.5)
        fleet_container.pack_start(self.computer_fleet_frame, True, True, 0)

        cf_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=2)
        cf_box.set_border_width(10)
        self.computer_fleet_frame.add(cf_box)
        self.computer_fleet_box = cf_box

        for name, size in self.ships_config:
            row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
            row.get_style_context().add_class("fleet-row")
            cf_box.pack_start(row, False, False, 1)

            dot = Gtk.Label()
            dot.set_markup(f'<span foreground="#6c3483" weight="bold">●</span>')
            row.pack_start(dot, False, False, 0)

            name_lbl = Gtk.Label(label=f"{name}  ({size})")
            name_lbl.get_style_context().add_class("fleet-name")
            name_lbl.set_halign(Gtk.Align.START)
            name_lbl.set_hexpand(True)
            row.pack_start(name_lbl, True, True, 0)

            status_lbl = Gtk.Label(label="—  Intact")
            status_lbl.get_style_context().add_class("fleet-status-intact")
            status_lbl.set_halign(Gtk.Align.END)
            row.pack_start(status_lbl, False, False, 0)

            self.computer_ship_labels[name] = status_lbl
            self.computer_ship_rows[name] = row

        # Barre d'actions bas
        action_bar = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=12)
        action_bar.get_style_context().add_class("action-bar")
        action_bar.set_halign(Gtk.Align.CENTER)
        action_bar.set_hexpand(True)
        outer.pack_start(action_bar, False, False, 10)

        btn_new = Gtk.Button(label="Nouvelle Partie")
        btn_new.get_style_context().add_class("btn-new")
        btn_new.connect("clicked", lambda *_: self.reset_game())
        action_bar.pack_start(btn_new, False, False, 0)

        btn_quit = Gtk.Button(label="Quitter")
        btn_quit.get_style_context().add_class("btn-quit")
        btn_quit.connect("clicked", lambda *_: Gtk.main_quit())
        action_bar.pack_start(btn_quit, False, False, 0)

        # Astuce
        tip = Gtk.Label(label="Astuce : l'ordinateur traque vos navires - un touche lui revele les cases adjacentes !  •  Clic droit / touche R pour pivoter")
        tip.get_style_context().add_class("tip-label")
        tip.set_line_wrap(True)
        tip.set_justify(Gtk.Justification.CENTER)
        outer.pack_start(tip, False, False, 2)

        # Raccourci clavier R
        self.connect("key-press-event", self.on_key_press)

    # ------------------------------------------------------------------ Helpers UI
    def _clear_grids(self):
        for child in self.grids_frame.get_children():
            self.grids_frame.remove(child)
            child.destroy()

    def _build_grid(self, parent_box, grid_type):
        """
        grid_type 0 = joueur, 1 = ordinateur
        Responsive : Grid homogène + boutons hexpand/vexpand
        """
        title_text = "Vos Navires - Clic gauche : poser  •  Clic droit : pivoter" if grid_type == 0 else "Zone de Tir - Ordinateur"
        title = Gtk.Label(label=title_text)
        title.get_style_context().add_class("grid-title-player" if grid_type == 0 else "grid-title-enemy")
        title.set_halign(Gtk.Align.CENTER)
        title.set_line_wrap(True)
        title.set_justify(Gtk.Justification.CENTER)
        parent_box.pack_start(title, False, False, 0)

        grid = Gtk.Grid()
        grid.set_row_spacing(2)
        grid.set_column_spacing(2)
        grid.set_halign(Gtk.Align.FILL)
        grid.set_valign(Gtk.Align.FILL)
        grid.set_hexpand(True)
        grid.set_vexpand(True)
        grid.set_row_homogeneous(True)
        grid.set_column_homogeneous(True)
        parent_box.pack_start(grid, True, True, 0)

        # garder une ref pour le responsive square (optionnel)
        if grid_type == 0:
            self.player_grid_widget = grid
        else:
            self.computer_grid_widget = grid

        # coin vide
        corner = Gtk.Label(label="")
        corner.get_style_context().add_class("coord-label")
        corner.set_hexpand(True)
        corner.set_vexpand(True)
        grid.attach(corner, 0, 0, 1, 1)

        # en-têtes colonnes A-J
        for c in range(self.GRID_SIZE):
            lbl = Gtk.Label(label=chr(65 + c))
            lbl.get_style_context().add_class("coord-label")
            lbl.set_hexpand(True)
            lbl.set_vexpand(True)
            lbl.set_halign(Gtk.Align.FILL)
            lbl.set_valign(Gtk.Align.FILL)
            grid.attach(lbl, c + 1, 0, 1, 1)

        # lignes
        for r in range(self.GRID_SIZE):
            row_lbl = Gtk.Label(label=str(r + 1))
            row_lbl.get_style_context().add_class("coord-label")
            row_lbl.set_hexpand(True)
            row_lbl.set_vexpand(True)
            row_lbl.set_halign(Gtk.Align.FILL)
            row_lbl.set_valign(Gtk.Align.FILL)
            grid.attach(row_lbl, 0, r + 1, 1, 1)

            for c in range(self.GRID_SIZE):
                btn = Gtk.Button(label="~")
                # taille minimale lisible pour 2 lettres (PA/CR...), s'étire avec la fenêtre
                btn.set_size_request(38, 38)
                btn.set_hexpand(True)
                btn.set_vexpand(True)
                btn.set_halign(Gtk.Align.FILL)
                btn.set_valign(Gtk.Align.FILL)
                btn.get_style_context().add_class("cell")
                btn.get_style_context().add_class("cell-water")
                # stock coords
                btn._r = r
                btn._c = c
                btn._grid_type = grid_type

                # Clic gauche
                btn.connect("clicked", self.on_cell_clicked)
                # Clic droit : pivoter en mode placement
                btn.connect("button-press-event", self.on_cell_button_press)
                btn.add_events(Gdk.EventMask.BUTTON_PRESS_MASK)

                grid.attach(btn, c + 1, r + 1, 1, 1)
                self.buttons[(grid_type, r, c)] = btn

    def _make_grid_container(self, grid_type):
        frame = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
        frame.get_style_context().add_class("grid-frame")
        frame.set_border_width(10)
        frame.set_hexpand(True)
        frame.set_vexpand(True)
        frame.set_halign(Gtk.Align.FILL)
        frame.set_valign(Gtk.Align.FILL)
        self._build_grid(frame, grid_type)
        return frame

    def _on_size_allocate(self, widget, allocation):
        """Responsive : empile les grilles / flottes si fenêtre étroite"""
        w = allocation.width
        # éviter les appels trop fréquents au démarrage (allocation 1)
        if w < 50:
            return
        is_narrow = w < self._breakpoint

        # Grilles
        target_orient = Gtk.Orientation.VERTICAL if is_narrow else Gtk.Orientation.HORIZONTAL
        if self.grids_frame.get_orientation() != target_orient:
            self.grids_frame.set_orientation(target_orient)
            # en vertical, chaque grille prend toute la largeur et garde son carré
            for child in self.grids_frame.get_children():
                child.set_hexpand(True)
                child.set_halign(Gtk.Align.FILL)

        # Flottes
        if hasattr(self, "fleet_container"):
            target_fleet = Gtk.Orientation.VERTICAL if w < 700 else Gtk.Orientation.HORIZONTAL
            if self.fleet_container.get_orientation() != target_fleet:
                self.fleet_container.set_orientation(target_fleet)
                self.fleet_container.set_homogeneous(target_fleet == Gtk.Orientation.HORIZONTAL)

        # Optionnel : ajuster la taille de police des cellules si très petit/grand
        # On ne force pas de set_size_request fixe, on laisse l'expand faire le travail

    def _set_cell_style(self, btn, style_name, text):
        ctx = btn.get_style_context()
        for cls in ["cell-water", "cell-ship", "cell-hit", "cell-miss", "cell-sunk"]:
            ctx.remove_class(cls)
        ctx.add_class(style_name)
        btn.set_label(text)

    def _set_player_turn(self, is_player):
        self.player_turn = is_player
        # griser/activer la grille ennemie selon le tour
        for (gt, r, c), btn in self.buttons.items():
            if gt == 1:
                # deja tiré reste insensible
                if self.player_shots[r][c] in ['T', 'R']:
                    btn.set_sensitive(False)
                else:
                    btn.set_sensitive(is_player and not self.game_over and not self.placement_mode)

    # ------------------------------------------------------------------ Logique jeu
    def reset_game(self):
        self.game_over = False
        self.placement_mode = True
        self.player_turn = True
        self.orientation = 'H'
        self.current_ship_index = 0
        self.buttons.clear()
        self.ai_target_stack = []

        self.player_grid = [['~'] * self.GRID_SIZE for _ in range(self.GRID_SIZE)]
        self.computer_grid = [['~'] * self.GRID_SIZE for _ in range(self.GRID_SIZE)]
        self.player_shots = [['~'] * self.GRID_SIZE for _ in range(self.GRID_SIZE)]
        self.computer_shots = [['~'] * self.GRID_SIZE for _ in range(self.GRID_SIZE)]

        self.ships_to_place = [Ship(name, size) for name, size in self.ships_config]
        self.computer_ships = self.place_ships_randomly(self.computer_grid)

        # UI reset
        self.orient_btn.set_sensitive(True)
        self.reset_place_btn.set_sensitive(True)
        self.orient_btn.set_label("HORIZONTAL - (R / Clic droit pour pivoter)")

        for name, _ in self.ships_config:
            lbl = self.player_ship_labels[name]
            lbl.set_label("—  Intact")
            ctx = lbl.get_style_context()
            ctx.remove_class("fleet-status-sunk")
            ctx.remove_class("fleet-status-ok")
            ctx.add_class("fleet-status-intact")
            row = self.player_ship_rows[name]
            row.get_style_context().remove_class("fleet-row-sunk")

            lbl2 = self.computer_ship_labels[name]
            lbl2.set_label("—  Intact")
            ctx2 = lbl2.get_style_context()
            ctx2.remove_class("fleet-status-sunk")
            ctx2.remove_class("fleet-status-ok")
            ctx2.add_class("fleet-status-intact")
            row2 = self.computer_ship_rows[name]
            row2.get_style_context().remove_class("fleet-row-sunk")

        self.update_status()
        self._clear_grids()

        p_container = self._make_grid_container(0)
        self.grids_frame.pack_start(p_container, True, True, 0)

        c_container = self._make_grid_container(1)
        self.grids_frame.pack_start(c_container, True, True, 0)

        self.grids_frame.show_all()
        self._set_player_turn(True)
        # forcer un recalcul responsive immédiat
        if self.get_allocated_width() > 1:
            self._on_size_allocate(self, self.get_allocation())

    def reset_placement(self):
        if not self.placement_mode:
            return
        self.current_ship_index = 0
        self.player_grid = [['~'] * self.GRID_SIZE for _ in range(self.GRID_SIZE)]
        self.ships_to_place = [Ship(name, size) for name, size in self.ships_config]
        for r in range(self.GRID_SIZE):
            for c in range(self.GRID_SIZE):
                btn = self.buttons.get((0, r, c))
                if btn:
                    self._set_cell_style(btn, "cell-water", "~")
        self.update_status()

    def toggle_orientation(self):
        if not self.placement_mode:
            return
        self.orientation = 'V' if self.orientation == 'H' else 'H'
        if self.orientation == 'V':
            self.orient_btn.set_label("VERTICAL - (R / Clic droit pour pivoter)")
        else:
            self.orient_btn.set_label("HORIZONTAL - (R / Clic droit pour pivoter)")
        self.update_status()

    def on_key_press(self, widget, event):
        if event.keyval in (Gdk.KEY_r, Gdk.KEY_R):
            self.toggle_orientation()
            return True
        return False

    def update_status(self):
        if self.placement_mode:
            ship = self.ships_to_place[self.current_ship_index]
            orient_txt = "VERTICALEMENT" if self.orientation == 'V' else "HORIZONTALEMENT"
            self.status_label.set_label(f"Placez le {ship.name}  ({ship.size} cases)  {orient_txt}  -  cliquez sur la case de depart")
        else:
            if self.player_turn:
                self.status_label.set_label("Flotte prete !  A vous de tirer sur la grille de droite !")
            else:
                self.status_label.set_label("A l'ordinateur de jouer...")

    # ---------------------- Events grilles
    def on_cell_button_press(self, btn, event):
        # Clic droit -> pivoter si en placement et grille joueur
        if event.type == Gdk.EventType.BUTTON_PRESS and event.button == 3:
            if self.placement_mode and btn._grid_type == 0:
                self.toggle_orientation()
                return True
        return False

    def on_cell_clicked(self, btn):
        # Ignorer si c'était un clic droit déjà géré (GTK émet clicked aussi)
        # On filtre via l'état : si clic droit, ne pas traiter comme pose/tir
        # Mais Gtk.Button clicked est toujours bouton 1, donc ok
        r, c, gt = btn._r, btn._c, btn._grid_type
        if self.placement_mode and gt == 0:
            self.attempt_place_ship(r, c)
        elif not self.placement_mode and gt == 1:
            self.player_shoot(r, c)

    def attempt_place_ship(self, row, col):
        ship = self.ships_to_place[self.current_ship_index]
        size = ship.size

        if self.orientation == 'H':
            if col + size > self.GRID_SIZE:
                self.status_label.set_label("Depassement de grille !  Placez-le plus a gauche.")
                return
            for i in range(size):
                if self.player_grid[row][col + i] != '~':
                    self.status_label.set_label("Chevauchement !  Choisissez un emplacement libre.")
                    return
        else:
            if row + size > self.GRID_SIZE:
                self.status_label.set_label("Depassement de grille !  Placez-le plus haut.")
                return
            for i in range(size):
                if self.player_grid[row + i][col] != '~':
                    self.status_label.set_label("Chevauchement !  Choisissez un emplacement libre.")
                    return

        coords = []
        for i in range(size):
            pr = row + (i if self.orientation == 'V' else 0)
            pc = col + (i if self.orientation == 'H' else 0)
            self.player_grid[pr][pc] = ship
            coords.append((pr, pc))
            btn = self.buttons[(0, pr, pc)]
            self._set_cell_style(btn, "cell-ship", self.ship_codes[ship.name])

        ship.coords = coords
        self.current_ship_index += 1

        if self.current_ship_index < len(self.ships_to_place):
            self.update_status()
        else:
            self.placement_mode = False
            self.orient_btn.set_sensitive(False)
            self.reset_place_btn.set_sensitive(False)
            self.status_label.set_label("Flotte deployee !  Cliquez sur la grille de droite pour tirer.")
            self._set_player_turn(True)

    def place_ships_randomly(self, grid):
        ships = []
        for name, size in self.ships_config:
            ship = Ship(name, size)
            placed = False
            while not placed:
                horz = random.choice([True, False])
                if horz:
                    r = random.randint(0, self.GRID_SIZE - 1)
                    c = random.randint(0, self.GRID_SIZE - size)
                else:
                    r = random.randint(0, self.GRID_SIZE - size)
                    c = random.randint(0, self.GRID_SIZE - 1)

                can_place = True
                for i in range(size):
                    cr = r + (i if not horz else 0)
                    cc = c + (i if horz else 0)
                    if grid[cr][cc] != '~':
                        can_place = False
                        break

                if can_place:
                    for i in range(size):
                        pr = r + (i if not horz else 0)
                        pc = c + (i if horz else 0)
                        grid[pr][pc] = ship
                        ship.coords.append((pr, pc))
                    ships.append(ship)
                    placed = True
        return ships

    # ---------------------- Tir joueur - tour par tour strict
    def player_shoot(self, row, col):
        if self.game_over or self.placement_mode or not self.player_turn:
            return
        if self.player_shots[row][col] in ['T', 'R']:
            return

        cell = self.computer_grid[row][col]
        btn = self.buttons[(1, row, col)]

        if isinstance(cell, Ship):
            self.player_shots[row][col] = 'T'
            self._set_cell_style(btn, "cell-hit", "✕")

            cell.hits += 1

            if cell.is_sunk():
                self.status_label.set_label(f"COULE !  Vous avez detruit le {cell.name} ennemi !")
                lbl = self.computer_ship_labels[cell.name]
                lbl.set_label("COULE")
                ctx = lbl.get_style_context()
                ctx.remove_class("fleet-status-intact")
                ctx.add_class("fleet-status-sunk")
                self.computer_ship_rows[cell.name].get_style_context().add_class("fleet-row-sunk")
                for r, c in cell.coords:
                    b = self.buttons[(1, r, c)]
                    self._set_cell_style(b, "cell-sunk", "✕")
            else:
                self.status_label.set_label("TOUCHE !  A l'ordinateur de jouer...")

            if all(s.is_sunk() for s in self.computer_ships):
                self.game_over = True
                self.status_label.set_label("VICTOIRE !")
                self._set_player_turn(False)
                self.show_end_dialog(True)
                return
            # passe la main a l'ordinateur (meme en cas de touche)
            self._set_player_turn(False)
            GLib.timeout_add(900, self.computer_turn)
        else:
            self.player_shots[row][col] = 'R'
            self._set_cell_style(btn, "cell-miss", "•")
            self.status_label.set_label("A l'eau !  L'ordinateur reflechit...")
            self._set_player_turn(False)
            GLib.timeout_add(800, self.computer_turn)

    # ---------------------- IA
    def get_smart_ai_shot(self):
        available = [(r, c) for r in range(self.GRID_SIZE) for c in range(self.GRID_SIZE) if self.computer_shots[r][c] == '~']
        if not available:
            return None, None
        while self.ai_target_stack:
            r, c = self.ai_target_stack.pop()
            if self.computer_shots[r][c] == '~':
                return r, c
        return random.choice(available)

    def add_adjacent_targets(self, r, c):
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < self.GRID_SIZE and 0 <= nc < self.GRID_SIZE:
                if self.computer_shots[nr][nc] == '~':
                    self.ai_target_stack.append((nr, nc))

    def computer_turn(self):
        if self.game_over:
            return False

        r, c = self.get_smart_ai_shot()
        if r is None:
            self._set_player_turn(True)
            return False

        cell = self.player_grid[r][c]
        btn = self.buttons[(0, r, c)]

        if isinstance(cell, Ship):
            self.computer_shots[r][c] = 'T'
            self._set_cell_style(btn, "cell-hit", "✕")
            cell.hits += 1
            self.add_adjacent_targets(r, c)

            if cell.is_sunk():
                self.status_label.set_label(f"L'ordinateur a COULE votre {cell.name} !  A vous !")
                lbl = self.player_ship_labels[cell.name]
                lbl.set_label("COULE")
                ctx = lbl.get_style_context()
                ctx.remove_class("fleet-status-intact")
                ctx.add_class("fleet-status-sunk")
                self.player_ship_rows[cell.name].get_style_context().add_class("fleet-row-sunk")
                for cr, cc in cell.coords:
                    b = self.buttons[(0, cr, cc)]
                    self._set_cell_style(b, "cell-sunk", "✕")
                self.ai_target_stack.clear()
            else:
                self.status_label.set_label(f"Touche en {chr(65+c)}{r+1} !  A vous !")

            if all(s.is_sunk() for s in self.ships_to_place):
                self.game_over = True
                self.status_label.set_label("DEFAITE !")
                self._set_player_turn(False)
                self.show_end_dialog(False)
                return False
            # rend la main au joueur (pas de second tir consecutif)
            self._set_player_turn(True)
        else:
            self.computer_shots[r][c] = 'R'
            self._set_cell_style(btn, "cell-miss", "•")
            self.status_label.set_label(f"L'ordinateur a rate en {chr(65+c)}{r+1}.  A vous !")
            self._set_player_turn(True)
        return False

    def show_end_dialog(self, victory):
        if victory:
            title = "Victoire !"
            msg = "Felicitations !\nVous avez coule toute la flotte ennemie !"
            mtype = Gtk.MessageType.INFO
        else:
            title = "Defaite..."
            msg = "L'ordinateur a coule tous vos navires.\nRetentez votre chance !"
            mtype = Gtk.MessageType.WARNING

        dlg = Gtk.MessageDialog(
            transient_for=self,
            flags=0,
            message_type=mtype,
            buttons=Gtk.ButtonsType.NONE,
            text=title,
        )
        dlg.format_secondary_text(msg)
        dlg.add_button("Rejouer", Gtk.ResponseType.YES)
        dlg.add_button("Quitter", Gtk.ResponseType.CLOSE)
        dlg.set_default_response(Gtk.ResponseType.YES)
        resp = dlg.run()
        dlg.destroy()
        if resp == Gtk.ResponseType.YES:
            self.reset_game()
        elif resp == Gtk.ResponseType.CLOSE:
            Gtk.main_quit()


def main():
    win = BattleshipWindow()
    Gtk.main()


if __name__ == "__main__":
    main()
