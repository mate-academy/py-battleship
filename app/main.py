from collections import Counter
from collections.abc import Iterable

Location = tuple[int, int]


class Deck:
    def __init__(self, row: int, column: int, is_alive: bool = True) -> None:
        self.row = row
        self.column = column
        self.is_alive = is_alive


class Ship:
    def __init__(self, start: int, end: int, is_drowned: bool = False) -> None:
        self.start = start
        self.end = end
        self.is_drowned = is_drowned
        self.decks = []
        start_row, start_column = start
        end_row, end_column = end

        start_row, start_column = start
        end_row, end_column = end

        first_row, last_row = sorted((start_row, end_row))
        first_column, last_column = sorted((start_column, end_column))

        if first_row == last_row:
            for column in range(first_column, last_column + 1):
                self.decks.append(Deck(first_row, column))
        else:
            for row in range(first_row, last_row + 1):
                self.decks.append(Deck(row, first_column))

    def get_deck(self, row: int, column: int) -> None:
        for deck in self.decks:
            if deck.row == row and deck.column == column:
                return deck
        return None

    def fire(self, row: int, column: int) -> None:
        # Change the `is_alive` status of the deck
        # And update the `is_drowned` value if it's needed
        if self.get_deck(row, column):
            self.get_deck(row, column).is_alive = False
        for i in self.decks:
            if i.is_alive:
                return
        self.is_drowned = True


class Battleship:
    def __init__(self, ships: Iterable[tuple[Location, Location]]) -> None:
        self.field = {}
        fleet = []

        for start, end in ships:
            ship = Ship(start, end)
            fleet.append(ship)

            for deck in ship.decks:
                self.field[(deck.row, deck.column)] = ship

        self._validate_field(fleet)

    def _validate_field(self, fleet: list[Ship]) -> None:
        if len(fleet) != 10:
            raise ValueError("The fleet must contain exactly 10 ships.")

        lengths = Counter(len(ship.decks) for ship in fleet)
        if lengths != {1: 4, 2: 3, 3: 2, 4: 1}:
            raise ValueError("Incorrect number of ships by length.")

        for ship in fleet:
            for deck in ship.decks:
                for row in range(deck.row - 1, deck.row + 2):
                    for column in range(deck.column - 1, deck.column + 2):
                        neighbor = self.field.get((row, column))

                        if neighbor is not None and neighbor is not ship:
                            raise ValueError("Ships touch or overlap.")

    def fire(self, location: tuple) -> None:
        ship = self.field.get(location)

        if ship is None:
            return "Miss!"

        ship.fire(*location)

        if ship.is_drowned:
            return "Sunk!"

        return "Hit!"
