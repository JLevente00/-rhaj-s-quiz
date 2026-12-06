from dataclasses import dataclass, field
from math import hypot
import random
import tkinter as tk
from tkinter import ttk


@dataclass(frozen=True)
class Question:
    part: str
    prompt: str
    correct_answer: str
    wrong_answers: tuple[str, str, str]
    category: str = "Tudáspróba"
    explanation: str = ""

    @property
    def answers(self):
        return (self.correct_answer, *self.wrong_answers)

    @property
    def ready(self):
        answers = [answer.strip().casefold() for answer in self.answers]
        return bool(self.prompt.strip() and all(answers) and len(set(answers)) == 4)



# A játék indításkor megkeveri a válaszokat, így a helyes válasz helye változhat.
QUESTIONS = (
    # 1. kérdés
    Question(
        part="Orrkúp",
        prompt="Teszt 1",  # A kérdés szövege
        correct_answer="Helyes",  # Helyes válasz
        wrong_answers=(
            "Helytelen 1",  # 1. helytelen válasz
            "Helytelen 2",  # 2. helytelen válasz
            "Helytelen 3",  # 3. helytelen válasz
        ),
    ),
    # 2. kérdés
    Question(
        part="Pilótafülke",
        prompt="Teszt 2",  # A kérdés szövege
        correct_answer="Helyes",  # Helyes válasz
        wrong_answers=(
            "Helytelen 1",  # 1. helytelen válasz
            "Helytelen 2",  # 2. helytelen válasz
            "Helytelen 3",  # 3. helytelen válasz
        ),
    ),
    # 3. kérdés
    Question(
        part="Ablak",
        prompt="Teszt 3",  # A kérdés szövege
        correct_answer="Helyes",  # Helyes válasz
        wrong_answers=(
            "Helytelen 1",  # 1. helytelen válasz
            "Helytelen 2",  # 2. helytelen válasz
            "Helytelen 3",  # 3. helytelen válasz
        ),
    ),
    # 4. kérdés
    Question(
        part="Törzspanelek",
        prompt="Teszt 4",  # A kérdés szövege
        correct_answer="Helyes",  # Helyes válasz
        wrong_answers=(
            "Helytelen 1",  # 1. helytelen válasz
            "Helytelen 2",  # 2. helytelen válasz
            "Helytelen 3",  # 3. helytelen válasz
        ),
    ),
    # 5. kérdés
    Question(
        part="Raktér",
        prompt="Teszt 5",  # A kérdés szövege
        correct_answer="Helyes",  # Helyes válasz
        wrong_answers=(
            "Helytelen 1",  # 1. helytelen válasz
            "Helytelen 2",  # 2. helytelen válasz
            "Helytelen 3",  # 3. helytelen válasz
        ),
    ),
    # 6. kérdés
    Question(
        part="Bal stabilizátor",
        prompt="Teszt 6",  # A kérdés szövege
        correct_answer="Helyes",  # Helyes válasz
        wrong_answers=(
            "Helytelen 1",  # 1. helytelen válasz
            "Helytelen 2",  # 2. helytelen válasz
            "Helytelen 3",  # 3. helytelen válasz
        ),
    ),
    # 7. kérdés
    Question(
        part="Jobb stabilizátor",
        prompt="Teszt 7",  # A kérdés szövege
        correct_answer="Helyes",  # Helyes válasz
        wrong_answers=(
            "Helytelen 1",  # 1. helytelen válasz
            "Helytelen 2",  # 2. helytelen válasz
            "Helytelen 3",  # 3. helytelen válasz
        ),
    ),
    # 8. kérdés
    Question(
        part="Üzemanyagtartály",
        prompt="Teszt 8",  # A kérdés szövege
        correct_answer="Helyes",  # Helyes válasz
        wrong_answers=(
            "Helytelen 1",  # 1. helytelen válasz
            "Helytelen 2",  # 2. helytelen válasz
            "Helytelen 3",  # 3. helytelen válasz
        ),
    ),
    # 9. kérdés
    Question(
        part="Oxigéntartály",
        prompt="Teszt 9",  # A kérdés szövege
        correct_answer="Helyes",  # Helyes válasz
        wrong_answers=(
            "Helytelen 1",  # 1. helytelen válasz
            "Helytelen 2",  # 2. helytelen válasz
            "Helytelen 3",  # 3. helytelen válasz
        ),
    ),
    # 10. kérdés
    Question(
        part="Bal napelem",
        prompt="Teszt 10",  # A kérdés szövege
        correct_answer="Helyes",  # Helyes válasz
        wrong_answers=(
            "Helytelen 1",  # 1. helytelen válasz
            "Helytelen 2",  # 2. helytelen válasz
            "Helytelen 3",  # 3. helytelen válasz
        ),
    ),
    # 11. kérdés
    Question(
        part="Jobb napelem",
        prompt="Teszt 11",  # A kérdés szövege
        correct_answer="Helyes",  # Helyes válasz
        wrong_answers=(
            "Helytelen 1",  # 1. helytelen válasz
            "Helytelen 2",  # 2. helytelen válasz
            "Helytelen 3",  # 3. helytelen válasz
        ),
    ),
    # 12. kérdés
    Question(
        part="Rádióantenna",
        prompt="Teszt 12",  # A kérdés szövege
        correct_answer="Helyes",  # Helyes válasz
        wrong_answers=(
            "Helytelen 1",  # 1. helytelen válasz
            "Helytelen 2",  # 2. helytelen válasz
            "Helytelen 3",  # 3. helytelen válasz
        ),
    ),
    # 13. kérdés
    Question(
        part="Hajtómű",
        prompt="Teszt 13",  # A kérdés szövege
        correct_answer="Helyes",  # Helyes válasz
        wrong_answers=(
            "Helytelen 1",  # 1. helytelen válasz
            "Helytelen 2",  # 2. helytelen válasz
            "Helytelen 3",  # 3. helytelen válasz
        ),
    ),
    # 14. kérdés
    Question(
        part="Fúvóka",
        prompt="Teszt 14",  # A kérdés szövege
        correct_answer="Helyes",  # Helyes válasz
        wrong_answers=(
            "Helytelen 1",  # 1. helytelen válasz
            "Helytelen 2",  # 2. helytelen válasz
            "Helytelen 3",  # 3. helytelen válasz
        ),
    ),
    # 15. kérdés
    Question(
        part="Vezérlőegység",
        prompt="Teszt 15",  # A kérdés szövege
        correct_answer="Helyes",  # Helyes válasz
        wrong_answers=(
            "Helytelen 1",  # 1. helytelen válasz
            "Helytelen 2",  # 2. helytelen válasz
            "Helytelen 3",  # 3. helytelen válasz
        ),
    ),
)
TOTAL = len(QUESTIONS)
LETTERS = "ABCD"


@dataclass
class Mission:
    index: int = 0
    results: list[bool] = field(default_factory=list)
    eliminated: set[int] = field(default_factory=set)
    half_available: bool = True
    answer_orders: tuple[tuple[str, ...], ...] = field(
        init=False,
        default_factory=lambda: tuple(tuple(random.sample(q.answers, 4)) for q in QUESTIONS),
    )

    @property
    def question(self):
        return QUESTIONS[self.index]

    @property
    def choices(self):
        return self.answer_orders[self.index]

    @property
    def correct_index(self):
        return self.choices.index(self.question.correct_answer)

    @property
    def finished(self):
        return self.index == TOTAL

    @property
    def answered(self):
        return not self.finished and len(self.results) > self.index

    @property
    def score(self):
        return sum(self.results)

    @property
    def assembled(self):
        return self.finished and self.score == TOTAL

    def submit(self, choice):
        if self.finished or self.answered or choice not in range(4) or choice in self.eliminated:
            raise ValueError("Ez a válasz most nem választható.")
        correct = choice == self.correct_index
        self.results.append(correct)
        return correct

    def use_half(self):
        if self.finished or self.answered or not self.half_available:
            return
        wrong = [index for index in range(4) if index != self.correct_index]
        self.eliminated.update(random.sample(wrong, 2))
        self.half_available = False

    def advance(self):
        if self.answered:
            self.index += 1
            self.eliminated.clear()


# Catppuccin Mocha
BG = "#11111b"       # Crust
INSET = "#181825"    # Mantle
PANEL = "#1e1e2e"    # Base
TILE = "#313244"     # Surface 0
BORDER = "#45475a"   # Surface 1
HOVER = "#585b70"    # Surface 2
OFF = "#9399b2"      # Overlay 2
MUTED = "#bac2de"    # Subtext 1
TEXT = "#cdd6f4"
ACCENT = "#cba6f7"   # Mauve
LAVENDER = "#b4befe"
GREEN = "#a6e3a1"
RED = "#f38ba8"
SELECTED_BG = "#3e3050"
CORRECT_BG = "#2c3e3a"
WRONG_BG = "#432d41"
FONT = "Segoe UI"
MONO = "Consolas"

STAR_POINTS = (
    (25, 30), (39, 67), (24, 136), (53, 191), (33, 224), (66, 104),
    (81, 53), (87, 220), (102, 27), (105, 78), (124, 191), (117, 234),
    (213, 38), (241, 53), (265, 26), (270, 75), (290, 119), (263, 211),
    (255, 224), (293, 45), (287, 189), (239, 177), (74, 171), (51, 42),
)


class MochaTheme:
    def __init__(self, root):
        self.root = root
        self.style = ttk.Style(root)
        self.style.theme_use("clam")
        self.style.configure("TButton", font=(FONT, 10, "bold"), padding=(13, 8))
        self.images = {}

        self.surface("Card.TFrame", PANEL, BG, radius=16, border=BORDER)
        self.surface("Inset.TFrame", INSET, PANEL, radius=10, border=TILE)
        self.surface("Mark.TFrame", TILE, BG, radius=12, border=BORDER)
        self.badge("Count.TLabel", SELECTED_BG, ACCENT, radius=7)
        self.badge("Part.TLabel", TILE, MUTED)
        self.badge("Owned.Part.TLabel", CORRECT_BG, GREEN)
        self.badge("Missing.Part.TLabel", WRONG_BG, RED)

        self.button("Primary.TButton", ACCENT, BG, hover=LAVENDER, disabled=TILE)
        self.button("Secondary.TButton", TILE, TEXT, hover=BORDER, disabled=INSET)
        self.button("Answer.TButton", TILE, TEXT, hover=BORDER)
        self.button("Selected.Answer.TButton", SELECTED_BG, ACCENT, hover=SELECTED_BG, border=ACCENT)
        self.button("Correct.Answer.TButton", CORRECT_BG, GREEN, border=GREEN)
        self.button("Wrong.Answer.TButton", WRONG_BG, RED, border=RED)
        self.button("Eliminated.Answer.TButton", INSET, OFF, border=TILE)
        self.style.configure("Answer.TButton", font=(FONT, 12), anchor="w", justify="left")

    def swatch(self, fill, outside, radius, border):
        key = (fill, outside, radius, border)
        if key in self.images:
            return self.images[key]
        # Ttk tiles the middle of the image. A larger tile avoids thousands
        # of small bitmap draws on Windows when a panel fills the screen.
        size = 2 * radius + 128
        colors = [
            tuple(channel // 257 for channel in self.root.winfo_rgb(color))
            for color in (fill, border, outside)
        ]
        rows = []
        for y in range(radius):
            row = []
            for x in range(radius):
                edge = radius + 0.5 - hypot(radius - x - 0.5, radius - y - 0.5)
                outer = max(0, min(1, edge))
                inner = max(0, min(1, edge - 1))
                rgb = [
                    round(a * inner + b * (outer - inner) + c * (1 - outer))
                    for a, b, c in zip(*colors)
                ]
                row.append("#%02x%02x%02x" % tuple(rgb))
            rows.append(row)
        image = tk.PhotoImage(master=self.root, width=size, height=size)
        image.put(border, to=(0, 0, size, size))
        image.put(fill, to=(1, 1, size - 1, size - 1))
        far_edge = size - radius
        for x, y, corner in (
            (0, 0, rows),
            (far_edge, 0, [row[::-1] for row in rows]),
            (0, far_edge, rows[::-1]),
            (far_edge, far_edge, [row[::-1] for row in rows[::-1]]),
        ):
            image.put(" ".join("{" + " ".join(row) + "}" for row in corner), to=(x, y))
        self.images[key] = image
        return image

    def surface(self, name, fill, outside, *, radius, border=None, children=None, states=()):
        element = name + ".round"
        image = self.swatch(fill, outside, radius, border or fill)
        self.style.element_create(
            element, "image", image, *states, border=radius, padding=0, sticky="nsew",
            width=2 * radius + 3, height=2 * radius + 3,
        )
        layout = {"sticky": "nsew"}
        if children:
            layout["children"] = children
        self.style.layout(name, [(element, layout)])

    def badge(self, name, fill, foreground, *, radius=6):
        self.surface(name, fill, PANEL, radius=radius, children=[
            ("Label.padding", {"sticky": "nsew", "children": [("Label.label", {"sticky": "nsew"})]}),
        ])
        self.style.configure(name, foreground=foreground)

    def button(self, name, fill, foreground, *, hover=None, border=None, disabled=None):
        radius = 9
        states = []
        if disabled:
            states.append(("disabled", self.swatch(disabled, PANEL, radius, BORDER)))
        if hover:
            states.extend((
                ("active", "focus", self.swatch(hover, PANEL, radius, TEXT)),
                ("focus", self.swatch(fill, PANEL, radius, TEXT)),
                ("active", self.swatch(hover, PANEL, radius, border or HOVER)),
            ))
        self.surface(
            name, fill, PANEL, radius=radius, border=border or fill, states=states,
            children=[("Button.padding", {"sticky": "nsew", "children": [
                ("Button.label", {"sticky": "nsew"}),
            ]})],
        )
        self.style.configure(name, foreground=foreground)
        self.style.map(name, foreground=[("disabled", OFF if disabled else foreground)])


class ShipBlueprint(tk.Canvas):
    def __init__(self, parent):
        super().__init__(parent, bg=INSET, width=286, height=156, highlightthickness=0)
        self.results = []
        self.ready = False
        self.bind("<Configure>", self.draw)

    def update_ship(self, mission):
        self.results = mission.results
        self.ready = mission.assembled
        self.draw()

    def draw(self, event=None):
        width, height = self.winfo_width(), self.winfo_height()
        if width < 2 or height < 2:
            return
        self.delete("all")
        scale = min(width / 320, height / 244)
        offset_x, offset_y = (width - 320 * scale) / 2, (height - 244 * scale) / 2

        def transformed(points):
            return [
                (offset_x if index % 2 == 0 else offset_y) + point * scale
                for index, point in enumerate(points)
            ]

        def line(points, color, size=1, **options):
            self.create_line(*transformed(points), fill=color, width=size * scale, **options)

        def polygon(part, *points):
            owned = part < len(self.results) and self.results[part]
            self.create_polygon(
                *transformed(points), fill=SELECTED_BG if owned else PANEL,
                outline=LAVENDER if owned else HOVER, width=1.5 * scale,
                joinstyle=tk.ROUND,
            )

        def oval(part, *points):
            owned = part < len(self.results) and self.results[part]
            self.create_oval(
                *transformed(points), fill=SELECTED_BG if owned else PANEL,
                outline=LAVENDER if owned else HOVER, width=1.5 * scale,
            )

        for x in range(16, 320, 24):
            line((x, 12, x, 232), PANEL)
        for y in range(16, 244, 24):
            line((12, y, 308, y), PANEL)
        for index, (x, y) in enumerate(STAR_POINTS):
            radius = 1.4 if index % 5 == 0 else 0.7
            self.create_oval(
                *transformed((x - radius, y - radius, x + radius, y + radius)),
                fill=OFF if index % 5 == 0 else HOVER, outline="",
            )
        self.create_oval(
            *transformed((73, 39, 247, 213)),
            outline=LAVENDER if self.ready else BORDER, dash=(3, 5),
        )
        line((160, 12, 160, 233), BORDER, dash=(3, 6))

        if self.ready:
            self.create_polygon(
                *transformed((149, 207, 160, 238, 171, 207, 160, 218)),
                fill=ACCENT, outline=ACCENT,
            )
        polygon(5, 135, 125, 101, 154, 91, 187, 135, 170)
        polygon(6, 185, 125, 219, 154, 229, 187, 185, 170)
        polygon(9, 130, 113, 120, 110, 117, 97, 61, 97, 61, 119, 130, 119)
        polygon(10, 190, 113, 200, 110, 203, 97, 259, 97, 259, 119, 190, 119)
        for x in (74, 88, 102, 218, 232, 246):
            line((x, 98, x, 118), BORDER)
        line((62, 108, 117, 108), BORDER)
        line((203, 108, 258, 108), BORDER)
        polygon(3, 131, 77, 189, 77, 189, 165, 179, 183, 141, 183, 131, 165)
        polygon(12, 140, 180, 180, 180, 176, 195, 144, 195)
        polygon(13, 146, 195, 174, 195, 179, 208, 141, 208)
        polygon(1, 142, 49, 178, 49, 189, 77, 131, 77)
        polygon(0, 142, 49, 160, 23, 178, 49)
        oval(2, 152, 55, 168, 71)
        polygon(4, 142, 91, 178, 91, 178, 121, 142, 121)
        polygon(7, 139, 128, 155, 128, 155, 161, 139, 161)
        polygon(8, 165, 128, 181, 128, 181, 161, 165, 161)
        polygon(14, 150, 165, 170, 165, 170, 175, 150, 175)
        polygon(11, 189, 81, 205, 69, 201, 60, 218, 64, 210, 78, 189, 87)


class AstronautIllustration(tk.Canvas):
    def __init__(self, parent):
        super().__init__(parent, bg=PANEL, highlightthickness=0, takefocus=False)
        self.drawn_size = None
        self.bind("<Configure>", self.draw)

    def draw(self, event):
        size = (event.width, event.height)
        if size == self.drawn_size:
            return
        self.drawn_size = size
        self.delete("all")
        scale = min(event.width / 224, event.height / 228)
        if scale < 0.18:
            return
        offset_x = (event.width - 224 * scale) / 2
        offset_y = (event.height - 228 * scale) * 0.32

        def coords(points):
            return [
                value * scale + (offset_x if index % 2 == 0 else offset_y)
                for index, value in enumerate(points)
            ]

        def oval(points, fill="", outline="", weight=1):
            self.create_oval(*coords(points), fill=fill, outline=outline, width=weight * scale)

        def shape(points, fill, outline=LAVENDER, smooth=True):
            self.create_polygon(
                *coords(points), fill=fill, outline=outline, width=1.35 * scale,
                smooth=smooth, joinstyle=tk.ROUND,
            )

        def line(points, color, weight=1.5, smooth=False):
            self.create_line(
                *coords(points), fill=color, width=weight * scale,
                smooth=smooth, capstyle=tk.ROUND, joinstyle=tk.ROUND,
            )

        oval((27, 24, 197, 194), outline=TILE)
        oval((40, 37, 184, 181), outline=TILE)
        line((20, 155, 26, 181, 139, 158, 195, 122, 191, 107), BORDER, weight=1, smooth=True)
        for x, y, radius, color in (
            (34, 49, 5, LAVENDER), (188, 49, 6, ACCENT), (199, 157, 4, LAVENDER),
            (34, 102, 2, OFF), (61, 30, 2, BORDER), (158, 25, 2, OFF),
            (174, 178, 2, OFF), (43, 182, 2, ACCENT), (107, 209, 2, BORDER),
        ):
            if radius > 2:
                shape((x, y - radius, x + 1, y - 1, x + radius, y, x + 1, y + 1,
                       x, y + radius, x - 1, y + 1, x - radius, y, x - 1, y - 1),
                      color, outline="", smooth=False)
            else:
                oval((x - radius, y - radius, x + radius, y + radius), fill=color)

        # Backpack and limbs sit behind the chest and helmet.
        shape((78, 93, 66, 94, 65, 107, 59, 130, 69, 149, 95, 144, 99, 114), BORDER)
        shape((93, 141, 118, 148, 106, 170, 95, 183, 91, 196, 74, 190, 80, 175, 85, 154), MUTED)
        shape((112, 146, 136, 140, 144, 159, 143, 180, 153, 193, 139, 205, 127, 188, 121, 171), TEXT)
        shape((77, 185, 91, 192, 89, 205, 72, 207, 63, 202, 68, 194), ACCENT)
        shape((136, 197, 149, 190, 157, 199, 160, 207, 150, 214, 141, 210), ACCENT)
        line((81, 174, 87, 176, 97, 180), HOVER)
        line((126, 181, 134, 179, 143, 177), HOVER)
        line((68, 201, 77, 203, 86, 201), HOVER)
        line((145, 209, 152, 208, 157, 204), HOVER)

        shape((87, 98, 70, 99, 63, 111, 63, 124, 51, 135, 57, 150, 68, 145,
               79, 133, 86, 117, 101, 111), MUTED)
        shape((56, 134, 49, 135, 38, 142, 41, 154, 49, 157, 63, 146), ACCENT)
        line((61, 132, 65, 137, 68, 140), HOVER)
        shape((128, 104, 139, 98, 150, 109, 151, 110, 160, 100, 169, 91, 181, 103,
               167, 120, 151, 132, 140, 129, 128, 120), TEXT)
        shape((166, 97, 163, 90, 163, 83, 169, 86, 174, 75, 181, 76,
               185, 82, 184, 93, 178, 104), ACCENT)
        line((161, 104, 167, 110, 170, 113), HOVER)

        shape((94, 92, 130, 93, 142, 111, 138, 128, 142, 149, 121, 163,
               98, 157, 80, 144, 83, 119, 81, 107), TEXT)
        shape((132, 111, 139, 111, 137, 131, 140, 147, 124, 157, 124, 137), MUTED, outline="")
        line((84, 137, 105, 145, 123, 146, 138, 139), HOVER, smooth=True)
        shape((96, 114, 118, 116, 121, 128, 118, 134, 97, 132, 93, 123), TILE)
        oval((98, 120, 103, 125), fill=GREEN)
        oval((106, 121, 111, 126), fill=ACCENT)
        line((108, 147, 121, 147), ACCENT, weight=3)

        oval((89, 86, 136, 104), fill=MUTED, outline=LAVENDER)
        oval((75, 29, 152, 98), fill=TEXT, outline=LAVENDER, weight=1.6)
        oval((82, 36, 147, 89), fill=INSET, outline=HOVER, weight=1.3)
        shape((87, 65, 102, 72, 122, 77, 142, 71, 138, 82, 122, 87, 106, 85, 91, 76),
              SELECTED_BG, outline="")
        line((92, 56, 97, 49, 105, 45, 114, 44), LAVENDER, weight=2.6, smooth=True)
        line((119, 44, 125, 45), ACCENT, weight=2.2)
        oval((127, 70, 131, 74), fill=ACCENT)


class SpaceQuiz:
    def __init__(self, root):
        self.root = root
        self.mission = Mission()
        self.selected = None
        self.answer_layout = None

        root.title("Űrküldetés – Fizika- és űrkvíz")
        root.configure(bg=BG)
        root.geometry("1120x744")
        root.minsize(890, 650)
        root.option_add("*Font", (FONT, 10))
        self.theme = MochaTheme(root)
        shell = tk.Frame(root, bg=BG)
        shell.pack(fill="both", expand=True, padx=24, pady=18)
        self.build_header(shell)

        content = tk.Frame(shell, bg=BG)
        content.pack(fill="both", expand=True, pady=(16, 0))
        content.grid_columnconfigure(0, weight=1)
        content.grid_columnconfigure(1, minsize=322)
        content.grid_rowconfigure(0, weight=1)
        left = self.panel(content)
        left.grid(row=0, column=0, sticky="nsew", padx=(0, 16))
        right = self.panel(content)
        right.grid(row=0, column=1, sticky="nsew")
        self.build_quiz(left)
        self.build_result(left)
        self.build_hangar(right)
        incomplete = [str(i) for i, question in enumerate(QUESTIONS, 1) if not question.ready]
        if incomplete:
            self.show_setup(incomplete)
        else:
            root.bind("<KeyPress>", self.handle_key)
            self.show_question()

    @staticmethod
    def panel(parent):
        return ttk.Frame(parent, style="Card.TFrame", padding=6)

    @staticmethod
    def label(parent, text="", *, size=10, color=TEXT, bg=PANEL, bold=False, **options):
        return tk.Label(
            parent, text=text, fg=color, bg=bg,
            font=(FONT, size, "bold" if bold else "normal"),
            **options,
        )

    @staticmethod
    def button(parent, text, command, *, primary=False):
        return ttk.Button(
            parent, text=text, command=command, cursor="hand2",
            style="Primary.TButton" if primary else "Secondary.TButton",
        )

    def build_header(self, parent):
        header = tk.Frame(parent, bg=BG)
        header.pack(fill="x")
        mark_frame = ttk.Frame(header, style="Mark.TFrame", padding=6)
        mark_frame.pack(side="left", padx=(0, 12))
        mark = tk.Canvas(mark_frame, width=36, height=36, bg=TILE, highlightthickness=0)
        mark.pack()
        mark.create_oval(4, 9, 32, 26, outline=LAVENDER, width=1)
        mark.create_polygon(18, 2, 24, 19, 18, 30, 12, 19, fill=ACCENT, outline=ACCENT)
        mark.create_oval(16, 15, 20, 19, fill=TILE, outline="")

        title = tk.Frame(header, bg=BG)
        title.pack(side="left")
        self.label(title, "Űrküldetés", size=22, bg=BG, bold=True).pack(anchor="w")
        self.label(title, "Fizika- és űrkvíz", color=MUTED, bg=BG).pack(anchor="w")

        progress = tk.Frame(header, bg=BG)
        progress.pack(side="right", pady=(1, 0))
        self.progress_label = self.label(progress, color=MUTED, bg=BG, size=10, bold=True)
        self.progress_label.pack(anchor="e", pady=(0, 6))
        self.progress = tk.Canvas(progress, width=218, height=8, bg=BG, highlightthickness=0)
        self.progress.pack(anchor="e")
        self.progress.bind("<Configure>", self.draw_progress)

    def build_quiz(self, parent):
        self.quiz = tk.Frame(parent, bg=PANEL, padx=17, pady=11)
        self.quiz.pack(fill="both", expand=True)
        self.category = self.label(self.quiz, size=10, color=ACCENT, bold=True)
        self.category.pack(anchor="w")
        question_area = tk.Frame(self.quiz, bg=PANEL)
        question_area.pack(fill="both", expand=True, pady=(5, 9))
        self.prompt = self.label(question_area, size=20, bold=True, justify="left", anchor="w")
        self.prompt.pack(fill="both", expand=True)
        self.astronaut = AstronautIllustration(question_area)
        self.quiz.bind("<Configure>", self.resize_quiz_text)

        options = tk.Frame(self.quiz, bg=PANEL)
        options.pack(fill="x")
        self.choices = []
        for index in range(4):
            choice = ttk.Button(
                options, style="Answer.TButton", command=lambda i=index: self.select(i), cursor="hand2",
            )
            choice.pack(fill="x", pady=3)
            self.choices.append(choice)

        feedback = ttk.Frame(self.quiz, style="Inset.TFrame", padding=(12, 7))
        feedback.pack(fill="x", pady=(8, 0))
        self.feedback_title = self.label(feedback, bg=INSET, bold=True, anchor="w")
        self.feedback_title.pack(fill="x")
        self.feedback_text = self.label(
            feedback, bg=INSET, color=MUTED, justify="left", anchor="w",
        )
        self.feedback_text.pack(fill="x")

        controls = tk.Frame(self.quiz, bg=PANEL)
        controls.pack(fill="x", pady=(11, 0))
        self.half_button = self.button(controls, "50:50  Felezés", self.use_half)
        self.half_button.pack(side="left")
        self.action = self.button(controls, "Válasz rögzítése", self.primary_action, primary=True)
        self.action.pack(side="right")

    def build_hangar(self, parent):
        hangar = tk.Frame(parent, bg=PANEL, padx=12, pady=10)
        hangar.pack(fill="both", expand=True)
        top = tk.Frame(hangar, bg=PANEL)
        top.pack(fill="x")
        self.label(top, "Űrhajóhangár", size=16, bold=True).pack(side="left")
        self.part_total = ttk.Label(
            top, style="Count.TLabel", font=(MONO, 11, "bold"), padding=(8, 3),
        )
        self.part_total.pack(side="right")
        self.label(hangar, "Minden jó válaszért jár egy alkatrész.", color=MUTED).pack(
            anchor="w", pady=(3, 9),
        )
        blueprint = ttk.Frame(hangar, style="Inset.TFrame", padding=5)
        blueprint.pack(fill="both", expand=True)
        self.ship = ShipBlueprint(blueprint)
        self.ship.pack(fill="both", expand=True)

        self.label(hangar, "Alkatrészlista", size=11, bold=True).pack(anchor="w", pady=(10, 4))
        inventory = tk.Frame(hangar, bg=PANEL)
        inventory.pack(fill="x")
        inventory.grid_columnconfigure((0, 1), weight=1, uniform="part")
        self.parts = []
        for index, question in enumerate(QUESTIONS):
            row, column = divmod(index, 2)
            part = ttk.Label(
                inventory, style="Part.TLabel", font=(FONT, 9), anchor="w", padding=(7, 1),
            )
            part.grid(row=row, column=column, sticky="ew", padx=(0, 4) if column == 0 else (4, 0), pady=2)
            self.parts.append((part, question.part))

    def build_result(self, parent):
        self.result = tk.Frame(parent, bg=PANEL, padx=23, pady=19)
        center = tk.Frame(self.result, bg=PANEL)
        center.place(relx=0.5, rely=0.48, anchor="center", relwidth=1)
        self.result_status = self.label(center, size=11, color=ACCENT, bold=True)
        self.result_status.pack(pady=(0, 10))
        self.result_title = self.label(center, size=27, bold=True, justify="center")
        self.result_title.pack(fill="x")
        self.result_detail = self.label(center, size=12, color=MUTED, justify="center")
        self.result_detail.pack(fill="x", pady=(12, 20))
        self.restart_button = self.button(center, "Új küldetés", self.restart, primary=True)
        self.restart_button.pack()
        center.bind("<Configure>", self.resize_result_text)

    def resize_result_text(self, event):
        self.result_title.configure(wraplength=max(1, event.width - 18))
        self.result_detail.configure(wraplength=max(1, event.width - 24))

    def resize_quiz_text(self, event):
        inner_width = max(1, event.width - 2 * int(self.quiz["padx"]))
        compact = inner_width < 520 or event.height < 550
        art_width = min(224, inner_width // 3, max(1, inner_width - 366))
        art_space = art_width + 12
        self.astronaut.place(relx=1, rely=0, anchor="ne", width=art_width, relheight=1)
        self.prompt.pack_configure(padx=(0, art_space))
        self.prompt.configure(
            wraplength=max(1, inner_width - art_space), font=(FONT, 17 if compact else 20, "bold"),
        )
        self.feedback_text.configure(wraplength=max(1, inner_width - 24))
        answer_layout = (max(1, inner_width - 34), (13, 6 if compact else 8))
        if answer_layout != self.answer_layout:
            self.answer_layout = answer_layout
            wraplength, padding = answer_layout
            self.theme.style.configure("Answer.TButton", wraplength=wraplength, padding=padding)

    def draw_progress(self, event=None):
        self.progress.delete("all")
        for index in range(TOTAL):
            if index < len(self.mission.results):
                color = GREEN if self.mission.results[index] else RED
            else:
                color = ACCENT if index == self.mission.index else BORDER
            self.progress.create_line(
                15 * index + 4, 4, 15 * index + 6, 4, fill=color, width=6, capstyle=tk.ROUND,
            )

    def refresh_hangar(self):
        self.part_total.configure(text=f"{self.mission.score:02d}/{TOTAL}")
        for index, (label, name) in enumerate(self.parts):
            if index >= len(self.mission.results):
                symbol, style = "○", "Part.TLabel"
            elif self.mission.results[index]:
                symbol, style = "✓", "Owned.Part.TLabel"
            else:
                symbol, style = "×", "Missing.Part.TLabel"
            label.configure(text=f"{symbol}  {name}", style=style)
        self.ship.update_ship(self.mission)

    def show_question(self):
        self.selected = None
        question = self.mission.question
        self.progress_label.configure(text=f"{self.mission.index + 1:02d}. kérdés / {TOTAL}")
        self.category.configure(text=question.category.upper())
        self.prompt.configure(text=question.prompt)
        self.feedback_title.configure(text=f"Tét: {question.part}", fg=ACCENT)
        self.feedback_text.configure(
            text="A teljes űrhajóhoz mind a 15 alkatrész kell."
            if self.mission.index == 0 else "Válassz egy lehetőséget, majd rögzítsd a választ.",
        )
        self.action.configure(text="Válasz rögzítése")
        self.update_choices()
        self.refresh_hangar()
        self.draw_progress()
        self.choices[0].focus_set()

    def update_choices(self):
        correct_index = self.mission.correct_index
        for index, (button, answer) in enumerate(zip(self.choices, self.mission.choices)):
            text = f"{LETTERS[index]}   {answer}"
            style = "Answer.TButton"
            if index in self.mission.eliminated:
                text, style = f"{LETTERS[index]}   —", "Eliminated.Answer.TButton"
            elif self.mission.answered and index == correct_index:
                style = "Correct.Answer.TButton"
            elif self.mission.answered and index == self.selected:
                style = "Wrong.Answer.TButton"
            elif index == self.selected:
                style = "Selected.Answer.TButton"
            disabled = self.mission.answered or index in self.mission.eliminated
            button.configure(
                text=text, style=style,
                state="disabled" if disabled else "normal", takefocus=not disabled,
            )
        half_available = self.mission.half_available and not self.mission.answered
        self.half_button.configure(
            text="50:50  Felezés" if self.mission.half_available else "50:50  Felhasználva",
            state="normal" if half_available else "disabled", takefocus=half_available,
        )
        actionable = self.selected is not None
        self.action.configure(
            state="normal" if actionable else "disabled", takefocus=actionable,
        )

    def select(self, index):
        if self.mission.finished or self.mission.answered or index in self.mission.eliminated:
            return
        self.selected = index
        self.update_choices()

    def use_half(self):
        self.mission.use_half()
        if self.selected in self.mission.eliminated:
            self.selected = None
        self.update_choices()

    def primary_action(self):
        if self.mission.finished:
            self.restart()
        elif self.mission.answered:
            self.mission.advance()
            if self.mission.finished:
                self.show_result()
            else:
                self.show_question()
        elif self.selected is not None:
            self.submit()

    def submit(self):
        correct = self.mission.submit(self.selected)
        question = self.mission.question
        correct_letter = LETTERS[self.mission.correct_index]
        explanation = f"Helyes válasz: {correct_letter}. {question.correct_answer}"
        if question.explanation:
            explanation = f"{explanation}\n{question.explanation}"
        if correct:
            self.feedback_title.configure(text=f"Megszerezted: {question.part}", fg=GREEN)
        else:
            self.feedback_title.configure(text=f"Kimaradt: {question.part}", fg=RED)
        self.feedback_text.configure(text=explanation)
        self.action.configure(
            text="Eredmény megtekintése" if self.mission.index == TOTAL - 1 else "Következő kérdés",
        )
        self.update_choices()
        self.refresh_hangar()
        self.draw_progress()
        self.action.focus_set()

    def show_setup(self, incomplete):
        self.quiz.pack_forget()
        self.progress_label.configure(text=f"{TOTAL - len(incomplete)} / {TOTAL} kérdés kész")
        self.result_status.configure(text="A KVÍZ ELŐKÉSZÍTÉSE")
        self.result_title.configure(text="Töltsd ki a kérdéseket")
        self.result_detail.configure(
            text="Írd be a kérdéseket az urkviz.py számozott blokkjaiba. "
                 "Mindegyikhez egy helyes és három helytelen válasz kell. "
                 "Mind a négy válasz legyen különböző.\n\n"
                 f"Kitöltendő blokkok: {', '.join(incomplete)}",
        )
        self.restart_button.configure(text="Bezárás", command=self.root.destroy)
        self.result.pack(fill="both", expand=True)
        self.refresh_hangar()
        self.restart_button.focus_set()

    def show_result(self):
        self.quiz.pack_forget()
        self.progress_label.configure(text=f"{TOTAL} / {TOTAL} kérdés megválaszolva")
        score = self.mission.score
        if self.mission.assembled:
            self.result_status.configure(text="INDULÁSRA KÉSZ", fg=GREEN)
            self.result_title.configure(text="Az űrhajó elkészült!")
            self.result_detail.configure(text=f"Mind a {TOTAL} alkatrészt megszerezted. Indulhat a küldetés!")
        else:
            self.result_status.configure(text="AZ ÖSSZESZERELÉS FÉLBEMARADT", fg=RED)
            self.result_title.configure(text="Az űrhajó hiányos")
            self.result_detail.configure(
                text=f"{score} alkatrészt szereztél meg a {TOTAL}-ből. "
                     f"Az induláshoz még {TOTAL - score} alkatrész hiányzik.",
            )
        self.result.pack(fill="both", expand=True)
        self.refresh_hangar()
        self.draw_progress()
        self.restart_button.focus_set()

    def restart(self):
        self.mission = Mission()
        self.result.pack_forget()
        self.quiz.pack(fill="both", expand=True)
        self.show_question()

    def handle_key(self, event):
        key = event.keysym.lower()
        if key == "return":
            self.primary_action()
            return "break"
        if len(key) == 1 and key.upper() in LETTERS:
            self.select(LETTERS.index(key.upper()))
            return "break"
        return None


if __name__ == "__main__":
    root = tk.Tk()
    SpaceQuiz(root)
    root.mainloop()
