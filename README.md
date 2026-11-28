### Hallgató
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

#### Modulok

A main.py a program indítófájlja.

A KK_szerviz.py saját modul. Ellenőrzi a bevitt adatokat. Menti a bejegyzéseket és lekéri a szervizelőzményeket.

A grafikus felület a  "tkinter" modulra épül. A "tkinter.ttk" biztosítja többek között a gombokat, a beviteli mezőket és a szervizelőzményeket megjelenítő táblázatot. A hibaüzeneteket a "tkinter.messagebox" jeleníti meg.

A bemutatott modul a "calendar". A program három függvényét használja a dátumok ellenőrzéséhez és a naptár megjelenítéséhez. A "sqlite3" modul kezeli a helyi adatbázist. A "datetime" segítségével induláskor az aktuális dátum kerül a dátummezőbe, a "pathlib" pedig az adatbázisfájl helyének megadására szolgál.

#### Függvények

A KK_datum_ellenorzes(szoveg) saját függvény ellenőrzi hogy a megadott év, hónap és nap létező dátumot alkot. Az érvényes dátumot ÉÉÉÉ-HH-NN formában adja vissza.

A calendar.monthrange(ev, honap) eredményéből a program kiolvassa az adott hónap napjainak számát.  Egy február 30.-i dátumnál hibát jelez.

A calendar.weekday(ev, honap, nap) megadja a hét napjának sorszámát. A program ebből választja ki a szervizelőzményeknél megjelenő magyar napnevet, például a „szombat” feliratot.

A calendar.monthcalendar(ev, honap) hetekre bontva adja vissza a hónap napjait. A program minden hetet külön sorban jelenít meg a naptárban.

#### Osztályok

A "KK_Szerviznaplo" a "KK_szerviz.py" fájlban található saját osztály. Az "__init__" megnyitja az adatbázist, és szükség esetén létrehozza a szerviztáblát. A "KK_rogzit" ellenőrzi és elmenti az új bejegyzést. A "KK_keres" visszaadja a keresésnek megfelelő munkákat, a legfrissebbel kezdve. A "KK_szerviznapok2 megadja, mely napokon volt szerviz a kiválasztott hónapban. A "KK_bezar" lezárja az adatbázis kapcsolatot.

A "KK_Alkalmazas" a "main.py" fájlban található saját osztály. Az "__init__" felépíti az ablakot és gombokhoz rendeli a műveleteket. A Rögzítés gomb megnyomásakor a "KK_rogzit" kiolvassa a mezőket, átadja az adatokat a naplónak mentésre, majd frissíti a felületet. A KK_listaz" megjeleníti a keresés eredményét, a "KK_osszes" pedig törli a szűrést. A "KK_lapoz" hónapot vált, a "KK_naptar" kirajzolja a hónapot a megjelölt szerviznapokkal.