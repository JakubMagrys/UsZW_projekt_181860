import numpy as np


#mapa 26x11
MAP = [
    ["S", "S", "S", "S", "S", "S", "S", "0", "0", "0", "BTNT"],
    ["S", "0", "0", "0", "0", "0", "S", "0", "0", "0", "0"],
    ["S", "0", "0", "0", "ENE", "0", "S", "0", "0", "S", "S"],
    ["S", "S", "S", "0", "0", "0", "S", "0", "0", "0", "S"],
    ["S", "S", "S", "S", "S", "DE", "S", "S", "0", "0", "EXT"],
    ["S", "0", "0", "0", "S", "0", "0", "S", "0", "0", "S"],
    ["S", "0", "S", "0", "S", "0", "0", "S", "0", "0", "0"],
    ["0", "0", "S", "0", "0", "0", "0", "S", "0", "0", "0"],
    ["0", "0", "S", "S", "S", "S", "S", "S", "0", "0", "0"],
    ["0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0"],
    ["0", "0", "0", "0", "0", "S", "0", "0", "0", "0", "0"],
    ["S", "0", "S", "0", "0", "0", "0", "0", "S", "S", "S"],
    ["S", "DT", "S", "S", "0", "0", "0", "0", "0", "0", "S"],
    ["S", "0", "0", "S", "S", "0", "0", "0", "S", "S", "S"],
    ["S", "0", "0", "0", "S", "0", "0", "0", "0", "0", "0"],
    ["S", "0", "0", "0", "S", "0", "0", "0", "S", "0", "0"],
    ["S", "0", "TRE", "0", "S", "0", "0", "0", "0", "0", "0"],
    ["S", "0", "0", "0", "S", "0", "0", "0", "S", "0", "0"],
    ["S", "S", "S", "S", "S", "0", "0", "0", "0", "0", "0"],
    ["0", "0", "0", "0", "0", "0", "0", "S", "S", "S", "0"],
    ["0", "0", "0", "0", "0", "0", "0", "S", "TRP", "S", "0"],
    ["0", "0", "BTNE", "0", "0", "0", "0", "DB", "0", "S", "0"],
    ["0", "0", "S", "S", "S", "0", "0", "S", "ONOF", "S", "0"],
    ["0", "0", "0", "0", "0", "0", "0", "S", "S", "S", "0"],
    ["0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0"],
    ["S", "S", "S", "STRT", "S", "0", "0", "0", "0", "0", "0"],
]

class MazeEnv:

                                                    # 0: Góra 
                                #2: Lewo                                   3: Prawo    
                                                    # 1: Dół 
    
    
    ACTIONS = [0, 1, 2, 3]
    MOVES = {
        0: (-1, 0),
        1: (1, 0),
        2: (0, -1),
        3: (0, 1),
    }

    def __init__(self, initial_energy= 90, energy_gain= 90, max_energy= 150, max_steps= 400, require_treasure = True): #wartosci do przetestowania
            
            self.grid = np.array(MAP)
            self.rows, self.cols = self.grid.shape
            self.initial_energy = initial_energy
            self.energy_gain = energy_gain
            self.max_energy = max_energy
            self.max_steps = max_steps
            self.require_treasure = require_treasure

            start_coords = np.argwhere(self.grid == "STRT")[0]
            self.start_pos = (int(start_coords[0]), int(start_coords[1]))
            self.reset()

    def reset(self):

        #reset do nowego epizodu i pozycji startowej

        self.agent_pos = self.start_pos
        self.energy = self.initial_energy
        self.steps = 0
        self.wall_hits = 0

        #na poczatku wszystkie drzwi zamkniete
        self.de_open = False
        self.dt_open = False
        self.db_open = False
        self.exit_active = False

        #flagi dla nagrod czastkowych
        self.treasure_collected = False
        self.energy_collected = False
        self.onof_rewarded = False

        return self._get_state()

    def _get_state(self):

        energy_meter = max(0, (self.energy + 4) // 5)

        return (self.agent_pos[0], self.agent_pos[1], energy_meter,
                                                                    int(self.de_open),
                                                                    int(self.dt_open),
                                                                    int(self.db_open),
                                                                    int(self.exit_active),
                                                                    int(self.treasure_collected),
                                                                    int(self.energy_collected),
        )

    def _is_blocked(self, r: int, c: int) -> bool:

        #sprawdzenie czy docelowe pole jest poza mapa sciana lub zamknietymi drzwiami

        if not (0 <= r < self.rows and 0 <= c < self.cols):
            return True
        cell = self.grid[r, c]
        if cell == "S":
            return True
        if cell == "DE" and not self.de_open:
            return True
        if cell == "DT" and not self.dt_open:
            return True
        if cell == "DB" and not self.db_open:
            return True
        return False

    def step(self, action: int):

        #pojedynczy krok zgodnie z rownaniem funkcji nagrody

        self.steps += 1

        dr, dc = self.MOVES[action]
        nr, nc = self.agent_pos[0] + dr, self.agent_pos[1] + dc

        r_ext = 0.0
        r_tre = 0.0
        r_ene = 0.0
        r_btn = 0.0
        p_s = 0.0
        p_trp = 0.0
        p_eng = 0.0
        done = False
        info = {"outcome": "in_progress", "energy_collected": False, "treasure_collected": False}


        if self._is_blocked(nr, nc):
            p_s = 1.0
            self.wall_hits += 1
        else:
            self.agent_pos = (nr, nc)


        cell = self.grid[self.agent_pos[0], self.agent_pos[1]]

        if cell == "BTNE":
            #otwiera DE i DB, zamyka DT
            if not (self.de_open and self.db_open and not self.dt_open):
                r_btn = 1.0
            self.de_open = True
            self.db_open = True
            self.dt_open = False

        elif cell == "BTNT":
            #otwiera DT, zamyka DE i DB
            if not (self.dt_open and not self.de_open and not self.db_open):
                r_btn = 1.0
            self.dt_open = True
            self.de_open = False
            self.db_open = False

        elif cell == "ONOF":
            self.exit_active = not self.exit_active
            if self.exit_active and not self.onof_rewarded:
                r_btn = 1.0
                self.onof_rewarded = True

        elif cell == "ENE" and not self.energy_collected:
            self.energy_collected = True
            self.energy = min(self.max_energy, self.energy + self.energy_gain)
            r_ene = 1.0

        elif cell == "TRE" and not self.treasure_collected:
            self.treasure_collected = True
            r_tre = 1.0

        elif cell == "TRP":
            p_trp = 1.0
            done = True
            info["outcome"] = "trap"

        elif cell == "EXT":
            can_exit = self.exit_active and (
                self.treasure_collected or not self.require_treasure
            )
            if can_exit:
                r_ext = 1.0
                done = True
                info["outcome"] = "success"

        #zuzycie energii za krok
        self.energy -= 1
        if not done and self.energy <= 0:
            p_eng = 1.0
            done = True
            info["outcome"] = "out_of_energy"

        #timeout przy osiagnieciu maxymalnej liczby krokow
        if not done and self.steps >= self.max_steps:
            done = True
            info["outcome"] = "timeout"

        #obliczenie nagrody zgodnie z funkcja
        reward = (
            100.0 * r_ext
            + 50.0 * r_tre
            + 10.0 * r_ene
            + 2.0 * r_btn
            - 0.1
            - 0.5 * p_s
            - 50.0 * (p_trp + p_eng)
        )

        info["energy_collected"] = self.energy_collected
        info["treasure_collected"] = self.treasure_collected
        info["wall_hits"] = self.wall_hits

        return self._get_state(), reward, done, info