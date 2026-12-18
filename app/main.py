class Deck:

    def __init__(self, row: int, column: int, is_alive: bool = True) -> None:
        self.row = row
        self.column = column
        self.is_alive = is_alive


class Ship:

    def __init__(self, start: tuple, end: tuple,
                 is_drowned: bool = False) -> None:

        self.start = start
        self.end = end
        self.is_drowned = is_drowned
        self.decks = []

        if self.start[0] != self.end[0]:
            ship_size = abs(self.end[0] - self.start[0]) + 1
            for cell in range(ship_size):
                if self.start[0] < self.end[0]:
                    self.decks.append(Deck(self.start[0] + cell, self.end[1]))
                else:
                    self.decks.append(Deck(self.start[0] - cell, self.end[1]))
        elif self.start[1] != self.end[1]:
            ship_size = abs(self.end[1] - self.start[1]) + 1
            for cell in range(ship_size):
                if self.start[1] < self.end[1]:
                    self.decks.append(Deck(self.start[0],
                                           self.start[1] + cell))
                else:
                    self.decks.append(Deck(self.start[0],
                                           self.start[1] - cell))
        else:
            self.decks.append(Deck(self.start[0], self.end[1]))

    def get_deck(self, row: int, column: int) -> Deck | None:

        for deck in self.decks:
            if row == deck.row and column == deck.column:
                return deck

        return None

    def fire(self, row: int, column: int) -> None:

        fired_deck = self.get_deck(row, column)

        if fired_deck is not None:
            fired_deck.is_alive = False

            if not any(deck.is_alive for deck in self.decks):
                self.is_drowned = True


class Battleship:

    def __init__(self, ships: list) -> None:

        self.ships = ships
        self.field = {}

        for shi in ships:
            ship = Ship(shi[0], shi[1])
            for deck in ship.decks:
                self.field[(deck.row, deck.column)] = ship

        if not self._validate_field():
            raise ValueError("Invalid field")

    def fire(self, location: tuple) -> str:

        if location in self.field:
            self.field[location].fire(location[0], location[1])
            if self.field[location].is_drowned:
                return "Sunk!"

            return "Hit!"

        return "Miss!"

    def print_field(self) -> None:

        empty = "~"
        alive = "\u25A1"
        hit = "*"
        sunk = "x"

        for row in range(10):
            for column in range(10):
                symbol = empty
                if (row, column) in self.field:
                    ship = self.field[(row, column)]
                    if ship.is_drowned:
                        symbol = sunk
                    else:
                        deck = ship.get_deck(row, column)
                        if deck.is_alive:
                            symbol = alive
                        else:
                            symbol = hit
                print(symbol, end=" ")
            print()

    def _validate_field(self) -> bool:

        ships_count = {
            1: 0,
            2: 0,
            3: 0,
            4: 0
        }

        for ship in self.ships:

            if ship[0][0] != ship[1][0]:
                ship_size = abs(ship[1][0] - ship[0][0]) + 1
            elif ship[0][1] != ship[1][1]:
                ship_size = abs(ship[1][1] - ship[0][1]) + 1
            else:
                ship_size = 1

            if ship_size in ships_count:
                ships_count[ship_size] += 1
            else:
                return False

        correct_ships = {
            1: 4,
            2: 3,
            3: 2,
            4: 1
        }

        if ships_count != correct_ships:
            return False

        for cell in self.field.keys():
            neighbours = [
                (cell[0] - 1, cell[1] - 1),
                (cell[0], cell[1] - 1),
                (cell[0] + 1, cell[1] - 1),
                (cell[0] - 1, cell[1]),
                (cell[0] + 1, cell[1]),
                (cell[0] - 1, cell[1] + 1),
                (cell[0], cell[1] + 1),
                (cell[0] + 1, cell[1] + 1)
            ]

            for neighbour in neighbours:
                if neighbour in self.field:
                    if self.field[neighbour] != self.field[cell]:
                        return False
        return True
