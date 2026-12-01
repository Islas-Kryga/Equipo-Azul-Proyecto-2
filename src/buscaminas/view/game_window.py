import tkinter as tk
from tkinter import ttk

from buscaminas.model import CellState, GameStatus, Difficulty

from buscaminas.controller import GameController

class GameWindow:
    """Ventana principal del juego Buscaminas."""

    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Buscaminas")
        self.root.resizable(True, True)

        self.cells = []

        self._create_widgets()
        self.create_board(9, 9)

        # Inicializar el controlador
        self.controller = GameController(self, self.root)
        self.controller.start()

    def _create_widgets(self):
        """Crea los elementos principales de la ventana."""

        # Panel superior
        self.header = ttk.Frame(self.root, padding=10)
        self.header.pack(fill="x")

        # Selector de dificultad
        self.difficulty = tk.StringVar(value="Fácil")

        self.difficulty_selector = ttk.Combobox(
            self.header,
            textvariable=self.difficulty,
            values=["Fácil", "Medio", "Difícil"],
            state="readonly",
            width=12
        )
        self.difficulty_selector.pack(side="left", padx=5)
        self.difficulty_selector.bind(
            "<<ComboboxSelected>>",
            lambda event: self.start_new_game()
        )

        # Botón de nueva partida
        self.new_game_button = ttk.Button(
            self.header,
            text="Nueva partida",
            command=self.start_new_game
        )
        self.new_game_button.pack(side="left", padx=5)

        # Contador de minas
        self.mine_counter = ttk.Label(
            self.header,
            text="Minas: 010"
        )
        self.mine_counter.pack(side="right", padx=10)

        # Temporizador
        self.timer_label = ttk.Label(
            self.header,
            text="Tiempo: 000"
        )
        self.timer_label.pack(side="right", padx=10)

        # Área del tablero
        self.board_frame = ttk.Frame(
            self.root,
            padding=10,
            relief="sunken"
        )
        self.board_frame.pack(padx=10, pady=10)

    def start_new_game(self):
        """Inicia una nueva partida con la dificultad seleccionada."""

        selected = self.difficulty.get()

        difficulties = {
            "Fácil": Difficulty.EASY,
            "Medio": Difficulty.MEDIUM,
            "Difícil": Difficulty.HARD
        }

        self.controller.on_new_game(difficulties[selected])

    def create_board(self, rows, columns):
        """Crea la cuadrícula visual del tablero."""

        for widget in self.board_frame.winfo_children():
            widget.destroy()

        self.cells = []

        for row in range(rows):
            current_row = []

            for column in range(columns):
                cell = tk.Button(
                    self.board_frame,
                    text="",
                    width=2,
                    height=1,
                    relief="raised",
                    font=("Arial", 10, "bold"),
                    bg="#C0C0C0",
                    activebackground="#D0D0D0",
                    command=lambda r=row, c=column:
         self.controller.on_left_click(r, c)
                )

                cell.bind(
                    "<Button-3>",
                    lambda event, r=row, c=column:
         self.controller.on_right_click(r, c)
                )

                cell.grid(
                    row=row,
                    column=column,
                    padx=1,
                    pady=1
                )

                current_row.append(cell)

            self.cells.append(current_row)

    def update_cell(
        self,
        row,
        column,
        state,
        adjacent_mines=0,
        is_mine=False
    ):
        """Actualiza la representación visual de una casilla."""

        if not (0 <= row < len(self.cells)):
            return

        if not (0 <= column < len(self.cells[row])):
            return

        cell = self.cells[row][column]

        if state == "covered":
            cell.config(
                text="",
                bg="#C0C0C0",
                fg="black",
                relief="raised"
            )

        elif state == "flagged":
            cell.config(
                text="🚩",
                bg="#C0C0C0",
                fg="red",
                relief="raised"
            )

        elif state == "revealed":

            if is_mine:
                cell.config(
                    text="💣",
                    bg="#FF7777",
                    fg="black",
                    relief="sunken",
                    font=("Arial", 11)
                )

            elif adjacent_mines > 0:
                number_colors = {
                    1: "blue",
                    2: "green",
                    3: "red",
                    4: "darkblue",
                    5: "brown",
                    6: "cyan",
                    7: "black",
                    8: "gray"
                }

                cell.config(
                    text=str(adjacent_mines),
                    bg="#E0E0E0",
                    fg=number_colors.get(adjacent_mines, "black"),
                    relief="sunken"
                )

            else:
                cell.config(
                    text="",
                    bg="#E0E0E0",
                    fg="black",
                    relief="sunken"
                )

    def update_mine_counter(self, remaining_mines):
        """Actualiza el contador de minas mostrado en pantalla."""

        self.mine_counter.config(
            text=f"Minas: {remaining_mines}"
        )

    def update_timer(self, elapsed_seconds):
        """Actualiza el tiempo transcurrido de la partida."""

        self.timer_label.config(
            text=f"Tiempo: {elapsed_seconds:03d}"
        )

    # Métodos requeridos por el controlador

    def reset(self):
        """Reinicia los elementos visuales de la partida."""

        self.update_timer(0)
        self.update_mine_counter(0)

    def render(self, snapshot):
        """Representa en pantalla el estado recibido del modelo."""

        rows = snapshot.rows
        columns = snapshot.columns

        # Recrear el tablero solamente si cambian sus dimensiones.
        if (
            len(self.cells) != rows
            or not self.cells
            or len(self.cells[0]) != columns
        ):
            self.create_board(rows, columns)

        for row in range(rows):
            for column in range(columns):

                cell_snapshot = snapshot.cells[row][column]

                if cell_snapshot.state is CellState.COVERED:
                    state = "covered"

                elif cell_snapshot.state is CellState.FLAGGED:
                    state = "flagged"

                else:
                    state = "revealed"

                self.update_cell(
                    row,
                    column,
                    state,
                    adjacent_mines=(
                        cell_snapshot.adjacent_mines
                        if cell_snapshot.adjacent_mines is not None
                        else 0
                    ),
                    is_mine=cell_snapshot.is_mine is True
                )

    def update_flags_remaining(self, remaining):
        """Actualiza el contador de minas restantes."""

        self.update_mine_counter(remaining)

    def show_game_over(self, status):
        """Muestra el mensaje correspondiente al resultado de la partida."""

        if status is GameStatus.WON:
            self.show_message(
                "🎉 ¡VICTORIA! 🎉",
                "¡Felicidades! 🥳\n"
                "Has despejado el tablero.\n"
                "¡Eres un experto en Buscaminas!"
            )

        elif status is GameStatus.LOST:
            self.show_message(
                "💣 ¡FIN DE LA PARTIDA! 💣",
                "¡Oh no! 💀\n"
                "Has encontrado una mina.\n"
                "¡No te rindas, inténtalo de nuevo!"
            )

    def show_message(self, title, message):
        """Muestra una ventana personalizada con el mensaje centrado."""

        dialog = tk.Toplevel(self.root)
        dialog.title(title)
        dialog.resizable(False, False)
        dialog.transient(self.root)

        frame = ttk.Frame(dialog, padding=20)
        frame.pack(fill="both", expand=True)

        message_label = ttk.Label(
            frame,
            text=message,
            justify="center",
            anchor="center",
            font=("Arial", 11)
        )
        message_label.pack(pady=(5, 20))

        accept_button = tk.Button(
            frame,
            text="Aceptar",
            command=dialog.destroy,
            width=12,
            takefocus=False,
            highlightthickness=0
        )
        accept_button.pack()

        dialog.update_idletasks()
        self.root.update_idletasks()

        width = dialog.winfo_reqwidth()
        height = dialog.winfo_reqheight()

        x = self.root.winfo_rootx() + (
            self.root.winfo_width() - width
        ) // 2

        y = self.root.winfo_rooty() + (
            self.root.winfo_height() - height
        ) // 2

        dialog.geometry(f"{width}x{height}+{x}+{y}")

        dialog.focus_set()

    def run(self):
        """Inicia el ciclo principal de la interfaz."""

        self.root.mainloop()


if __name__ == "__main__":
    GameWindow().run()
