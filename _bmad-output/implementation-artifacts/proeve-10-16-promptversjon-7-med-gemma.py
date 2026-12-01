"""Prøvekjøringen i story 10.16, steg 3 i instruksjonen 01.12: KI-tekstene om
aksjene for de tre siste børsdagene, laget på nytt med promptversjon 7 og
bare den lokale modellen gemma4:e4b i Ollama.

Bruk, fra roten av worktreen for grenen, med en KOPI av basen i en
midlertidig mappe utenfor repoet:

    uv run -q python _bmad-output/implementation-artifacts/proeve-10-16-promptversjon-7-med-gemma.py <stien til kopien>
        [--ekte <stien til den ekte basen>] [--med-merke N]

Det skriptet gjør:

- Det nekter å kjøre når stien ligger i repoet eller en worktree, under en
  mappe som heter data, eller i en mappe som heter ose-kopier.
- Det tar bort nøklene til skytjenestene og EODHD fra prosessen, laster ikke
  .env, og stopper ethvert nettkall som ikke går til Ollama på denne
  maskinen (127.0.0.1, port 11434).
- Kopien åpnes med mode=ro, og ingenting skrives i den: radene for de tre
  dagene finnes alt, med promptversjon 6, og skriptet lager de nye tekstene
  uten å lagre dem. sha256 av kopien tas før og etter og skal være lik.
- For hver rad i ki_logg med slaget aksje på de tre siste datoene sendes
  grunnlaget i raden, slik det ble sendt den kvelden, gjennom lag_ki_rad
  (prompten, modellen og kontrollen, som i hentingen). Teksten om børsdagen
  er ikke med.
- Det stopper hvis en annen tjeneste eller modell enn lokal og gemma4:e4b
  ville blitt brukt, eller hvis promptversjonen ikke er 7.
- Det teller tekstene som ble laget, besto og ble stoppet, og hvor mange som
  har merket «Utenfor målingen» i grunnlaget og setningen om grensene i
  teksten. Hver setning som stoppes, skrives med sifrene byttet ut med N,
  uten symbol, med grunnen (regel 16). Ingen tekst som består, skrives ut.
- Det teller hvor mange av tekstene som besto, hver form står i: hver form
  for sjekkene, hver retning, ordlydene, mønstrene, «minst» og «1 gang».
- Til slutt ber det Ollama slippe modellen (keep_alive 0), og skriver
  tidsbruken.
- Med --ekte <stien til den ekte basen> tar det sha256 av den ekte basen før
  og etter og sier om de er like, og om kopien var lik den ekte ved start.
  Den ekte basen leses bare som bytes og åpnes aldri som en base.
- Med --med-merke N etter stien lages i tillegg tekstene for de N første
  radene uten merke på den siste dagen én gang til, med merket «Utenfor
  målingen» lagt til i grunnlaget, og de telles for seg. Det prøver setningen
  om grensene når ingen rad i kopien har merket.

Skriptet kaller en modell. Det kjøres bare når gruppen har sagt det, på
dagtid, og aldri mens pytest eller kveldsjobben går.
"""

import collections
import hashlib
import json
import os
import re
import socket
import sqlite3
import statistics
import sys
import time
from datetime import date, datetime
from pathlib import Path

ROT = Path(__file__).resolve().parents[2]
MODELL = "gemma4:e4b"
TJENESTE = "lokal"
VERSJON = "7"
DAGER = 3
OLLAMA = ("127.0.0.1", 11434)
# Navnene koden bruker (ki_gemini.py, ki_anthropic.py, ki_openai.py og
# fetch_prices.py), og de vanlige navnene hos tjenestene.
NOEKLER = (
    "EODHD_API_KEY",
    "OSE_KI_GEMINI_NOKKEL",
    "OSE_KI_ANTHROPIC_NOKKEL",
    "OSE_KI_OPENAI_NOKKEL",
    "ANTHROPIC_API_KEY",
    "OPENAI_API_KEY",
    "GEMINI_API_KEY",
    "GOOGLE_API_KEY",
)
# Valget av tjeneste og adressen til Ollama tas heller ikke fra miljøet.
VALG = ("OSE_KI_TJENESTE", "OSE_KI_OLLAMA_URL")
FORBUDTE_MAPPER = ("data", "ose-kopier")


class Stopp(Exception):
    """Skriptet kan ikke kjøre, eller må stoppe."""


def sjekk_stien(sti: Path) -> Path:
    """Kopien, eller Stopp når stien er et sted skriptet ikke skal røre."""
    kopi = sti.resolve()
    if not kopi.is_file():
        raise Stopp(f"fant ikke fila {kopi}")
    deler = {del_.lower() for del_ in kopi.parts}
    for navn in FORBUDTE_MAPPER:
        if navn in deler:
            raise Stopp(f"stien ligger i en mappe som heter {navn}")
    if kopi.is_relative_to(ROT):
        raise Stopp("stien ligger i repoet")
    for mappe in kopi.parents:
        if (mappe / ".git").exists():
            raise Stopp(f"stien ligger i et repo eller en worktree ({mappe.name})")
    return kopi


def rens_miljoeet() -> None:
    """Nøklene og valgene tas ut av prosessen, og .env lastes ikke."""
    for navn in (*NOEKLER, *VALG):
        os.environ.pop(navn, None)
    igjen = [navn for navn in os.environ if navn in NOEKLER or navn.upper().endswith(("_API_KEY", "_NOKKEL"))]
    if igjen:
        raise Stopp(f"miljøet har fortsatt en nøkkel: {', '.join(sorted(igjen))}")


def sett_socketvakt() -> None:
    """Bare Ollama på denne maskinen kan nås. Alt annet reiser Stopp."""
    ekte_connect = socket.socket.connect
    ekte_connect_ex = socket.socket.connect_ex
    ekte_getaddrinfo = socket.getaddrinfo

    def lov(adresse) -> bool:
        return isinstance(adresse, tuple) and len(adresse) >= 2 and (adresse[0], adresse[1]) == OLLAMA

    def connect(self, adresse):
        if not lov(adresse):
            raise Stopp(f"nettkall utenom Ollama er stoppet: {adresse!r}")
        return ekte_connect(self, adresse)

    def connect_ex(self, adresse):
        if not lov(adresse):
            raise Stopp(f"nettkall utenom Ollama er stoppet: {adresse!r}")
        return ekte_connect_ex(self, adresse)

    def getaddrinfo(vert, port, *args, **kwargs):
        if (vert, int(port) if port is not None else None) != OLLAMA:
            raise Stopp(f"navneoppslag utenom Ollama er stoppet: {vert!r}")
        return ekte_getaddrinfo(vert, port, *args, **kwargs)

    socket.socket.connect = connect
    socket.socket.connect_ex = connect_ex
    socket.getaddrinfo = getaddrinfo


def sha256(sti: Path) -> str:
    return hashlib.sha256(sti.read_bytes()).hexdigest()


def uten_tall(tekst: str, symbolene: frozenset[str]) -> str:
    """Sifrene byttet ut med N, og symbolene i kopien tatt ut (regel 16).
    Tallet foran grunnen, som «5:», står."""
    for symbol in sorted(symbolene, key=len, reverse=True):
        tekst = re.sub(rf"(?<![\w-]){re.escape(symbol)}(?![\w-])", "‹symbol›", tekst)
    punkt = re.match(r"\d: ", tekst)
    foran = punkt.group(0) if punkt else ""
    return foran + re.sub(r"\d", "N", tekst[len(foran) :])


def main() -> int:
    argumenter = sys.argv[1:]
    med_merke = 0
    ekte: Path | None = None
    for flagg in ("--med-merke", "--ekte"):
        if flagg not in argumenter:
            continue
        i = argumenter.index(flagg)
        verdi = argumenter[i + 1] if i + 1 < len(argumenter) else ""
        del argumenter[i : i + 2]
        if flagg == "--med-merke":
            # Gjennomgangen (BL4): uten et tall stopper skriptet med en grunn.
            if not verdi.isdecimal():
                raise Stopp("--med-merke trenger et helt tall, for eksempel --med-merke 5")
            med_merke = int(verdi)
        else:
            if not verdi or verdi.startswith("--"):
                raise Stopp("--ekte trenger stien til den ekte basen")
            ekte = Path(verdi).resolve()
            if not ekte.is_file():
                raise Stopp(f"fant ikke fila {ekte}")
    if len(argumenter) != 1 or argumenter[0].startswith("--"):
        print(__doc__)
        return 2
    kopi = sjekk_stien(Path(argumenter[0]))
    if ekte is not None and ekte == kopi:
        raise Stopp("--ekte er samme fil som kopien")
    rens_miljoeet()
    sett_socketvakt()

    sys.path.insert(0, str(ROT / "src"))
    import ki_lokal
    from ki_formene import MERKET, MOTSATT_VEI, SISTE_MAANED, del_i_setninger, grunner_fra_formene, les_setning
    from ki_grunnlag import UTENFOR_MAALINGEN
    from ki_kontroll import normaliser
    from ki_lokal import OllamaModell
    from ki_modell import lag_ki_rad
    from ki_prompt import PROMPTVERSJON
    from kilogg import Emne

    if PROMPTVERSJON != VERSJON:
        raise Stopp(f"promptversjonen er {PROMPTVERSJON}, ikke {VERSJON}")
    if ki_lokal.MODELL != MODELL or OllamaModell.tjeneste != TJENESTE:
        raise Stopp(f"koden ville brukt {OllamaModell.tjeneste}, {ki_lokal.MODELL}, ikke {TJENESTE}, {MODELL}")
    modell = OllamaModell(url=f"http://{OLLAMA[0]}:{OLLAMA[1]}", modell=MODELL)
    if grunn := modell.sjekk():
        raise Stopp(f"modellen er ikke klar: {grunn}")

    start = datetime.now()
    foer = sha256(kopi)
    # Gjennomgangen (AK3): den ekte basen leses bare som bytes, til sha256.
    # Den åpnes aldri som en base.
    ekte_foer = sha256(ekte) if ekte is not None else None
    tilkobling = sqlite3.connect(kopi.as_uri() + "?mode=ro", uri=True)
    try:
        datoene = [
            rad[0]
            for rad in tilkobling.execute(
                "SELECT DISTINCT dato FROM ki_logg WHERE slag = 'aksje' ORDER BY dato DESC LIMIT ?", (DAGER,)
            )
        ]
        radene = tilkobling.execute(
            "SELECT dato, symbol, grunnlag, regelen, promptversjon FROM ki_logg WHERE slag = 'aksje' AND dato IN "
            f"({', '.join('?' * len(datoene))}) ORDER BY dato, symbol",
            datoene,
        ).fetchall()
    finally:
        tilkobling.close()
    if len(datoene) != DAGER or not radene:
        raise Stopp(f"kopien har KI-rader for {len(datoene)} børsdager, ikke {DAGER}")

    print(f"Startet {start:%Y-%m-%d %H:%M:%S}. Promptversjon {PROMPTVERSJON}, {TJENESTE}, {MODELL}.")
    print(f"Børsdagene: {', '.join(sorted(datoene))}. {len(radene)} rader for aksjer i kopien på de dagene.")
    print("Promptversjonene i radene som står: " + str(dict(collections.Counter(rad[4] for rad in radene))))

    # Oppgavene: hver rad med grunnlaget slik det ble sendt, og med
    # --med-merke N i tillegg de N første radene uten merke på den siste dagen,
    # med merket lagt til i grunnlaget. De telles for seg.
    oppgaver = [(dato, symbol, json.loads(grunnlag), regelen, False) for dato, symbol, grunnlag, regelen, _v in radene]
    siste = max(datoene)
    uten = [o for o in oppgaver if o[0] == siste and not o[2].get("merke")][:med_merke]
    oppgaver += [
        (dato, symbol, {**grunnlag, "merke": UTENFOR_MAALINGEN}, regelen, True)
        for dato, symbol, grunnlag, regelen, _e in uten
    ]

    symbolene = frozenset(rad[1] for rad in radene)
    # Gjennomgangen (AK4): hvor mange tekster hver form står i, av dem som besto.
    formene: collections.Counter = collections.Counter()
    tall: dict[bool, collections.Counter] = {False: collections.Counter(), True: collections.Counter()}
    tider: list[float] = []
    stoppede: collections.Counter = collections.Counter()
    feil: collections.Counter = collections.Counter()
    per_dag: dict[str, list[int]] = {dato: [0, 0, 0] for dato in datoene}
    try:
        for dato, symbol, grunnlag, regelen, ekstra in oppgaver:
            teller = tall[ekstra]
            teller["kalt"] += 1
            har_merke = bool(grunnlag.get("merke"))
            teller["merke i grunnlaget"] += har_merke
            t0 = time.perf_counter()
            rad = lag_ki_rad(Emne.aksje(symbol, date.fromisoformat(dato)), grunnlag, regelen, modell)
            tider.append(time.perf_counter() - t0)
            if (rad.tjeneste, rad.modell, rad.promptversjon) != (TJENESTE, MODELL, VERSJON):
                raise Stopp(f"raden har {rad.tjeneste}, {rad.modell}, versjon {rad.promptversjon}")
            if rad.tekst is None:
                teller["uten tekst"] += 1
                per_dag[dato][2] += not ekstra
                feil[uten_tall(rad.grunn or "uten grunn", symbolene)] += 1
                continue
            teller["laget"] += 1
            tekst = normaliser(rad.tekst)
            i_teksten = MERKET in tekst
            teller["setningen om grensene i teksten"] += i_teksten
            if rad.besto:
                teller["besto"] += 1
                for setning in del_i_setninger(tekst):
                    form = les_setning(setning)
                    if form.navn in ("trend", "bevegelse", "interesse"):
                        formene[f"{form.navn} {form.verdier[0]:+d}".replace("+0", "0")] += 1
                    elif form.navn == "retningen":
                        formene[f"retningen {form.verdier[0]}"] += 1
                    elif form.navn == SISTE_MAANED:
                        formene[form.navn + (", med «minst»" if form.verdier[0] else "")] += 1
                        formene["ett skift («1 gang»)"] += form.verdier[1] == "1"
                    elif setning == MOTSATT_VEI:
                        formene["ordlyden om hovedindeksen, motsatt vei"] += 1
                    else:
                        formene[form.navn + (", samme vei" if form.navn.startswith("ordlyden") else "")] += 1
                per_dag[dato][0] += not ekstra
                teller["med merke, setningen og bestått"] += i_teksten and har_merke
                continue
            teller["stoppet"] += 1
            per_dag[dato][1] += not ekstra
            # Hver setning punkt 5 stopper, så det punkt 5 sier om hele
            # teksten (en form to ganger), og så grunnene fra punkt 1-4.
            sett = set()
            for setning in del_i_setninger(tekst):
                for grunn in grunner_fra_formene(setning, grunnlag):
                    stoppede[uten_tall(setning, symbolene), uten_tall(grunn, symbolene)] += 1
                    sett.add(grunn)
            for grunn in grunner_fra_formene(tekst, grunnlag):
                if grunn not in sett:
                    stoppede["(hele teksten)", uten_tall(grunn, symbolene)] += 1
            for grunn in (rad.grunn or "").split("; "):
                if grunn and not grunn.startswith("5:"):
                    stoppede["(hele teksten)", uten_tall(grunn, symbolene)] += 1
    finally:
        # Ollama slipper modellen, også når kjøringen stopper underveis.
        try:
            ki_lokal.http("POST", modell.url + "/api/generate", {"model": MODELL, "keep_alive": 0}, 30)
            print("Ollama er bedt om å slippe modellen (keep_alive 0).")
        except Exception as feilen:  # prøven skal fortsatt skrive tallene
            print(f"Ollama kunne ikke bes om å slippe modellen ({type(feilen).__name__}). Kjør: ollama stop {MODELL}")
    etter = sha256(kopi)
    ekte_etter = sha256(ekte) if ekte is not None else None

    vanlig = tall[False]
    print(
        f"Tekster laget: {vanlig['laget']} av {vanlig['kalt']}. Besto: {vanlig['besto']}. Stoppet av kontrollen: "
        f"{vanlig['stoppet']}. Modellen feilet: {vanlig['uten tekst']}."
    )
    for dato in sorted(per_dag):
        b, s, f = per_dag[dato]
        print(f"  {dato}: {b} besto, {s} stoppet, {f} uten tekst")
    print(
        f"Merket «Utenfor målingen» i grunnlaget: {vanlig['merke i grunnlaget']}. Setningen om grensene i teksten: "
        f"{vanlig['setningen om grensene i teksten']}. Med merket i grunnlaget, setningen i teksten og bestått: "
        f"{vanlig['med merke, setningen og bestått']}."
    )
    if med_merke:
        ekstra = tall[True]
        print(
            f"I tillegg, med merket lagt til i grunnlaget for {ekstra['kalt']} rader på {siste} (--med-merke): laget "
            f"{ekstra['laget']}, besto {ekstra['besto']}, stoppet {ekstra['stoppet']}, uten tekst {ekstra['uten tekst']}, "
            f"med setningen om grensene og bestått {ekstra['med merke, setningen og bestått']}."
        )
    if stoppede:
        print("Setningene som ble stoppet, med sifrene byttet ut med N (antall tekster, setningen, grunnen):")
        for (setning, grunn), antall in sorted(stoppede.items(), key=lambda par: (-par[1], par[0])):
            print(f"  {antall} | {setning} | {grunn}")
    if feil:
        print("Uten tekst (antall, grunnen):")
        for grunn, antall in feil.most_common():
            print(f"  {antall} | {grunn}")
    if formene:
        print("Formene i tekstene som besto, også dem med --med-merke (formen: antall tekster):")
        for navn, antall in sorted(formene.items()):
            print(f"  {navn}: {antall}")
    if tider:
        print(
            f"Tid: {sum(tider):.1f} s i alt, median {statistics.median(tider):.2f} s per tekst, lengste "
            f"{max(tider):.1f} s (kall nr. {tider.index(max(tider)) + 1}). Ferdig {datetime.now():%H:%M:%S}."
        )
    print(
        f"sha256 for kopien er lik før og etter: {foer == etter} ({foer[:8]}…{foer[-4:]}). Ingenting er skrevet i den."
    )
    if ekte is not None:
        print(
            f"sha256 for den ekte basen (--ekte) er lik før og etter: {ekte_foer == ekte_etter} "
            f"({ekte_foer[:8]}…{ekte_foer[-4:]}). Kopien var lik den ekte ved start: {foer == ekte_foer}. "
            "Den ekte basen er bare lest som bytes."
        )
        if ekte_foer != ekte_etter:
            return 1
    if foer != etter:
        return 1
    alle = tall[False] + tall[True]
    return 0 if alle["stoppet"] == 0 and alle["uten tekst"] == 0 else 3


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Stopp as stopp:
        print(f"Stoppet: {stopp}.")
        sys.exit(2)
