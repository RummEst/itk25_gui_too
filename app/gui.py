import tkinter as tk
from tkinter import ttk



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

    def is_number(self):
        """Kas saab floatiks muuta? (kõige populaarsem variant)"""
        try:
            float(self.input)
            return True
        except (ValueError, TypeError):
            return False

    def get_results(self):
        res = ""
        res += f"Sisestati: {self.input}\n"
        res += "-------------------\n"

        self.is_num = self.is_number()

        # Siin loome self.num ainult siis, kui see on number
        self.num = None
        if self.is_num:
            self.num = float(self.input)

        # print(self.is_num)  # ← kasulik debugimiseks, aga võib eemaldada

        # Tühi või mitte
        empty = "tühi" if not self.input else "mitte tühi"
        res += f"- Tühi või mitte: {empty}\n"

        # Algab suure tähega või mitte
        upper = "ei"
        if self.input:
            upper = "jah" if self.input[0].isupper() else "ei"
        res += f"- Algab suure tähega või mitte: {upper}\n"

        # Sisaldab numbrit või mitte
        contains_digit = "jah" if any(c.isdigit() for c in self.input) else "ei"
        res += f"- Sisaldab numbrit või mitte: {contains_digit}\n"

        # Üks või mitu sõna
        words = self.input.split()
        if not words:
            word_count = "pole sõnu"
        elif len(words) == 1:
            word_count = "üks sõna"
        else:
            word_count = f"mitu sõna ({len(words)})"
        res += f"- Üks või mitu sõna: {word_count}\n"

        # Palindrom või mitte
        cleaned = self.input.lower()
        pal = "jah" if cleaned == cleaned[::-1] else "ei"
        res += f"- Palindrom või mitte: {pal}\n"

        if not self.is_num:
            res += "- Numbrilised kontrollid ei kohaldu (ei ole number):\n"
            res += "  - Paaris või paaritu: ei kohaldu\n"
            res += "  - Positiivne või Negatiivne: ei kohaldu\n"
            res += "  - Täisarv või Murdarv: ei kohaldu\n"
            res += "  - Jagub kolmega või ei jagu kolmega: ei kohaldu\n"
            res += "  - Ümmargune number või mitte: ei kohaldu\n"
        else:
            # Paaris või paaritu
            even_odd = "ei kohaldu"
            if self.num == int(self.num):  # nüüd self.num on olemas
                even_odd = "paaris" if int(self.num) % 2 == 0 else "paaritu"
            else:
                even_odd = "ei kohaldu (murdarv)"
            res += f"- Paaris või paaritu: {even_odd}\n"

            # Positiivne või Negatiivne
            pos_neg = "null" if self.num == 0 else ("positiivne" if self.num > 0 else "negatiivne")
            res += f"- Positiivne või Negatiivne: {pos_neg}\n"

            # Täisarv või Murdarv
            int_frac = "täisarv" if self.num == int(self.num) else "murdarv"
            res += f"- Täisarv või Murdarv: {int_frac}\n"

            # Jagub kolmega
            div3 = "ei kohaldu"
            if self.num == int(self.num):
                div3 = "jah" if int(self.num) % 3 == 0 else "ei"
            else:
                div3 = "ei kohaldu (murdarv)"
            res += f"- Jagub kolmega või ei: {div3}\n"

            # Ümmargune (lõpeb 0 või 5)
            round_num = "ei kohaldu"
            if self.num == int(self.num):
                last_digit = str(int(self.num))[-1]
                round_num = "jah" if last_digit in ['0', '5'] else "ei"
            else:
                round_num = "ei kohaldu (murdarv)"
            res += f"- Ümmargune number: {round_num}\n"

        return res


    def show(self):
        self.input = self.input_cls.get()
        res = self.get_results()
        self._clear_output()
        self._clear_input()
        self._show_output(res)
        return

    def _clear_output(self):
        """Tühjendab tulemuste tekstikasti."""
        self.output.delete(1.0, tk.END)

    def _clear_input(self):
        """Tühjendab tulemuste tekstikasti."""
        self.input_cls.delete(0, tk.END)

    def _show_output(self, text):
        for line in text.splitlines():
            self._write_line(line)


    def _write_line(self, text: str):
        """Lisab ühe rea tekstikasti."""
        self.output.insert(tk.END, text + "\n")

    def clear(self):
        self._clear_output()
        self._clear_input()
        return