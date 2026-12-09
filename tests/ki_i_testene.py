"""Story 8.38: KI-teksten på sidene, med og uten KI-oppsettet (AK33–AK37).

Når hver setning er en fast form, står teksten i <div class="ki-oppsett">
med deler og merker; ellers i én <p class="ki-tekst">, som før. Testene som
leser teksten på siden, bruker disse, så de gjelder begge formene.
"""

import re

from ki_oppsett import aksjens_oppsett, dagens_oppsett

SLUTT = "<!-- /ki-oppsett -->"


def ki_blokken(side: str) -> str | None:
    """Den første KI-teksten på siden som HTML: oppsettet eller avsnittet."""
    i = side.find('<div class="ki-oppsett">')
    treff = re.search(r'<p class="ki-tekst">.*?</p>', side, re.S)
    if i >= 0 and (treff is None or i < treff.start()):
        return side[i : side.index(SLUTT, i) + len(SLUTT)]
    return treff.group(0) if treff else None


def ren(html: str) -> str:
    """Teksten uten tagger, med blanke slått sammen. Taggene tas bort uten
    mellomrom, så «<span class="tall">5</span>.» blir «5.»."""
    return " ".join(re.sub(r"<[^>]+>", "", html).split())


def viser_teksten(side: str, tekst: str) -> bool:
    """Står KI-teksten tekst på siden, som avsnitt eller som oppsett?"""
    blokk = ki_blokken(side)
    if blokk is None:
        return False
    lest = ren(blokk)
    if blokk.startswith("<p"):
        return lest == " ".join(tekst.split())
    oppsett = aksjens_oppsett(tekst) or dagens_oppsett(tekst)
    if oppsett is None:
        return False
    biter = [oppsett.merket] if oppsett.merket else []
    for del_ in oppsett.deler:
        for linje in del_.linjer:
            biter.append(linje.tekst)
            biter += [a.navn for a in linje.aksjer]
            biter += [t for _r, t in linje.retninger]
    return all(" ".join(b.split()) in lest for b in biter)
