import tkinter as tk
from tkinter import ttk
from app.results import results


class GUI(tk.Tk):
    def __init__(self):
        """Initsialiseerib rakenduse ja ehitab kasutajaliidese."""
        super().__init__()
        self.title("Kujundite kalkulaator (ITK25)") # Tekst tiitelribal
        self.geometry("520x420") # Akna suurus pikslites (laius x kõrgus)
        self.input = None

        self._build_top() # Rippmenüü
        self._build_buttons() # Kaks nuppu
        self._build_results() # TUlemsute kast


    def _build_top(self):
        """Loob ülemise riba kujundi valiku jaoks."""
        top = ttk.Frame(self, padding=10)
        top.pack(fill="x")

        ttk.Label(top, text="Sisend:").pack(side="left")
        self.input_cls = ttk.Entry(top, width=40)
        self.input_cls.pack(side="left")


    def _build_buttons(self):
        """Loob Arvuta ja Puhasta nupud."""
        btns = ttk.Frame(self, padding=(10, 0))
        btns.pack(fill="x")

        ttk.Button(btns, text="Näita", command=self.show).pack(side="left")
        ttk.Button(btns, text="Puhasta", command=self.clear).pack(side="left", padx=10)

    def _build_results(self):
        """Loob tulemuste kuvamise ala."""
        results_frame = ttk.LabelFrame(self, text="Tulemused", padding=10) # Frame
        results_frame.pack(fill="both", expand=True, padx=10, pady=10)

        self.output = tk.Text(results_frame, height=10, wrap="word") # Mitmerealine sisestuskast
        self.output.pack(fill="both", expand=True)



    def _clear_output(self):
        """Tühjendab tulemuste tekstikasti."""
        self.output.delete(1.0, tk.END)

    def _clear_input(self):
        """Tühjendab tulemuste tekstikasti."""
        self.input_cls.delete(0, tk.END)

    def _show_output(self, text):
        for line in text.splitlines():
            self._write_line(line)

    def show(self):
        self.input = self.input_cls.get()
        res = results(self.input)

        self._clear_output()
        self._clear_input()
        self._show_output(res.get_results())
        return

    def _write_line(self, text: str):
        """Lisab ühe rea tekstikasti."""
        self.output.insert(tk.END, text + "\n")

    def clear(self):
        self._clear_output()
        self._clear_input()
        return