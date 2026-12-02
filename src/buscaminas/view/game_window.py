import tkinter as tk
from tkinter import ttk

from buscaminas.model import CellState, GameStatus, Difficulty

from buscaminas.controller import GameController

from pathlib import Path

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
        self.root.update_idletasks()
        self.root.geometry("")

    def _create_widgets(self):
        """Crea los elementos principales de la ventana."""

                # Encabezado principal
        self.title_frame = tk.Frame(
            self.root,
            bg="#D9D9D9",
            pady=18
        )
        self.title_frame.pack(fill="x")

        # Cargar imágenes decorativas
        assets_path = Path(__file__).resolve().parents[1] / "assets"

        bomb_source = tk.PhotoImage(
            file=str(assets_path / "bomb_title.png")
        )

        flag_source = tk.PhotoImage(
            file=str(assets_path / "flag_title.png")
        )

        self.title_bomb_icon = bomb_source
        self.title_flag_icon = flag_source

        # Distribución del encabezado
        self.title_frame.columnconfigure(0, weight=1)
        self.title_frame.columnconfigure(1, weight=2)
        self.title_frame.columnconfigure(2, weight=1)

        # Decoración izquierda
        left_decoration = tk.Frame(
            self.title_frame,
            bg="#D9D9D9"
        )
        left_decoration.grid(row=0, column=0)

        for icon in (
            self.title_bomb_icon,
            self.title_flag_icon,
        ):
            tk.Label(
                left_decoration,
                image=icon,
                bg="#D9D9D9"
            ).pack(side="left", padx=4)

        # Título centrado
        tk.Label(
            self.title_frame,
            text="BUSCAMINAS",
            font=("Orbitron", 30, "bold"),
            fg="#344f60",
            bg="#D9D9D9"
        ).grid(row=0, column=1)

        # Decoración derecha
        right_decoration = tk.Frame(
            self.title_frame,
            bg="#D9D9D9"
        )
        right_decoration.grid(row=0, column=2)

        for icon in (
            self.title_bomb_icon,
            self.title_flag_icon,
        ):
            tk.Label(
                right_decoration,
                image=icon,
                bg="#D9D9D9"
            ).pack(side="left", padx=4)

        # Panel superior de controles
        self.header = tk.Frame(
            self.root,
            bg="#D9D9D9",
            padx=8,
            pady=8,
            highlightbackground="#526D82",
            highlightthickness=2
        )
        self.header.pack(fill="x", padx=15, pady=8)

        # Estilos personalizados
        style = ttk.Style(self.root)
        style.theme_use("clam")

        style.configure(
            "Modern.TCombobox",
            font=("Segoe UI", 10, "bold"),
            padding=6,
            foreground="#FFFFFF",
            fieldbackground="#526D82",
            background="#526D82",
            arrowcolor="#FFFFFF",
            bordercolor="#405968",
            relief="solid",
            borderwidth=1
        )

        style.map(
            "Modern.TCombobox",
            fieldbackground=[
                ("readonly", "#526D82")
            ],
            foreground=[
                ("readonly", "#FFFFFF")
            ],
            selectbackground=[
                ("readonly", "#526D82")
            ],
            selectforeground=[
                ("readonly", "#FFFFFF")
            ]
        )

        style.configure(
            "Primary.TButton",
            font=("Segoe UI", 10, "bold"),
            padding=(14, 8),
            foreground="#FFFFFF",
            background="#526D82",
            bordercolor="#405968",
            lightcolor="#718B9E",
            darkcolor="#405968",
            borderwidth=2,
            relief="raised"
        )

        style.map(
            "Primary.TButton",
            background=[
                ("pressed", "#405968"),
                ("active", "#647F91")
            ],
            relief=[
                ("pressed", "sunken"),
                ("!pressed", "raised")
            ]
        )

        # Distribución horizontal
        for column in range(4):
            self.header.columnconfigure(column, weight=1)

        # Selector de dificultad
        self.difficulty = tk.StringVar(value="Fácil")

        self.difficulty_selector = ttk.Combobox(
            self.header,
            textvariable=self.difficulty,
            values=["Fácil", "Medio", "Difícil"],
            state="readonly",
            width=12,
            font=("Segoe UI", 10, "bold"),
            style="Modern.TCombobox"
        )
        self.difficulty_selector.grid(
            row=0, column=0, sticky="w", padx=5
        )
        self.difficulty_selector.bind(
            "<<ComboboxSelected>>",
            lambda event: self.start_new_game()
        )

        # Cargar iconos
        assets_path = Path(__file__).resolve().parents[1] / "assets"

        self.timer_icon = tk.PhotoImage(
            file=str(assets_path / "timer_icon.png")
        )

        self.flag_icon = tk.PhotoImage(
            file=str(assets_path / "flag_icon.png")
        )

        # Temporizador
        timer_frame = tk.Frame(
            self.header,
            bg="#E8EDF1",
            padx=8,
            pady=5,
            highlightbackground="#526D82",
            highlightthickness=1
        )
        timer_frame.grid(row=0, column=1)

        tk.Label(
            timer_frame,
            image=self.timer_icon,
            bg="#E8EDF1"
        ).pack(side="left", padx=3)

        self.timer_label = tk.Label(
            timer_frame,
            text="000",
            font=("Arial", 11, "bold"),
            fg="#263746",
            bg="#E8EDF1"
        )
        self.timer_label.pack(side="left", padx=3)

        # Contador de minas
        mine_frame = tk.Frame(
            self.header,
            bg="#E8EDF1",
            padx=8,
            pady=5,
            highlightbackground="#526D82",
            highlightthickness=1
        )
        mine_frame.grid(row=0, column=2)

        tk.Label(
            mine_frame,
            image=self.flag_icon,
            bg="#E8EDF1"
        ).pack(side="left", padx=3)

        self.mine_counter = tk.Label(
            mine_frame,
            text="010",
            font=("Arial", 11, "bold"),
            fg="#263746",
            bg="#E8EDF1"
        )
        self.mine_counter.pack(side="left", padx=3)

        # Botón de nueva partida
        self.new_game_button = ttk.Button(
            self.header,
            text="Nueva partida",
            command=self.start_new_game,
            style="Primary.TButton"
        )
        self.new_game_button.grid(
            row=0, column=3, sticky="e", padx=5
        )

        # Área del tablero
        self.board_frame = tk.Frame(
            self.root,
            bg="#526D82",
            padx=4,
            pady=4,
            highlightbackground="#405968",
            highlightthickness=1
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

        cell_size = 22
        spacing = 1

        self.board_frame.configure(
            width=columns * (cell_size + spacing) - spacing + 10,
            height=rows * (cell_size + spacing) - spacing + 10
        )

        self.board_frame.pack_propagate(False)

        for row in range(rows):
            current_row = []

            for column in range(columns):

                cell = tk.Button(
                    self.board_frame,
                    text="",
                    width=0,
                    height=0,
                    padx=0,
                    pady=0,
                    bd=1,
                    highlightthickness=0,
                    relief="raised",
                    font=("Arial", 10, "bold"),
                    bg="#C0C0C0",
                    activebackground="#E0E0E0",
                    command=lambda r=row, c=column:
                        self.controller.on_left_click(r, c)
                )

                cell.place(
                    x=column * (cell_size + spacing),
                    y=row * (cell_size + spacing),
                    width=cell_size,
                    height=cell_size
                )

                cell.bind(
                    "<Button-3>",
                    lambda event, r=row, c=column:
                        self.controller.on_right_click(r, c)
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
                bg="#D0D0D0",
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
                    bg="#F0F0F0",
                    fg=number_colors.get(adjacent_mines, "black"),
                    relief="sunken",
                    font=("Arial", 10, "bold")
                )

            else:
                cell.config(
                    text="",
                    bg="#F0F0F0",
                    fg="black",
                    relief="sunken"
                )

    def update_mine_counter(self, remaining_mines):
        """Actualiza el contador de minas mostrado en pantalla."""

        self.mine_counter.config(
            text=str(remaining_mines)
    )


    def update_timer(self, elapsed_seconds):
        """Actualiza el tiempo transcurrido de la partida."""

        self.timer_label.config(
        text=f"{elapsed_seconds:03d}"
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

        width = max(dialog.winfo_reqwidth(), 360)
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
