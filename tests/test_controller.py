from buscaminas.controller import GameController, GameTimer
from buscaminas.model import Difficulty, GameStatus, MinesweeperGame


class FakeView:
    def __init__(self):
        self.last_snapshot = None
        self.last_time = None
        self.last_flags = None
        self.last_game_over = None
        self.reset_calls = 0

    def render(self, snapshot):
        self.last_snapshot = snapshot

    def update_timer(self, seconds):
        self.last_time = seconds

    def update_flags_remaining(self, remaining):
        self.last_flags = remaining

    def show_game_over(self, status):
        self.last_game_over = status

    def reset(self):
        self.reset_calls += 1


class FakeRoot:
    def __init__(self):
        self.scheduled = []
        self.cancelled = []

    def after(self, ms, callback):
        job = (ms, callback)
        self.scheduled.append(job)
        return job

    def after_cancel(self, job):
        self.cancelled.append(job)
        if job in self.scheduled:
            self.scheduled.remove(job)

    def run_next(self):
        if not self.scheduled:
            return
        _, callback = self.scheduled.pop(0)
        callback()


class FakeFactory:

    def __init__(self, mine_positions=((0, 0),)):
        self.mine_positions = mine_positions
        self.call_count = 0
        self.created_games = []

    def create_from_difficulty(self, difficulty):
        self.call_count += 1
        game = MinesweeperGame(3, 3, list(self.mine_positions))
        self.created_games.append(game)
        return game


def make_controller(mines=((0, 0),)):
    view = FakeView()
    root = FakeRoot()
    factory = FakeFactory(mine_positions=mines)
    controller = GameController(
        view=view,
        root=root,
        factory=factory,
        initial_difficulty=Difficulty.EASY,
    )
    return controller, view, root, factory


# --- Controlador ---

def test_start_renders_initial_state():
    controller, view, root, factory = make_controller()
    controller.start()
    assert view.last_snapshot is not None
    assert view.last_snapshot.status is GameStatus.READY
    assert view.last_flags == 10  # EASY tiene 10 minas


def test_left_click_reveals_and_starts_timer():
    controller, view, root, factory = make_controller()
    controller.start()
    controller.on_left_click(1, 1)
    assert factory.created_games[0].status is GameStatus.IN_PROGRESS
    assert len(root.scheduled) == 1


def test_right_click_places_flag_without_starting_timer():
    controller, view, root, factory = make_controller()
    controller.start()
    controller.on_right_click(1, 1)
    assert view.last_flags == 9
    assert factory.created_games[0].status is GameStatus.READY
    assert root.scheduled == []


def test_left_click_on_mine_loses_and_stops_timer():
    controller, view, root, factory = make_controller(mines=((0, 0),))
    controller.start()
    controller.on_left_click(0, 0)
    assert factory.created_games[0].status is GameStatus.LOST
    assert view.last_game_over is GameStatus.LOST
    assert root.scheduled == []


def test_new_game_creates_new_model():
    controller, view, root, factory = make_controller()
    controller.start()
    first_game = factory.created_games[0]
    controller.on_new_game(Difficulty.MEDIUM)
    assert factory.call_count == 2
    assert factory.created_games[1] is not first_game


def test_new_game_unsubscribes_old_model():
    controller, view, root, factory = make_controller()
    controller.start()
    old_game = factory.created_games[0]
    controller.on_new_game(Difficulty.EASY)

    snapshot_before = view.last_snapshot
    old_game.reveal(1, 1)  # (1,1) no es mina en este tablero
    assert view.last_snapshot is snapshot_before


def test_new_game_resets_view_and_timer():
    controller, view, root, factory = make_controller()
    controller.start()
    controller.on_left_click(1, 1)
    controller.on_new_game(Difficulty.EASY)
    assert view.reset_calls == 2
    assert view.last_time == 0


def test_click_after_game_over_is_ignored():
    controller, view, root, factory = make_controller(mines=((0, 0),))
    controller.start()
    controller.on_left_click(0, 0)
    assert factory.created_games[0].status is GameStatus.LOST

    snapshot_before = view.last_snapshot
    controller.on_left_click(2, 2)
    controller.on_right_click(2, 2)
    assert view.last_snapshot is snapshot_before
    assert factory.created_games[0].status is GameStatus.LOST


# --- Temporizador ---

def test_timer_start_is_idempotent():
    root = FakeRoot()
    timer = GameTimer(root, lambda s: None)
    timer.start()
    timer.start()
    assert len(root.scheduled) == 1


def test_timer_stop_cancels_pending():
    root = FakeRoot()
    timer = GameTimer(root, lambda s: None)
    timer.start()
    timer.stop()
    assert root.scheduled == []


def test_timer_reset_reports_zero_and_stops():
    ticks = []
    root = FakeRoot()
    timer = GameTimer(root, lambda s: ticks.append(s))
    timer.start()
    timer.reset()
    assert ticks == [0]
    assert root.scheduled == []