from collections import Counter
from typing import List, Optional, Tuple


Coordinate = Tuple[int, int]
BOARD_SIZE = 10


class Deck:
    def __init__(self, row: int, column: int, is_alive: bool = True) -> None:
        self.row = row
        self.column = column
        self.is_alive = is_alive


class Ship:
    def __init__(
        self, start: Coordinate, end: Coordinate, is_drowned: bool = False
    ) -> None:
        first_row, last_row = sorted((start[0], end[0]))
        first_column, last_column = sorted((start[1], end[1]))
        if first_row != last_row and first_column != last_column:
            raise ValueError("Ships must be horizontal or vertical.")
        if not (
            0 <= first_row <= last_row < BOARD_SIZE
            and 0 <= first_column <= last_column < BOARD_SIZE
        ):
            raise ValueError("Ships must be within the field.")

        self.is_drowned = is_drowned
        self.decks = [
            Deck(row, column, is_alive=not is_drowned)
            for row in range(first_row, last_row + 1)
            for column in range(first_column, last_column + 1)
        ]

    def get_deck(self, row: int, column: int) -> Optional[Deck]:
        for deck in self.decks:
            if deck.row == row and deck.column == column:
                return deck
        return None

    def fire(self, row: int, column: int) -> str:
        deck = self.get_deck(row, column)
        if deck is None or not deck.is_alive:
            return "Miss!"

        deck.is_alive = False
        self.is_drowned = not any(deck.is_alive for deck in self.decks)
        return "Sunk!" if self.is_drowned else "Hit!"


class Battleship:
    def __init__(self, ships: List[Tuple[Coordinate, Coordinate]]) -> None:
        self.ships = [Ship(start, end) for start, end in ships]
        self.field = {
            (deck.row, deck.column): ship
            for ship in self.ships
            for deck in ship.decks
        }
        self._validate_field()

    def _validate_field(self) -> None:
        fleet = Counter(len(ship.decks) for ship in self.ships)
        if fleet != {1: 4, 2: 3, 3: 2, 4: 1}:
            raise ValueError("The fleet must contain 4, 3, 2 and 1 ships "
                             "of lengths 1, 2, 3 and 4 respectively.")

        for ship in self.ships:
            for deck in ship.decks:
                for row in range(deck.row - 1, deck.row + 2):
                    for column in range(deck.column - 1, deck.column + 2):
                        neighbor = self.field.get((row, column))
                        if neighbor is not None and neighbor is not ship:
                            raise ValueError("Ships cannot overlap or touch.")

    def fire(self, location: Coordinate) -> str:
        ship = self.field.get(location)
        if ship is None:
            return "Miss!"
        return ship.fire(*location)

    def print_field(self) -> None:
        for row in range(BOARD_SIZE):
            print(" ".join(
                self._cell_symbol(row, column)
                for column in range(BOARD_SIZE)
            ))

    def _cell_symbol(self, row: int, column: int) -> str:
        ship = self.field.get((row, column))
        if ship is None:
            return "~"
        if ship.is_drowned:
            return "x"
        deck = ship.get_deck(row, column)
        return "\u25A1" if deck is not None and deck.is_alive else "*"
