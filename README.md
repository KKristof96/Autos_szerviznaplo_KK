#### Hallgató
Név: Kaló Kristóf

Neptunkód: FV2Q8W

### Feladat leírása

A program egy autó elvégzett karbantartásait tartja nyilván. Minden bejegyzéshez
eltárolja a szerviz dátumát, a kilométeróra állását és az elvégzett munkát.
A korábban bevit szervizek között a munka leírása alapján lehet keresni.
A  naptár csillaggal jelöli azokat a napokat amelyekhez tartozik bejegyzés.

### Felhasználói leírás

A futtatáshoz Python 3, tkinter és sqlite3 modul szükséges.

1. Csomagold ki a projekt fájljait egy írható mappába.
2. Nyiss parancssort ebben a mappában, majd indítsd el a programot a py main.py paranccsal.
3. Add meg a dátumot ÉÉÉÉ-HH-NN formában, a kilométeróra állását egész számmal és az elvégzett munkát. Például: 2026-10-12, 132081, olajcsere.
4. Kattints a Rögzítés gombra. A bejegyzés megjelenik a táblázatban, a naptár pedig a rögzített szerviz hónapjára vált.
5. Kereséshez írj a keresőmezőbe egy szót vagy szórészletet, például "olaj", majd nyomj Entert vagy kattints a Keresés gombra. Az Összes gombbal ismét minden bejegyzés látható.
6. A naptárban az "Előző hónap" és a "Következő hónap" gombokkal lapozhatsz.

Az első indításkor a program létrehozza a "szerviznaplo.db" adatbázisfájlt
a program mappájában. A rögzített adatok bezárás után is megmaradnak.

### Modulok
- main, KK_szerviz
- tkinter, tkinter.ttk, tkinter.messagebox
- calendar, sqlite3, datetime, pathlib

### Függvények
 KK_datum_ellenorzes()
- calendar.monthrange(), calendar.weekday(), calendar.monthcalendar()
- sqlite3.connect(), tkinter.messagebox.showerror()

### Osztályok és metódusaik
- KK_Szerviznaplo: __init__(), KK_rogzit(), KK_keres(), KK_szerviznapok(), KK_bezar()
- KK_Alkalmazas: __init__(), KK_rogzit(), KK_listaz(), KK_osszes(), KK_lapoz(), KK_naptar(), KK_bezar()