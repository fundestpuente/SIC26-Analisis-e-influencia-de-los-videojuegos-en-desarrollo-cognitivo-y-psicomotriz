

import json
import time
import tkinter as tk
from tkinter import ttk
from pathlib import Path
from datetime import date

try:
    import winsound  
except ImportError:
    winsound = None



LIMITE_DIARIO_HORAS = 3
LIMITE_DIARIO_SEGUNDOS = LIMITE_DIARIO_HORAS * 60 * 60

JUEGOS_RECOMENDADOS = [
    "Hollow Knight",
    "Hollow Knight: Silksong",
    "Celeste",
    "Hades",
    "Outer Wilds",
    "Zelda Ocarina Of Time",
    "Zelda Majoras Mask",
    "CALL OF DUTY"
]


BG = "#0B1220"
SIDEBAR = "#111B2E"
CARD = "#17243A"
CARD_LIGHT = "#1D2D47"
TEXT = "#F3F6FC"
MUTED = "#A7B4C8"
ACCENT = "#8B7CFF"
ACCENT_HOVER = "#7464EB"
CYAN = "#55D6D0"
BORDER = "#2D3D59"
SUCCESS = "#69D6A5"
WARNING = "#FFC66D"


class Proyecto_almanaque(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Proyecto Almanaque | Controla tu Juego")
        self.geometry("1080x740")
        self.minsize(900, 650)
        self.configure(bg=BG)

        self.data_path = Path.home() / ".proyectoalmanaque" / "proyectoalmanaque_data.json"
        self.current_day = date.today().isoformat()
        self.daily_seconds = 0.0
        self.completed_games = set()

        self.running = False
        self.session_seconds = 0.0
        self.last_tick = None
        self.last_saved = time.monotonic()
        self.alarm_window = None
        self.limit_window = None
        self.current_page = "play"

        self._load_data()
        self._build_styles()
        self._build_shell()
        self.show_play_page()
        self.protocol("WM_DELETE_WINDOW", self.on_close)
        self.after(250, self._tick)

    # --------------------------------------------------------
    # Datos persistentes
    # --------------------------------------------------------

    def _load_data(self):
        try:
            if self.data_path.exists():
                data = json.loads(self.data_path.read_text(encoding="utf-8"))
                saved_day = data.get("date")
                if saved_day == self.current_day:
                    self.daily_seconds = max(0.0, float(data.get("daily_seconds", 0)))
                else:
                    self.daily_seconds = 0.0
                self.completed_games = set(data.get("completed_games", []))
        except (OSError, ValueError, TypeError, json.JSONDecodeError):
            self.daily_seconds = 0.0
            self.completed_games = set()
        self._save_data()

    def _save_data(self):
        try:
            self.data_path.parent.mkdir(parents=True, exist_ok=True)
            data = {
                "date": self.current_day,
                "daily_seconds": round(self.daily_seconds, 2),
                "completed_games": sorted(self.completed_games),
            }
            temp_path = self.data_path.with_suffix(".tmp")
            temp_path.write_text(
                json.dumps(data, ensure_ascii=False, indent=2),
                encoding="utf-8",
            )
            temp_path.replace(self.data_path)
            self.last_saved = time.monotonic()
        except OSError:
            
            pass

    def _rollover_if_needed(self):
        today = date.today().isoformat()
        if today != self.current_day:
            self.current_day = today
            self.daily_seconds = 0.0
            self._save_data()
            self.refresh_ui()


    @staticmethod
    def format_time(seconds):
        total = max(0, int(seconds))
        hours = total // 3600
        minutes = (total % 3600) // 60
        secs = total % 60
        return f"{hours:02d}:{minutes:02d}:{secs:02d}"

    @staticmethod
    def format_hours_minutes(seconds):
        total_minutes = max(0, int(seconds // 60))
        hours, minutes = divmod(total_minutes, 60)
        return f"{hours} h {minutes:02d} min"

    def remaining_seconds(self):
        return max(0.0, LIMITE_DIARIO_SEGUNDOS - self.daily_seconds)

    def _play_alarm_sound(self):
        try:
            if winsound is not None:
                winsound.PlaySound(
                    "SystemExclamation",
                    winsound.SND_ALIAS | winsound.SND_ASYNC,
                )
            else:
                self.bell()
        except Exception:
            try:
                self.bell()
            except Exception:
                pass

    def _build_styles(self):
        style = ttk.Style(self)
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        style.configure(
            "Proyecto Almanaque.Horizontal.TProgressbar",
            troughcolor=CARD_LIGHT,
            background=CYAN,
            bordercolor=CARD_LIGHT,
            lightcolor=CYAN,
            darkcolor=CYAN,
            thickness=12,
        )

    def _build_shell(self):
        shell = tk.Frame(self, bg=BG)
        shell.pack(fill="both", expand=True)

        self.sidebar = tk.Frame(shell, bg=SIDEBAR, width=235)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        brand = tk.Frame(self.sidebar, bg=SIDEBAR)
        brand.pack(fill="x", padx=22, pady=(28, 34))
        tk.Label(
            brand, text="◉", bg=SIDEBAR, fg=ACCENT,
            font=("Segoe UI", 24, "bold")
        ).pack(side="left")
        tk.Label(
            brand, text="Almanaque", bg=SIDEBAR, fg=TEXT,
            font=("Segoe UI", 14, "bold")
        ).pack(side="left", padx=(8, 0))

        tk.Label(
            self.sidebar, text="MENÚ", bg=SIDEBAR, fg=MUTED,
            font=("Segoe UI", 9, "bold"), anchor="w"
        ).pack(fill="x", padx=22, pady=(0, 10))

        self.play_nav = self._nav_button(
            self.sidebar, "▶   Jugar", self.show_play_page
        )
        self.play_nav.pack(fill="x", padx=14, pady=4)

        self.games_nav = self._nav_button(
            self.sidebar, "▣   Juegos recomendados", self.show_games_page
        )
        self.games_nav.pack(fill="x", padx=14, pady=4)

        spacer = tk.Frame(self.sidebar, bg=SIDEBAR)
        spacer.pack(fill="both", expand=True)

        daily_card = tk.Frame(self.sidebar, bg=CARD, padx=16, pady=16)
        daily_card.pack(fill="x", padx=14, pady=(12, 22))
        tk.Label(
            daily_card, text="TU TIEMPO DE HOY", bg=CARD, fg=MUTED,
            font=("Segoe UI", 8, "bold")
        ).pack(anchor="w")
        self.sidebar_time_var = tk.StringVar(value="00:00:00")
        tk.Label(
            daily_card, textvariable=self.sidebar_time_var, bg=CARD,
            fg=TEXT, font=("Segoe UI", 22, "bold")
        ).pack(anchor="w", pady=(6, 0))
        self.sidebar_remaining_var = tk.StringVar(value="3 h disponibles")
        tk.Label(
            daily_card, textvariable=self.sidebar_remaining_var,
            bg=CARD, fg=CYAN, font=("Segoe UI", 9)
        ).pack(anchor="w", pady=(2, 0))

        self.workspace = tk.Frame(shell, bg=BG)
        self.workspace.pack(side="left", fill="both", expand=True)

        header = tk.Frame(self.workspace, bg=BG)
        header.pack(fill="x", padx=34, pady=(24, 8))
        tk.Label(
            header, text="Diviertete y Cuidate", bg=BG, fg=ACCENT,
            font=("Segoe UI", 9, "bold")
        ).pack(anchor="w")
        tk.Label(
            header, text="Tu espacio de juego", bg=BG, fg=TEXT,
            font=("Segoe UI", 19, "bold")
        ).pack(anchor="w", pady=(3, 0))

        self.content = tk.Frame(self.workspace, bg=BG)
        self.content.pack(fill="both", expand=True, padx=34, pady=(12, 28))

    def _nav_button(self, parent, text, command):
        return tk.Button(
            parent,
            text=text,
            command=command,
            anchor="w",
            bg=SIDEBAR,
            fg=MUTED,
            activebackground=CARD_LIGHT,
            activeforeground=TEXT,
            relief="flat",
            bd=0,
            padx=14,
            pady=13,
            font=("Segoe UI", 10, "bold"),
            cursor="hand2",
        )

    def _set_active_nav(self, page):
        self.current_page = page
        for button, selected in (
            (self.play_nav, page == "play"),
            (self.games_nav, page == "games"),
        ):
            button.configure(
                bg=CARD_LIGHT if selected else SIDEBAR,
                fg=TEXT if selected else MUTED,
            )

    def _clear_content(self):
        for widget in self.content.winfo_children():
            widget.destroy()

    def _make_card(self, parent, **kwargs):
        return tk.Frame(
            parent,
            bg=kwargs.get("bg", CARD),
            highlightthickness=1,
            highlightbackground=BORDER,
            bd=0,
        )

    def _make_button(self, parent, text, command, primary=True, state="normal"):
        bg = ACCENT if primary else CARD_LIGHT
        active = ACCENT_HOVER if primary else BORDER
        fg = "#FFFFFF" if primary else TEXT
        return tk.Button(
            parent,
            text=text,
            command=command,
            state=state,
            bg=bg,
            fg=fg,
            activebackground=active,
            activeforeground="#FFFFFF",
            disabledforeground="#718096",
            relief="flat",
            bd=0,
            padx=20,
            pady=12,
            font=("Segoe UI", 10, "bold"),
            cursor="hand2" if state == "normal" else "arrow",
        )

    
    def show_play_page(self):
        self._set_active_nav("play")
        self._clear_content()

        tk.Label(
            self.content,
            text="Jugar",
            bg=BG,
            fg=TEXT,
            font=("Segoe UI", 16, "bold"),
        ).pack(anchor="w")
        tk.Label(
            self.content,
            text="Organiza tus sesiones y recuerda hacer pausas.",
            bg=BG,
            fg=MUTED,
            font=("Segoe UI", 10),
        ).pack(anchor="w", pady=(3, 17))

        stats = tk.Frame(self.content, bg=BG)
        stats.pack(fill="x", pady=(0, 18))
        for i in range(3):
            stats.grid_columnconfigure(i, weight=1, uniform="stats")

        self.today_stat_var = tk.StringVar()
        self.remaining_stat_var = tk.StringVar()
        self.limit_stat_var = tk.StringVar(value=f"{LIMITE_DIARIO_HORAS} horas")

        self._stat_card(stats, 0, "JUGADO HOY", self.today_stat_var, CYAN)
        self._stat_card(stats, 1, "TIEMPO DISPONIBLE", self.remaining_stat_var, SUCCESS)
        self._stat_card(stats, 2, "LÍMITE DIARIO", self.limit_stat_var, WARNING)

        progress_card = self._make_card(self.content)
        progress_card.pack(fill="x", pady=(0, 18))
        progress_inner = tk.Frame(progress_card, bg=CARD)
        progress_inner.pack(fill="x", padx=18, pady=15)
        progress_header = tk.Frame(progress_inner, bg=CARD)
        progress_header.pack(fill="x")
        tk.Label(
            progress_header, text="Uso de tu tiempo diario", bg=CARD,
            fg=TEXT, font=("Segoe UI", 10, "bold")
        ).pack(side="left")
        self.progress_percent_var = tk.StringVar(value="0%")
        tk.Label(
            progress_header, textvariable=self.progress_percent_var,
            bg=CARD, fg=MUTED, font=("Segoe UI", 9)
        ).pack(side="right")
        self.progress = ttk.Progressbar(
            progress_inner,
            style="Proyecto Almanaque.Horizontal.TProgressbar",
            maximum=LIMITE_DIARIO_SEGUNDOS,
            mode="determinate",
        )
        self.progress.pack(fill="x", pady=(11, 0))

        session_card = self._make_card(self.content)
        session_card.pack(fill="both", expand=True)
        session_inner = tk.Frame(session_card, bg=CARD)
        session_inner.pack(fill="both", expand=True, padx=22, pady=20)

        left = tk.Frame(session_inner, bg=CARD)
        left.pack(side="left", padx=(4, 28), pady=3)

        self.timer_canvas = tk.Canvas(
            left, width=240, height=240, bg=CARD,
            highlightthickness=0, cursor="hand2"
        )
        self.timer_canvas.pack()
        self._draw_timer_circle()

        right = tk.Frame(session_inner, bg=CARD)
        right.pack(side="left", fill="both", expand=True, pady=14)
        tk.Label(
            right, text="Una sesión a la vez", bg=CARD, fg=TEXT,
            font=("Segoe UI", 15, "bold")
        ).pack(anchor="w")
        tk.Label(
            right,
            text=("El contador se detiene cada hora para recordarte que\n"
                  "puedes hidratarte y descansar la vista. Tu límite es\n"
                  f"de {LIMITE_DIARIO_HORAS} horas de juego al día."),
            bg=CARD, fg=MUTED, justify="left",
            font=("Segoe UI", 10),
        ).pack(anchor="w", pady=(9, 17))

        self.session_status_var = tk.StringVar(value="Listo para comenzar")
        tk.Label(
            right, textvariable=self.session_status_var,
            bg=CARD, fg=CYAN, font=("Segoe UI", 10, "bold")
        ).pack(anchor="w", pady=(0, 12))

        self.end_button = self._make_button(
            right, "Terminar sesión", self.finish_session,
            primary=False, state="disabled"
        )
        self.end_button.pack(anchor="w")

        self.refresh_ui()

    def _stat_card(self, parent, column, title, variable, accent):
        card = self._make_card(parent)
        card.grid(row=0, column=column, sticky="nsew", padx=(0 if column == 0 else 8, 8 if column < 2 else 0))
        inner = tk.Frame(card, bg=CARD)
        inner.pack(fill="both", padx=15, pady=13)
        tk.Label(
            inner, text=title, bg=CARD, fg=MUTED,
            font=("Segoe UI", 8, "bold")
        ).pack(anchor="w")
        tk.Label(
            inner, textvariable=variable, bg=CARD, fg=accent,
            font=("Segoe UI", 17, "bold")
        ).pack(anchor="w", pady=(5, 0))

    def _draw_timer_circle(self):
        if not hasattr(self, "timer_canvas"):
            return
        canvas = self.timer_canvas
        canvas.delete("all")
        canvas.create_oval(
            15, 15, 225, 225,
            outline=BORDER, width=10,
        )
        canvas.create_arc(
            15, 15, 225, 225,
            start=90,
            extent=-360 * min(1.0, self.daily_seconds / LIMITE_DIARIO_SEGUNDOS),
            style="arc",
            outline=ACCENT,
            width=10,
        )
        canvas.create_oval(
            34, 34, 206, 206,
            fill=CARD_LIGHT,
            outline=CARD_LIGHT,
        )

        if self.running:
            main_text = self.format_time(self.session_seconds)
            sub_text = "EN JUEGO"
            color = CYAN
        else:
            main_text = "COMENZAR"
            sub_text = "▶"
            color = TEXT

        canvas.create_text(
            120, 108, text=main_text, fill=color,
            font=("Segoe UI", 19 if self.running else 17, "bold"),
            tags=("start",),
        )
        canvas.create_text(
            120, 145, text=sub_text, fill=ACCENT,
            font=("Segoe UI", 12, "bold"), tags=("start",),
        )

        if not self.running:
            canvas.tag_bind("start", "<Button-1>", lambda _event: self.start_session())
            canvas.configure(cursor="hand2")
        else:
            canvas.tag_unbind("start", "<Button-1>")
            canvas.configure(cursor="arrow")

    # --------------------------------------------------------
    # Página de juegos recomendados
    # --------------------------------------------------------

    def show_games_page(self):
        self._set_active_nav("games")
        self._clear_content()

        tk.Label(
            self.content, text="Juegos recomendados", bg=BG,
            fg=TEXT, font=("Segoe UI", 16, "bold")
        ).pack(anchor="w")
        tk.Label(
            self.content,
            text="Marca la casilla cuando hayas terminado un juego.\n",
            bg=BG, fg=MUTED, justify="left", font=("Segoe UI", 10)
        ).pack(anchor="w", pady=(4, 18))

        list_card = self._make_card(self.content)
        list_card.pack(fill="both", expand=True)
        inner = tk.Frame(list_card, bg=CARD)
        inner.pack(fill="both", expand=True, padx=20, pady=18)

        header = tk.Frame(inner, bg=CARD)
        header.pack(fill="x", pady=(0, 10))
        tk.Label(
            header, text="LISTA DE JUEGOS", bg=CARD, fg=ACCENT,
            font=("Segoe UI", 9, "bold")
        ).pack(side="left")
        tk.Label(
            header, text="¿Ya te lo pasaste?", bg=CARD, fg=MUTED,
            font=("Segoe UI", 9, "bold")
        ).pack(side="right", padx=(0, 8))

        if not JUEGOS_RECOMENDADOS:
            tk.Label(
                inner,
                text="no hay juegos xd",
                bg=CARD, fg=MUTED, font=("Segoe UI", 10), justify="left"
            ).pack(anchor="w", pady=20)

        for index, game in enumerate(JUEGOS_RECOMENDADOS):
            row_bg = CARD_LIGHT if index % 2 == 0 else CARD
            row = tk.Frame(inner, bg=row_bg, padx=12, pady=12)
            row.pack(fill="x", pady=3)
            tk.Label(
                row, text=game, bg=row_bg, fg=TEXT,
                font=("Segoe UI", 10, "bold")
            ).pack(side="left", fill="x", expand=True)

            var = tk.BooleanVar(value=game in self.completed_games)
            check = tk.Checkbutton(
                row,
                text="Completado",
                variable=var,
                command=lambda name=game, value=var: self.toggle_game(name, value.get()),
                bg=row_bg,
                fg=SUCCESS,
                selectcolor=CARD_LIGHT,
                activebackground=row_bg,
                activeforeground=SUCCESS,
                font=("Segoe UI", 9),
                cursor="hand2",
                relief="flat",
                bd=0,
            )
            check.pack(side="right")

        self.refresh_ui()

    def toggle_game(self, game, completed):
        if completed:
            self.completed_games.add(game)
        else:
            self.completed_games.discard(game)
        self._save_data()

    # Control

    def start_session(self):
        self._rollover_if_needed()
        if self.running:
            return
        if self.remaining_seconds() <= 0:
            self._show_limit_dialog()
            return

        self.session_seconds = 0.0
        self.running = True
        self.last_tick = time.monotonic()
        self._save_data()
        self.refresh_ui()

    def _advance_time(self):

        if not self.running or self.last_tick is None:
            return

        now = time.monotonic()
        delta_real = max(0.0, now - self.last_tick)
        self.last_tick = now
        if delta_real <= 0:
            return

        self._rollover_if_needed()

        next_hour_mark = (int(self.session_seconds // 3600) + 1) * 3600
        seconds_to_hour = max(0.0, next_hour_mark - self.session_seconds)
        seconds_to_limit = self.remaining_seconds()
        delta = min(delta_real, seconds_to_hour, seconds_to_limit)

        self.daily_seconds += delta
        self.session_seconds += delta

        # Limite poner.
        if self.daily_seconds >= LIMITE_DIARIO_SEGUNDOS - 0.02:
            self.daily_seconds = float(LIMITE_DIARIO_SEGUNDOS)
            self.running = False
            self.last_tick = None
            self._save_data()
            self.refresh_ui()
            self._show_limit_dialog()
            return

        if self.session_seconds >= next_hour_mark - 0.02:
            self.session_seconds = float(next_hour_mark)
            self.running = False
            self.last_tick = None
            self._save_data()
            self.refresh_ui()
            self._play_alarm_sound()
            self._show_hourly_dialog()
            return

        if now - self.last_saved >= 2:
            self._save_data()
        self.refresh_ui()

    def _tick(self):
        if not self.winfo_exists():
            return
        self._rollover_if_needed()
        if self.running:
            self._advance_time()
        else:
            self.refresh_ui()
        self.after(250, self._tick)

    def finish_session(self):
        #Tiempo contar hasta el ultimo
        if self.running:
            self._advance_time()

        self.running = False
        self.last_tick = None
        self.session_seconds = 0.0
        self._close_modal(self.alarm_window)
        self.alarm_window = None
        self._save_data()
        self.refresh_ui()

        remaining = self.remaining_seconds()
        if remaining > 0:
            self.session_status_var.set(
                f"Sesión finalizada. Te quedan {self.format_hours_minutes(remaining)} hoy."
            )
        else:
            self.session_status_var.set("Has alcanzado tu limite diario de juego.")

    def _make_modal(self, title, width=440, height=300):
        window = tk.Toplevel(self)
        window.title(title)
        window.configure(bg=BG)
        window.resizable(False, False)
        window.transient(self)
        window.grab_set()
        window.protocol("WM_DELETE_WINDOW", self.finish_session)

        self.update_idletasks()
        x = self.winfo_rootx() + (self.winfo_width() - width) // 2
        y = self.winfo_rooty() + (self.winfo_height() - height) // 2
        window.geometry(f"{width}x{height}+{max(0, x)}+{max(0, y)}")
        return window

    def _show_hourly_dialog(self):
        if self.alarm_window is not None and self.alarm_window.winfo_exists():
            return

        window = self._make_modal("Pausa de una hora", 470, 315)
        self.alarm_window = window

        panel = tk.Frame(window, bg=CARD, padx=28, pady=25)
        panel.pack(fill="both", expand=True, padx=12, pady=12)

        tk.Label(
            panel, text="💧", bg=CARD, fg=CYAN,
            font=("Segoe UI Emoji", 30)
        ).pack()
        tk.Label(
            panel, text="¡Una hora de juego!", bg=CARD, fg=TEXT,
            font=("Segoe UI", 18, "bold")
        ).pack(pady=(8, 7))
        tk.Label(
            panel,
            text="Recuerda tomar agua y descansar la vista\nunos minutos antes de continuar.",
            bg=CARD, fg=MUTED, justify="center",
            font=("Segoe UI", 10)
        ).pack()

        buttons = tk.Frame(panel, bg=CARD)
        buttons.pack(fill="x", pady=(23, 0))
        self._make_button(
            buttons, "Seguir jugando", self._continue_after_break, primary=True
        ).pack(side="left", expand=True, fill="x", padx=(0, 6))
        self._make_button(
            buttons, "Terminar sesión", self.finish_session, primary=False
        ).pack(side="left", expand=True, fill="x", padx=(6, 0))

    def _continue_after_break(self):
        self._close_modal(self.alarm_window)
        self.alarm_window = None
        self._rollover_if_needed()

        if self.remaining_seconds() <= 0:
            self._show_limit_dialog()
            return

        self.running = True
        self.last_tick = time.monotonic()
        self.session_status_var.set("Sesión en curso. ¡Recuerda hidratarte!")
        self.refresh_ui()

    def _show_limit_dialog(self):
        if self.limit_window is not None and self.limit_window.winfo_exists():
            return

        window = self._make_modal("Limite diario alcanzado", 450, 285)
        self.limit_window = window
        # La X solo cierra el aviso; no cambia el tiempo consumido.
        window.protocol("WM_DELETE_WINDOW", lambda: self._close_limit_dialog())

        panel = tk.Frame(window, bg=CARD, padx=28, pady=25)
        panel.pack(fill="both", expand=True, padx=12, pady=12)
        tk.Label(
            panel, text="✓", bg=CARD, fg=SUCCESS,
            font=("Segoe UI", 30, "bold")
        ).pack()
        tk.Label(
            panel, text="Límite diario alcanzado", bg=CARD, fg=TEXT,
            font=("Segoe UI", 17, "bold")
        ).pack(pady=(7, 7))
        tk.Label(
            panel,
            text=f"Ya utilizaste tus {LIMITE_DIARIO_HORAS} horas de juego de hoy.\n"
                 "El tiempo disponible se reiniciará a medianoche.",
            bg=CARD, fg=MUTED, justify="center",
            font=("Segoe UI", 10)
        ).pack()
        self._make_button(
            panel, "Volver al menú", self._close_limit_dialog, primary=True
        ).pack(pady=(20, 0))

    def _close_limit_dialog(self):
        self._close_modal(self.limit_window)
        self.limit_window = None

    @staticmethod
    def _close_modal(window):
        try:
            if window is not None and window.winfo_exists():
                window.grab_release()
                window.destroy()
        except tk.TclError:
            pass

    # --------------------------------------------------------
    # Actualización visual
    # --------------------------------------------------------

    def refresh_ui(self):
        used = min(self.daily_seconds, LIMITE_DIARIO_SEGUNDOS)
        remaining = self.remaining_seconds()

        if hasattr(self, "sidebar_time_var"):
            self.sidebar_time_var.set(self.format_time(used))
            self.sidebar_remaining_var.set(
                f"{self.format_hours_minutes(remaining)} disponibles"
            )

        if self.current_page == "play" and hasattr(self, "today_stat_var"):
            self.today_stat_var.set(self.format_time(used))
            self.remaining_stat_var.set(self.format_hours_minutes(remaining))
            self.progress.configure(maximum=LIMITE_DIARIO_SEGUNDOS, value=used)
            percent = int((used / LIMITE_DIARIO_SEGUNDOS) * 100)
            self.progress_percent_var.set(f"{percent}%")
            self._draw_timer_circle()

            if self.running:
                self.session_status_var.set(
                    f"Sesión en curso · {self.format_time(self.session_seconds)}"
                )
                self.end_button.configure(state="normal")
            else:
                self.end_button.configure(state="disabled")
                if remaining <= 0:
                    self.session_status_var.set("Limite diario alcanzado")
                elif self.session_seconds == 0:
                    self.session_status_var.set("Listo para comenzar")

    def on_close(self):
        # se registra el tiempo para guardar en un archivito
        if self.running and self.last_tick is not None:
            now = time.monotonic()
            delta_real = max(0.0, now - self.last_tick)
            self._rollover_if_needed()
            next_hour_mark = (int(self.session_seconds // 3600) + 1) * 3600
            delta = min(
                delta_real,
                max(0.0, next_hour_mark - self.session_seconds),
                self.remaining_seconds(),
            )
            self.daily_seconds += delta
            self.daily_seconds = min(self.daily_seconds, LIMITE_DIARIO_SEGUNDOS)

        self.running = False
        self.last_tick = None
        self._save_data()
        self.destroy()


if __name__ == "__main__":
    app = Proyecto_almanaque()
    app.mainloop()
