from random import choice, random

from amak import RenderableAgent, RenderableEntity, Agent

def grid_to_display_position(on_grid_position):
    return 5 + on_grid_position[0] * 10, 5 + on_grid_position[1] * 10

class Cube:
    def __init__(self, color):
        self.color = color

class RobotAgent(Agent):
    def __init__(self, mas, current_room):
        super().__init__(mas)
        self.current_room = current_room
        self.held_cube : Cube= None
        self.action = "move"
        
        # Variables de perception
        self.room_colors = set()
        self.room_number_of_colors = 0
        self.minority_color = None
        self.minority_color_count = 0

        # Variable de mémoire
        self.info_rooms = {}
        self.time_with_cube = 0

        # Paramètres
        self.stable_cluster_size = 2
        self.singleton_pick_probability = 0.15   # probabilité de prendre un singleton sans leader stable
        self.max_time_with_cube = 10

    def can_hold_cube(self):
        return (self.held_cube is None)

    def has_stable_leader_for(self, color):
        info = self.best_rooms.get(color)
        return (
            info is not None
            and info["room"] is not None
            and info["color_count"] >= self.stable_cluster_size
        )
    
    def should_pick_singleton(self, color):
        """
        Autorise parfois la prise d'un singleton s'il n'existe pas encore
        de leader stable pour cette couleur.
        """
        if self.has_stable_leader_for(color):
            return True

        return random() < self.singleton_pick_probability
        
    def update_info_rooms(self):
        """
        Met à jour la mémoire des meilleures pièces pour chaque couleur.
        best_rooms enregiste pour chaque couleur la pièce où il y a le plus de cubes de cette couleur, ainsi que le nombre de cubes de cette couleur dans cette pièce.
        """
        for color in self.amas.environment.get_colors_in_room(self.current_room):
            count = self.amas.environment.number_of_cubes_of_color_in_room(
                self.current_room, color
            )
            if color not in self.info_rooms:
                self.info_rooms[color] = {}
            self.info_rooms[color][self.current_room['id']] = count

    def on_perceive(self):
        self.room_colors = self.amas.environment.get_colors_in_room(self.current_room)
        self.room_number_of_colors = len(self.room_colors)
        self.majority_color, self.majority_color_count = self.amas.environment.majority_color_in_room(self.current_room)
        self.update_info_rooms()

    def pickup_cube(self):
        """
        1) Si une autre zone connue est meilleure pour une couleur, on la prend.
        2) Sinon, si la zone est mélangée, on prend une couleur non majoritaire
        pour casser le mélange.
        """
        env = self.amas.environment
        drain_candidates = []
        current_room_id = self.current_room['id']

        # 1) Chercher une meilleure zone connue

        # Pour chaque couleur présente dans la zone, chercher dans la mémoire 
        # s'il existe une autre zone connue qui a plus de cubes de cette couleur. 
        # Si oui, on considère que cette couleur est une candidate pour être déplacée 
        for c in self.room_colors:
            # Compter les cubes de cette couleur dans la zone actuelle
            current_count = env.number_of_cubes_of_color_in_room(self.current_room, c)
            rooms = self.info_rooms.get(c, {})

            better_exists = False
            # Parcourir les zones connues
            for room_id, count in rooms.items():
                # Passer si on tombe sur la zone où l'agent est déjà
                if room_id == current_room_id:
                    continue

                # Si le nombre de cubes pour la couleur est plus grand que dans la zone courante
                if count > current_count:
                    better_exists = True
                    break

                if count == current_count and room_id > current_room_id:
                    better_exists = True
                    break
            
            # Si une meilleure zone existe, on enregistre la couleur dans les candidates à sortir
            if better_exists:
                print(f"Robot considers color {c} as drain candidate (current: {current_count}, best known: {rooms.get(current_room_id, 0)})")
                drain_candidates.append(c)

        # Si des candidates ont été identifiées, on en choisit une au hasard
        if drain_candidates:
            c = choice(drain_candidates)
            return env.pickup_cube_of_color(self.current_room, c)

        # 2) Sinon, casser le mélange local
        if self.room_number_of_colors >= 2:
            color_candidates = set(self.room_colors)

            # on évite de prendre la majorité
            if self.majority_color is not None:
                color_candidates.discard(self.majority_color)

            if color_candidates:
                c = choice(list(color_candidates))
                return env.pickup_cube_of_color(self.current_room, c)

        return None
    
    def on_decide(self):
        env = self.amas.environment
        # Calcul du nombre de cubes de la même couleur dans la zone
        same = 0
        if self.held_cube is not None:
            same = env.number_of_cubes_of_color_in_room(self.current_room, self.held_cube.color)
        
        # Règles de décision :
        if self.can_hold_cube() and self.room_number_of_colors > 0:
            # Si on peut prendre un cube et qu'il y a des cubes dans la zone, on essaie de prendre un cube (en suivant les règles de pickup_cube)
            self.action = "pickup-else-move"
        elif same >= 1 or self.time_with_cube > 10:
            # Si on a un cube et qu'il y a au moins un cube de la même couleur dans la zone, ou si on a un cube depuis trop longtemps, on le lâche
            self.action = "leave-cube-and-move"
        else:
            # sinon on se déplace
            self.action = "move"


    def on_act(self):
        env = self.amas.environment

        if self.action == "pickup-else-move":
            cube = self.pickup_cube()
            if cube is not None:
                self.held_cube = cube
                self.time_with_cube = 0
            else:
                self.move_randomly()

        elif self.action == "leave-cube-and-move":
            env.drop_cube(self.current_room, self.held_cube)
            self.held_cube = None
            self.time_with_cube = 0
            self.move_randomly()

        elif self.action == "move":
            if self.held_cube is not None:
                self.time_with_cube += 1
            self.move_randomly()

        self.update_info_rooms()
        return super().on_act()

    def move_randomly(self):
        self.current_room = choice(self.amas.environment.rooms)
        return False

 