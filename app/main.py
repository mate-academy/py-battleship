class Deck:
    def __init__(self, row: int, column: int, is_alive: bool = True) -> None:
        self.row = row
        self.column = column
        self.is_alive = is_alive

    def __iter__(self) -> tuple:
        return iter((self.row, self.column))


class Ship:
    def __init__(self, start: tuple, end: tuple,
                 is_drowned: bool = False) -> None:
        self.start = start \
            if (start[0] + start[1]) <= (end[0] + end[1]) else end
        self.end = end \
            if (end[0] + end[1]) >= (start[0] + start[1]) else start
        self.is_drowned = is_drowned
        self.decks = []
        # check if horizontal ship
        if self.start[0] == self.end[0]:
            row = self.start[0]
            column = self.start[1]
            while column <= (self.end[1]):
                self.decks.append(Deck(row, column))
                column += 1
        # for vertical ships
        elif self.start[1] == self.end[1]:
            row = self.start[0]
            column = self.start[1]
            while row <= (self.end[0]):
                self.decks.append(Deck(row, column))
                row += 1
        # for diagonal ships
        else:
            row = self.start[0]
            column = self.start[1]
            while row <= (self.end[0]) and column <= (self.end[1]):
                self.decks.append(Deck(row, column))
                row += 1
                column += 1

    def get_deck(self, row: int, column: int) -> int:
        for index, deck in enumerate(self.decks):
            if deck.row == row and deck.column == column:
                return index

    def fire(self, row: int, column: int) -> None:
        index = self.get_deck(row, column)
        # Change the `is_alive` status of the deck
        self.decks[index].is_alive = False
        if all(not deck.is_alive for deck in self.decks):
            self.is_drowned = True


class Battleship:
    def __init__(self, ships: list) -> None:
        self.ships = (
            self._validate_field([Ship(ship[0], ship[1]) for ship in ships]))
        self.field = {}
        for ship in self.ships:
            for deck in ship.decks:
                self.field[(deck.row, deck.column)] = self.ships.index(ship)

    @classmethod
    def _validate_field(cls, ships: list) -> list:
        if len(ships) != 10:
            raise ValueError("Invalid number of ships. 10 ships required!")

        ship_lengths = [len(ship.decks) for ship in ships]
        if ship_lengths.count(1) != 4:
            raise ValueError("4 single-deck ships required!")
        if ship_lengths.count(2) != 3:
            raise ValueError("3 double-deck ships required!")
        if ship_lengths.count(3) != 2:
            raise ValueError("2 three-deck ships required!")
        if ship_lengths.count(4) != 1:
            raise ValueError("1 four-deck ship required!")

        occupied = {}
        for ship in ships:
            for coord in ship.decks:
                if coord in occupied:
                    raise ValueError("Ships cannot overlap!")
                coordinate = (coord.row, coord.column)
                occupied[coordinate] = ship

            for (row, col), current_ship in occupied.items():
                for d_row in (-1, 0, 1):
                    for d_col in (-1, 0, 1):
                        if d_row == 0 and d_col == 0:
                            continue
                        neighbor = (row + d_row, col + d_col)
                        if (neighbor in occupied and occupied[neighbor]
                                is not current_ship):
                            raise ValueError("Ships found too close together!")

        return ships

    def fire(self, location: tuple) -> str:
        if location not in self.field.keys():
            return "Miss!"
        ship_index = self.field[location]
        self.ships[ship_index].fire(location[0], location[1])
        if self.ships[ship_index].is_drowned:
            return "Sunk!"
        return "Hit!"

    def print_field(self) -> None:
        for row in range(10):
            for column in range(10):
                if (row, column) in self.field.keys():
                    ship_index = self.field[(row, column)]
                    deck_index = (
                        self.ships[ship_index].decks.index((row, column)))
                    if self.ships[ship_index].is_drowned:
                        print("x")
                    elif not self.ships[ship_index].decks[deck_index].is_alive:
                        print("*", end=" ")
                    elif self.ships[ship_index].decks[deck_index].is_alive:
                        print(u"\u25A1", end=" ")
                    else:
                        print("~", end=" ")
            print("\n")
