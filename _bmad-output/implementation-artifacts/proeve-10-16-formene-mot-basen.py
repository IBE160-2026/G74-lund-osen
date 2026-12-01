"""Prøven i story 10.16: tekstene som har bestått i KI-loggen, mot kontrollen
med formene (punkt 5 i kontroller, src/ki_kontroll.py).

Bruk, fra roten av repoet eller en worktree:

    uv run python _bmad-output/implementation-artifacts/proeve-10-16-formene-mot-basen.py <stien til ose.db>

Skriptet leser basen og skriver ingenting (regel 22): basen åpnes med
mode=ro, og sha256 av fila tas før og etter og skal være lik. Det kaller
ingen modell og gjør ingen nettkall. Det skriver bare antall: ingen tekster,
kurser eller andre verdier fra basen (regel 16). Grunnene klippes foran
setningen de gjengir.

Koden som prøves, er den i mappa skriptet ligger i (src/ ved siden av
_bmad-output/), så en gren prøver sin egen kontroll.
"""

import collections
import hashlib
import json
import re
import sqlite3
import sys
from datetime import datetime
from pathlib import Path

ROT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROT / "src"))

from ki_formene import del_i_setninger, les_setning  # noqa: E402
from ki_kontroll import kontroller  # noqa: E402
from ki_prompt import PROMPTVERSJON  # noqa: E402

SJEKKENE = ("trend", "bevegelse", "interesse")


def sha256(sti: Path) -> str:
    return hashlib.sha256(sti.read_bytes()).hexdigest()


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    base = Path(sys.argv[1]).resolve()
    start = datetime.now()
    foer = sha256(base)
    tilkobling = sqlite3.connect(base.as_uri() + "?mode=ro", uri=True)
    try:
        radene = tilkobling.execute(
            "SELECT promptversjon, tjeneste, modell, tekst, grunnlag FROM ki_logg WHERE slag = 'aksje' AND besto = 1"
        ).fetchall()
    finally:
        tilkobling.close()

    alle = collections.Counter()
    bestaar = collections.Counter()
    bare_5 = collections.Counter()
    grunner = collections.Counter()
    kilder = collections.Counter()
    setninger = collections.Counter()
    maler = set()
    sjekkene_foerst = 0
    for versjon, tjeneste, modell, tekst, grunnlag in radene:
        alle[versjon] += 1
        svar = kontroller(tekst, json.loads(grunnlag))
        if svar.besto:
            bestaar[versjon] += 1
        else:
            bare_5[versjon] += all(grunn.startswith("5:") for grunn in svar.grunner)
            for grunn in {re.sub(r"«.*", "", grunn).strip()[:40] for grunn in svar.grunner}:
                grunner[versjon, grunn] += 1
        if versjon == PROMPTVERSJON:
            kilder[tjeneste, modell, svar.besto] += 1
            delt = del_i_setninger(tekst)
            setninger[len(delt)] += 1
            maler.update(re.sub(r"\d+", "N", setning) for setning in delt)
            former = [form.navn if form else "?" for form in map(les_setning, delt)]
            sjekkene_foerst += tuple(former[:3]) == SJEKKENE
    etter = sha256(base)

    print(f"Kjørt {start:%Y-%m-%d %H:%M:%S}–{datetime.now():%H:%M:%S}, dagens promptversjon er {PROMPTVERSJON}.")
    print(f"sha256 for basen er lik før og etter: {foer == etter} ({foer[:8]}…{foer[-4:]})")
    print("Tekster for én aksje som har bestått i KI-loggen, og hvor mange som består kontrollen nå:")
    for versjon in sorted(alle):
        print(
            f"  versjon {versjon}: {bestaar[versjon]} av {alle[versjon]} består; "
            f"av dem som stoppes, {bare_5[versjon]} bare av punkt 5"
        )
    for (versjon, grunn), antall in sorted(grunner.items()):
        print(f"  versjon {versjon}: {antall} tekster har grunnen «{grunn} …»")
    print(f"Versjon {PROMPTVERSJON} per tjeneste og modell:")
    for (tjeneste, modell, besto), antall in sorted(kilder.items(), key=str):
        print(f"  {tjeneste}, {modell}: {antall} {'består' if besto else 'stoppes'}")
    print(f"Versjon {PROMPTVERSJON}: {len(maler)} ulike setninger når tallene tas ut.")
    print(
        f"Versjon {PROMPTVERSJON}, setninger per tekst (antall setninger: antall tekster): {dict(sorted(setninger.items()))}"
    )
    print(
        f"Versjon {PROMPTVERSJON}: {sjekkene_foerst} tekster har trend, bevegelse og interesse først, i den rekkefølgen."
    )
    return 0 if foer == etter else 1


if __name__ == "__main__":
    sys.exit(main())
