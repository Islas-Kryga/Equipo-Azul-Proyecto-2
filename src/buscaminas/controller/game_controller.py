from __future__ import annotations

from buscaminas.model import (
    CellState,
    DIFFICULTY_CONFIGS,
    Difficulty,
    GameStatus,
    MinesweeperGameFactory,
)
from buscaminas.controller.timer import GameTimer


class GameController:

    def __init__(self, view, root, factory=None, initial_difficulty=Difficulty.EASY):
        self._view = view
        self._factory = factory if factory is not None else MinesweeperGameFactory()
        self._difficulty = initial_difficulty
        self._game = None
        self._unsubscribe = None
        self._timer = GameTimer(root, self._on_tick)

    def start(self):
        self._new_game(self._difficulty)

    def on_left_click(self, row, column):
        if not self._game_active():
            return
        result = self._game.reveal(row, column)
        if result.first_reveal and result.status == GameStatus.IN_PROGRESS:
            self._timer.start()

    def on_right_click(self, row, column):
        if not self._game_active():
            return
        result = self._game.toggle_flag(row, column)
        if result.changed:
            self._timer.start()

    def on_new_game(self, difficulty):
        self._new_game(difficulty)

    def _game_active(self):
        if self._game is None:
            return False
        return self._game.status not in (GameStatus.WON, GameStatus.LOST)

    def _new_game(self, difficulty):

        if self._unsubscribe is not None:
            self._unsubscribe()
            self._unsubscribe = None

        self._difficulty = difficulty
        self._game = self._factory.create_from_difficulty(difficulty)

        self._unsubscribe = self._game.subscribe(self._on_game_change)

        self._view.reset()
        self._timer.reset()
        self._refresh_view(self._game.snapshot())

    def _on_game_change(self, snapshot):

        self._refresh_view(snapshot)
        if snapshot.status in (GameStatus.WON, GameStatus.LOST):
            self._timer.stop()
            self._view.show_game_over(snapshot.status)

    def _refresh_view(self, snapshot):
        self._view.render(snapshot)
        self._view.update_flags_remaining(self._remaining_flags(snapshot))

    def _remaining_flags(self, snapshot):
        placed = sum(
            1
            for row in snapshot.cells
            for cell in row
            if cell.state is CellState.FLAGGED
        )
        return DIFFICULTY_CONFIGS[self._difficulty].mine_count - placed

    def _on_tick(self, seconds):
        self._view.update_timer(seconds)