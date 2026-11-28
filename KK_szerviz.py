import calendar
import sqlite3
from pathlib import Path


def KK_datum_ellenorzes(szoveg):
    try:
        ev, honap, nap = map(int, szoveg.split("-"))
        if not 1 <= ev <= 9999 or not 1 <= honap <= 12:
            raise ValueError
        utolso_nap = calendar.monthrange(ev, honap)[1]
        if not 1 <= nap <= utolso_nap:
            raise ValueError
    except ValueError:
        raise ValueError("Adj meg létező dátumot, például 2026-11-28!")
    return f"{ev:04d}-{honap:02d}-{nap:02d}"


class KK_Szerviznaplo:
    def __init__(self):
        fajl = Path(__file__).with_name("szerviznaplo.db")
        self.dbkapcsolat = sqlite3.connect(fajl)
        with self.dbkapcsolat:
            self.dbkapcsolat.execute(
                "CREATE TABLE IF NOT EXISTS szerviz "
                "(datum TEXT NOT NULL, kilometer INTEGER NOT NULL, munka TEXT NOT NULL)"
            )

    def KK_rogzit(self, datum, kilometer, munka):
        datum = KK_datum_ellenorzes(datum.strip())
        try:
            kilometer = int(kilometer)
            if not 0 <= kilometer <= 9999999:
                raise ValueError
        except ValueError:
            raise ValueError("A kilométeróra állása 0 és 9 999 999 közötti egész szám legyen!")
        munka = munka.strip()
        if not munka:
            raise ValueError("Írd be az elvégzett munkát!")
        with self.dbkapcsolat:
            self.dbkapcsolat.execute(
                "INSERT INTO szerviz VALUES (?, ?, ?)", (datum, kilometer, munka)
            )
        return datum

    def KK_keres(self, kifejezes=""):
        sorok = self.dbkapcsolat.execute(
            "SELECT datum, kilometer, munka FROM szerviz ORDER BY datum DESC, rowid DESC"
        )
        kulcs = kifejezes.strip().casefold()
        return [sor for sor in sorok if kulcs in sor[2].casefold()]

    def KK_szerviznapok(self, ev, honap):
        kezdet = f"{ev:04d}-{honap:02d}-"
        sorok = self.dbkapcsolat.execute(
            "SELECT DISTINCT datum FROM szerviz WHERE datum LIKE ?", (kezdet + "%",)
        )
        return {int(datum[-2:]) for (datum,) in sorok}

    def KK_bezar(self):
        self.dbkapcsolat.close()
