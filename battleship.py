import tkinter as tk
from tkinter import ttk, messagebox
import random

class Ship:
    """Classe représentant un navire"""
    def __init__(self, name, size):
        self.name = name
        self.size = size
        self.coords = []
        self.hits = 0

    def is_sunk(self):
        return self.hits >= self.size

class BattleshipGame:
    def __init__(self, root):
        self.root = root
        self.root.title("🚢 Bataille Navale - IA Avancée")
        self.root.geometry("1000x850") # Un peu plus de hauteur pour les listes
        self.root.resizable(False, False)

        # Configuration des styles
        self.style = ttk.Style()
        self.style.theme_use('clam')
        self.style.configure("Hit.TButton", foreground="red", font=("Helvetica", 10, "bold"))
        self.style.configure("Miss.TButton", foreground="blue", font=("Helvetica", 10, "bold"))
        self.style.configure("Sunk.TButton", foreground="white", background="#800000", font=("Helvetica", 10, "bold"))
        self.style.configure("Ship.TButton", foreground="#2c3e50", background="#d5dbdb", font=("Helvetica", 10, "bold"))
        self.style.configure("Action.TButton", font=("Helvetica", 12, "bold"))
        self.style.configure("Orient.TButton", font=("Helvetica", 12, "bold"), background="#f39c12", foreground="white")

        self.GRID_SIZE = 10
        self.buttons = {}
        self.ships_config = [("Porte-avions", 5), ("Croiseur", 4), ("Sous-marin", 3), ("Destroyer", 3), ("Patrouilleur", 2)]
        
        self.ship_codes = {
            "Porte-avions": "PA", "Croiseur": "CR", "Sous-marin": "SM",
            "Destroyer": "DE", "Patrouilleur": "PT"
        }

        # Dictionnaires séparés pour les labels de statut
        self.player_ship_labels = {}
        self.computer_ship_labels = {}
        self.ai_target_stack = []  # Mémoire de l'IA

        self.create_widgets()
        self.reset_game()

    def create_widgets(self):
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)

        ttk.Label(main_frame, text="🚢 BATAILLE NAVALE 🚢", font=("Helvetica", 22, "bold")).pack(pady=5)

        control_frame = ttk.Frame(main_frame)
        control_frame.pack(pady=5)

        self.status_var = tk.StringVar(value="Préparez-vous à placer votre flotte !")
        ttk.Label(control_frame, textvariable=self.status_var, font=("Helvetica", 14, "bold"), foreground="#e74c3c").pack(pady=5)

        self.placement_controls = ttk.Frame(control_frame)
        self.placement_controls.pack(pady=5)

        self.orient_btn = ttk.Button(self.placement_controls, text="↔️ HORIZONTAL (Touche 'R' ou Clic Droit pour pivoter)", style="Orient.TButton", command=self.toggle_orientation)
        self.orient_btn.pack(side=tk.LEFT, padx=10)

        self.reset_place_btn = ttk.Button(self.placement_controls, text="🗑️ Réinitialiser", style="Action.TButton", command=self.reset_placement)
        self.reset_place_btn.pack(side=tk.LEFT, padx=10)

        # --- Cadre contenant les deux grilles ---
        self.grids_frame = ttk.Frame(main_frame)
        self.grids_frame.pack(pady=10)

        # --- NOUVEAU : Deux panneaux de statut distincts et alignés sous les grilles ---
        self.fleet_status_container = ttk.Frame(main_frame)
        self.fleet_status_container.pack(pady=10, fill=tk.X)

        # 1. Statut de la flotte du JOUEUR (Gauche)
        self.player_fleet_frame = ttk.LabelFrame(self.fleet_status_container, text="📋 Votre Flotte", padding="10")
        self.player_fleet_frame.pack(side=tk.LEFT, padx=10, fill=tk.X, expand=True)
        
        for name, size in self.ships_config:
            lbl = ttk.Label(self.player_fleet_frame, text=f"{name} ({size}) : ", font=("Helvetica", 10, "bold"))
            lbl.pack(side=tk.TOP, anchor="w", pady=2) # Affichage vertical pour la lisibilité
            self.player_ship_labels[name] = lbl

        # 2. Statut de la flotte de l'ORDINATEUR (Droite)
        self.computer_fleet_frame = ttk.LabelFrame(self.fleet_status_container, text="📋 Flotte Ennemie", padding="10")
        self.computer_fleet_frame.pack(side=tk.RIGHT, padx=10, fill=tk.X, expand=True)
        
        for name, size in self.ships_config:
            lbl = ttk.Label(self.computer_fleet_frame, text=f"{name} ({size}) : ", font=("Helvetica", 10, "bold"))
            lbl.pack(side=tk.TOP, anchor="w", pady=2) # Affichage vertical pour la lisibilité
            self.computer_ship_labels[name] = lbl
        # --------------------------------------------------------------------------------

        btn_frame = ttk.Frame(main_frame)
        btn_frame.pack(pady=10)
        ttk.Button(btn_frame, text="🔄 Nouvelle Partie", command=self.reset_game, style="Action.TButton").pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="❌ Quitter", command=self.root.quit, style="Action.TButton").pack(side=tk.LEFT, padx=5)

        ttk.Label(main_frame, text="💡 Astuce : L'ordinateur est maintenant plus malin ! Il traque vos navires après un premier touché.", foreground="#7f8c8d", font=("Helvetica", 10, "italic")).pack(pady=5)

        self.root.bind('r', lambda e: self.toggle_orientation())
        self.root.bind('R', lambda e: self.toggle_orientation())

    def reset_game(self):
        self.game_over = False
        self.placement_mode = True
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
        
        self.orient_btn.config(text="↔️ HORIZONTAL (Touche 'R' ou Clic Droit pour pivoter)", state=tk.NORMAL)
        self.reset_place_btn.config(state=tk.NORMAL)
        
        # Réinitialiser les deux listes de statut
        for name, size in self.ships_config:
            self.player_ship_labels[name].config(text=f"{name} ({size}) : ", foreground="black")
            self.computer_ship_labels[name].config(text=f"{name} ({size}) : ", foreground="black")
            
        self.update_status()

        for widget in self.grids_frame.winfo_children():
            widget.destroy()
            
        p_frame = ttk.LabelFrame(self.grids_frame, text="Vos Navires (Clic Gauche: Poser | Clic Droit: Pivoter)", padding="10")
        p_frame.pack(side=tk.LEFT, padx=10)
        self._build_grid(p_frame, self.player_grid, 0)

        c_frame = ttk.LabelFrame(self.grids_frame, text="Zone de Tir (Ordinateur)", padding="10")
        c_frame.pack(side=tk.LEFT, padx=10)
        self._build_grid(c_frame, self.computer_grid, 1)

    def reset_placement(self):
        if not self.placement_mode:
            return
        self.current_ship_index = 0
        self.player_grid = [['~'] * self.GRID_SIZE for _ in range(self.GRID_SIZE)]
        self.ships_to_place = [Ship(name, size) for name, size in self.ships_config]
        
        for r in range(self.GRID_SIZE):
            for c in range(self.GRID_SIZE):
                self.buttons[(0, r, c)].config(text="~", style="Water.TButton")
        self.update_status()

    def toggle_orientation(self):
        if not self.placement_mode:
            return
        self.orientation = 'V' if self.orientation == 'H' else 'H'
        if self.orientation == 'V':
            self.orient_btn.config(text="↕️ VERTICAL (Touche 'R' ou Clic Droit pour pivoter)")
        else:
            self.orient_btn.config(text="↔️ HORIZONTAL (Touche 'R' ou Clic Droit pour pivoter)")
        self.update_status()

    def update_status(self):
        if self.placement_mode:
            ship = self.ships_to_place[self.current_ship_index]
            orient_txt = "VERTICALEMENT ↕️" if self.orientation == 'V' else "HORIZONTALEMENT ↔️"
            self.status_var.set(f"📍 Placez le {ship.name} ({ship.size} cases) {orient_txt}. Cliquez sur la case de départ.")
        else:
            self.status_var.set("🎯 Flotte prête ! C'est à votre tour de tirer sur la grille de droite !")

    def _build_grid(self, parent, grid_data, grid_type):
        ttk.Label(parent, text="", width=3).grid(row=0, column=0)
        for c in range(self.GRID_SIZE):
            ttk.Label(parent, text=chr(65 + c), width=3).grid(row=0, column=c + 1)
        for r in range(self.GRID_SIZE):
            ttk.Label(parent, text=str(r + 1), width=3).grid(row=r + 1, column=0)

        for r in range(self.GRID_SIZE):
            for c in range(self.GRID_SIZE):
                cell = grid_data[r][c]
                initial_text = self.ship_codes.get(cell.name, "~") if (grid_type == 0 and isinstance(cell, Ship)) else "~"
                style = "Ship.TButton" if (grid_type == 0 and isinstance(cell, Ship)) else "Water.TButton"

                btn = ttk.Button(parent, text=initial_text, width=3, style=style,
                                 command=lambda r=r, c=c, gt=grid_type: self.on_grid_click(r, c, gt))
                btn.bind('<Button-3>', lambda e, r=r, c=c, gt=grid_type: self.on_right_click(r, c, gt))
                btn.grid(row=r + 1, column=c + 1, padx=1, pady=1)
                self.buttons[(grid_type, r, c)] = btn

    def on_right_click(self, row, col, grid_type):
        if self.placement_mode and grid_type == 0:
            self.toggle_orientation()

    def on_grid_click(self, row, col, grid_type):
        if self.placement_mode and grid_type == 0:
            self.attempt_place_ship(row, col)
        elif not self.placement_mode and grid_type == 1:
            self.player_shoot(row, col)

    def attempt_place_ship(self, row, col):
        ship = self.ships_to_place[self.current_ship_index]
        size = ship.size

        if self.orientation == 'H':
            if col + size > self.GRID_SIZE:
                self.status_var.set("⚠️ Dépassement de la grille ! Placez-le plus à gauche.")
                return
            for i in range(size):
                if self.player_grid[row][col + i] != '~':
                    self.status_var.set("⚠️ Chevauchement ! Choisissez un emplacement libre.")
                    return
        else:
            if row + size > self.GRID_SIZE:
                self.status_var.set("⚠️ Dépassement de la grille ! Placez-le plus haut.")
                return
            for i in range(size):
                if self.player_grid[row + i][col] != '~':
                    self.status_var.set("⚠️ Chevauchement ! Choisissez un emplacement libre.")
                    return

        coords = []
        for i in range(size):
            place_r = row + (i if self.orientation == 'V' else 0)
            place_c = col + (i if self.orientation == 'H' else 0)
            self.player_grid[place_r][place_c] = ship
            coords.append((place_r, place_c))
            self.buttons[(0, place_r, place_c)].config(text=self.ship_codes[ship.name], style="Ship.TButton")
        
        ship.coords = coords
        self.current_ship_index += 1

        if self.current_ship_index < len(self.ships_to_place):
            self.update_status()
        else:
            self.placement_mode = False
            self.orient_btn.config(state=tk.DISABLED)
            self.reset_place_btn.config(state=tk.DISABLED)
            self.status_var.set("✅ Flotte déployée avec succès ! Cliquez sur la grille de droite pour tirer.")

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
                    check_r = r + (i if not horz else 0)
                    check_c = c + (i if horz else 0)
                    if grid[check_r][check_c] != '~':
                        can_place = False
                        break
                
                if can_place:
                    for i in range(size):
                        place_r = r + (i if not horz else 0)
                        place_c = c + (i if horz else 0)
                        grid[place_r][place_c] = ship
                        ship.coords.append((place_r, place_c))
                    ships.append(ship)
                    placed = True
        return ships

    def player_shoot(self, row, col):
        if self.game_over or self.player_shots[row][col] in ['T', 'R']:
            return

        cell = self.computer_grid[row][col]

        if isinstance(cell, Ship):
            self.player_shots[row][col] = 'T'
            self.buttons[(1, row, col)].config(text="T", style="Hit.TButton")
            cell.hits += 1
            
            if cell.is_sunk():
                self.status_var.set(f"🔥 COULÉ ! Vous avez détruit le {cell.name} ennemi !")
                # Mise à jour de la liste de l'ORDINATEUR
                self.computer_ship_labels[cell.name].config(text=f"{cell.name} ({cell.size}) : ❌ COULÉ", foreground="red")
                for r, c in cell.coords:
                    self.buttons[(1, r, c)].config(text="T", style="Sunk.TButton")
            else:
                self.status_var.set("🎯 TOUCHÉ ! Vous pouvez rejouer.")
                
            if all(s.is_sunk() for s in self.computer_ships):
                self.game_over = True
                self.status_var.set("🎉 VICTOIRE !")
                messagebox.showinfo("Fin de partie", "Vous avez coulé toute la flotte ennemie ! 🎉")
        else:
            self.player_shots[row][col] = 'R'
            self.buttons[(1, row, col)].config(text="R", style="Miss.TButton")
            self.status_var.set("💦 À l'eau ! L'ordinateur réfléchit...")
            self.root.after(800, self.computer_turn)

    def get_smart_ai_shot(self):
        """Détermine la prochaine case à tirer pour l'ordinateur"""
        available = [(r, c) for r in range(self.GRID_SIZE) for c in range(self.GRID_SIZE) if self.computer_shots[r][c] == '~']
        if not available:
            return None, None

        while self.ai_target_stack:
            r, c = self.ai_target_stack.pop()
            if self.computer_shots[r][c] == '~':
                return r, c
        
        return random.choice(available)

    def add_adjacent_targets(self, r, c):
        """Ajoute les cases adjacentes valides à la pile de cibles de l'IA"""
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < self.GRID_SIZE and 0 <= nc < self.GRID_SIZE:
                if self.computer_shots[nr][nc] == '~':
                    self.ai_target_stack.append((nr, nc))

    def computer_turn(self):
        if self.game_over:
            return
            
        r, c = self.get_smart_ai_shot()
        if r is None or c is None:
            return
            
        cell = self.player_grid[r][c]
        
        if isinstance(cell, Ship):
            self.computer_shots[r][c] = 'T'
            self.buttons[(0, r, c)].config(text="T", style="Hit.TButton")
            cell.hits += 1
            
            self.add_adjacent_targets(r, c)
            
            if cell.is_sunk():
                self.status_var.set(f"💀 L'ordinateur a COULÉ votre {cell.name} ! Il rejoue...")
                # Mise à jour de la liste du JOUEUR
                self.player_ship_labels[cell.name].config(text=f"{cell.name} ({cell.size}) : ❌ COULÉ", foreground="red")
                
                for cr, cc in cell.coords:
                    self.buttons[(0, cr, cc)].config(text="T", style="Sunk.TButton")
                
                self.ai_target_stack.clear()
            else:
                self.status_var.set(f"💥 L'ordinateur a TOUCHÉ en {chr(65+c)}{r+1} ! Il rejoue...")
                
            if all(s.is_sunk() for s in self.ships_to_place):
                self.game_over = True
                self.status_var.set("💀 DÉFAITE !")
                messagebox.showinfo("Fin de partie", "L'ordinateur a coulé tous vos navires ! 💀")
            else:
                self.root.after(800, self.computer_turn)
        else:
            self.computer_shots[r][c] = 'R'
            self.buttons[(0, r, c)].config(text="R", style="Miss.TButton")
            self.status_var.set(f"💨 L'ordinateur a raté en {chr(65+c)}{r+1}. C'est à vous !")

if __name__ == "__main__":
    root = tk.Tk()
    BattleshipGame(root)
    root.mainloop()