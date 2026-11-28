import calendar
import sqlite3
import tkinter as tk
from datetime import date
from tkinter import messagebox, ttk

from KK_szerviz import KK_Szerviznaplo


NAPOK = ("hétfő", "kedd", "szerda", "csütörtök", "péntek", "szombat", "vasárnap")


class KK_Alkalmazas:
    def __init__(self, root):
        self.root = root
        self.naplo = KK_Szerviznaplo()
        ma = date.today()
        self.ev, self.honap = ma.year, ma.month
        root.title("Autós szerviznapló")
        root.protocol("WM_DELETE_WINDOW", self.KK_bezar)

        keret = ttk.Frame(root, padding=12)
        keret.pack(fill="both", expand=True)
        bevitel = ttk.LabelFrame(keret, text="Szerviz rögzítése", padding=8)
        bevitel.pack(fill="x")
        self.mezok = []
        for oszlop, cim in enumerate(("Dátum (ÉÉÉÉ-HH-NN)", "Kilométeróra (km)", "Elvégzett munka")):
            ttk.Label(bevitel, text=cim).grid(row=0, column=oszlop, sticky="w")
            mezo = ttk.Entry(bevitel)
            mezo.grid(row=1, column=oszlop, sticky="ew", padx=(0, 6))
            bevitel.columnconfigure(oszlop, weight=1)
            self.mezok.append(mezo)
        self.mezok[0].insert(0, ma.isoformat())
        ttk.Button(bevitel, text="Rögzítés", command=self.KK_rogzit).grid(row=1, column=3)

        sav = ttk.Frame(keret)
        sav.pack(fill="x", pady=8)
        ttk.Label(sav, text="Keresés a munkák között").pack(side="left")
        self.kereso = ttk.Entry(sav)
        self.kereso.pack(side="left", padx=6)
        self.kereso.bind("<Return>", self.KK_listaz)
        ttk.Button(sav, text="Keresés", command=self.KK_listaz).pack(side="left")
        ttk.Button(sav, text="Összes", command=self.KK_osszes).pack(side="left", padx=4)

        tabla = ttk.Frame(keret)
        tabla.pack(fill="both", expand=True)
        oszlopok = ("Dátum", "Nap", "Km", "Elvégzett munka")
        self.lista = ttk.Treeview(tabla, columns=oszlopok, show="headings", height=7)
        for nev, szelesseg in zip(oszlopok, (100, 90, 80, 250)):
            self.lista.heading(nev, text=nev)
            self.lista.column(nev, width=szelesseg)
        gorgeto = ttk.Scrollbar(tabla, command=self.lista.yview)
        self.lista.configure(yscrollcommand=gorgeto.set)
        gorgeto.pack(side="right", fill="y")
        self.lista.pack(fill="both", expand=True)

        also = ttk.LabelFrame(keret, text="Szerviznaptár", padding=8)
        also.pack(fill="x", pady=(8, 0))
        fejlec = ttk.Frame(also)
        fejlec.pack()
        ttk.Button(fejlec, text="Előző hónap", command=lambda: self.KK_lapoz(-1)).pack(side="left")
        self.honapcim = ttk.Label(fejlec, width=12, anchor="center")
        self.honapcim.pack(side="left")
        ttk.Button(fejlec, text="Következő hónap", command=lambda: self.KK_lapoz(1)).pack(side="left")
        self.naptar = ttk.Label(also, font="TkFixedFont", justify="left")
        self.naptar.pack(pady=5)
        ttk.Label(also, text="* = ezen a napon volt szerviz").pack()
        self.KK_listaz()
        self.KK_naptar()

    def KK_rogzit(self):
        try:
            datum = self.naplo.KK_rogzit(*(mezo.get() for mezo in self.mezok))
        except (ValueError, sqlite3.Error) as hiba:
            messagebox.showerror("Sikertelen rögzítés", str(hiba))
            return
        self.ev, self.honap, _ = map(int, datum.split("-"))
        for mezo in self.mezok[1:]:
            mezo.delete(0, tk.END)
        self.KK_osszes()
        self.KK_naptar()

    def KK_listaz(self, event=None):
        for elem in self.lista.get_children():
            self.lista.delete(elem)
        for datum, km, munka in self.naplo.KK_keres(self.kereso.get()):
            ev, honap, nap = map(int, datum.split("-"))
            hetnap = NAPOK[calendar.weekday(ev, honap, nap)]
            self.lista.insert("", "end", values=(datum, hetnap, km, munka))

    def KK_osszes(self):
        self.kereso.delete(0, tk.END)
        self.KK_listaz()

    def KK_lapoz(self, irany):
        sorszam = (self.ev - 1) * 12 + self.honap - 1 + irany
        if 0 <= sorszam < 9999 * 12:
            ev, honap = divmod(sorszam, 12)
            self.ev, self.honap = ev + 1, honap + 1
            self.KK_naptar()

    def KK_naptar(self):
        self.honapcim.config(text=f"{self.ev:04d}. {self.honap:02d}.")
        jelolt = self.naplo.KK_szerviznapok(self.ev, self.honap)
        sorok = ["  H   K Sze  Cs   P Szo   V "]
        for het in calendar.monthcalendar(self.ev, self.honap):
            cellak = []
            for nap in het:
                jel = "*" if nap in jelolt else " "
                cellak.append(f"{nap:2d}{jel}" if nap else "   ")
            sorok.append(" ".join(cellak))
        self.naptar.config(text="\n".join(sorok))

    def KK_bezar(self):
        self.naplo.KK_bezar()
        self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    try:
        app = KK_Alkalmazas(root)
    except sqlite3.Error as hiba:
        messagebox.showerror("Az adatbázis megnyitása sikertelen", str(hiba))
        root.destroy()
    else:
        root.mainloop()
