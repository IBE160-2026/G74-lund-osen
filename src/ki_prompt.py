"""Prompten til modellen - story 10.2, FR-603, FR-605, NFR-05, NFR-06.

Promptversjonen lagres med hver tekst (FR-605). Endres teksten under, eller
reglene den gir modellen, faar den en ny versjon, saa eksempelsettet ikke
blir flere systemer som ser ut som ett. En test binder teksten til
versjonen med en sha256.

Prompten sier at fortegnet for interessen foelger dagens kursendring og ikke
volumet. Det er laerdommen fra Gemma i C-med i malinger.md §19, der teksten
sa at interessen var negativ fordi volumet var lavt.

Prompten bruker ingen tall kontrollen i FR-603 ville stoppe hvis modellen
gjentok dem: fortegnene beskrives med ord, og antallet aksjer i maalingen
nevnes ikke (gjennomgangen av PR E). Bare regelens faste tall (50 og 20)
staar der.

Versjon 2 (gruppens beslutning 16.10 kl. 22:33): i proevekjoeringen
(malinger.md §32) stoppet punkt 4 i kontrollen 9 av 15 tekster, paa
«skyldes» og «indikerer», ogsaa der ordet bare forklarte regelen. Prompten
ber derfor modellen forklare regelen med «fordi». Kontrollen ble ikke endret
i versjon 2.

Versjon 3 (story 10.2e, gruppens svar 21.10 kl. 22:57 og 23:51 og 24.10 kl.
15:50 og 16:15): opplysningene har ogsaa dagene, hovedindeksen, antallene
fra boersometeret og bransjen, og reglene forklarer dem med ord. Teksten
kan vise til tallene paa siden uten aa gjenta dem. Prompten nevner fortsatt
bare regelens faste tall, saa en modell som gjentar den, ikke stoppes av
punkt 2 i kontrollen.

Versjon 3 rettet (gruppens svar 24.10 kl. 21:49, malinger.md §43): én sjekk
omtales med navnet, «ingen sjekk» brukes bare naar styrken er 0, hver sjekk
beskrives slik fortegnet er, og «minst» om dagene brukes bare med merket, og
da alltid. Versjonen staar som 3, fordi versjon 3 ikke var flettet.

Versjon 3, tredje forsoek (gruppens svar 24.10 kl. 23:23, malinger.md §44):
modellen faar ferdig ordlyd for dagene, laget her av dagene og merket, og
nevner dagene bare med den, ordrett. «Minst» staar bare i ordlyden, ikke i
reglene. Kontrollen i FR-603 bruker den samme ordlyden (ordlyd_for_dagene),
saa prompten og kontrollen ikke kan si ulikt (tatt ut i fjerde forsoek). Ordlyden, og koden som velger
den og setter prompten sammen, er med i avtrykket (gjennomgangen 25.10, VG2).

Versjon 3, fjerde forsoek (gruppens svar 25.10 kl. 00:50 og 00:51,
malinger.md §46): modellen faar ikke dagene og nevner dem ikke. Ordlyden fra
tredje forsoek er tatt ut, og reglene sier at teksten ikke sier hvor lenge
signalet har vart. Appen skriver dagene selv, under KI-teksten paa
aksjesiden (setning_om_dagene i dagene.py). Versjonen staar som 3, og
avtrykket dekker reglene, merket og lag_prompt.

Versjon 3, grunnen i prompten (story 10.2f, gruppens svar 25.10 kl. 18:34
og 18:35): siden sier ikke lenger «for første gang» (svaret kl. 12:12 a), saa
grunnen er «Siden sier under teksten hvor lenge signalet har vart.» Regelen
for modellen staar. Versjonen staar som 3, og det er et unntak fra regelen
om ny versjon oeverst: ingen tekst i ose.db var laget med versjon 3 ennaa.
Avtrykket er satt paa nytt, og demotekstene og proevekjoeringen
(malinger.md §47) er laget paa nytt, saa alle tekster med versjon 3 i ose.db
og i demoen er laget med samme prompt. Tekstene med versjon 3 i
proevekjoeringene foer §47 (§43-§46) og i historikken til
demo_ki_tekster.json er laget med den gamle grunnen (gjennomgangen, BH1).

Versjon 3, regelen for retningen Ingen (story 10.2g, gruppens svar 25.10
kl. 19:54 og 19:56): modellen skrev «Signalet er Ingen, fordi ...» (BH10),
saa reglene sier at teksten skal si at signalet ikke har noen retning naar
retningen er Ingen. Rekkefoelgen paa sjekkene (BH11) staar aapen. Versjonen
staar som 3 av samme grunn som i 10.2f: ingen tekst i ose.db var laget med
versjon 3 ennaa. Avtrykket er satt paa nytt, og demotekstene og
proevekjoeringen (malinger.md §48) er laget paa nytt. Tekstene med versjon 3
i §43-§47 er laget uten regelen. Fra 10.2g har hver rad i
demo_ki_tekster.json ogsaa avtrykket av prompten (demo_ki.py), saa en
demotekst fra en annen prompt med samme versjon avvises.

Versjon 3, ordstillingen og rekkefoelgen (story 10.2h, gruppens svar 25.10
kl. 20:54): modellen skrev «fordi trenden ga ikke utslag» (BH10 i 10.2g) og
nevnte ikke alltid sjekkene i fast rekkefoelge (BH11 i 10.2f). Reglene har
to linjer til, med raadets ordlyd: «ikke» foran verbet etter «fordi», og
sjekkene i rekkefoelgen trend, bevegelse og interesse. Versjonen staar som 3
av samme grunn som i 10.2f: ingen tekst i ose.db var laget med versjon 3
ennaa. Avtrykket er satt paa nytt, og demotekstene og proevekjoeringen
(malinger.md §49) er laget paa nytt. Tekstene med versjon 3 i §43-§48 er
laget uten de to linjene. KI-loggen i basen faar ikke promptens avtrykk
(svaret b, BH5 i 10.2g): fra hentingen mandag 26.10, naar ose.db faar
tekster med versjon 3, gir enhver endring i prompten en ny versjon, og
unntaket fra 10.2f-10.2h gjelder ikke lenger.

Versjon 4 (story 10.2i, gruppens svar 5.11 kl. 16:05): alle 75 tekstene
i uka 29.10-04.11 gjentok regelforklaringen, og ingen nevnte hovedindeksen,
bransjen eller antallene, selv om grunnlaget har dem (spec-10-4-loggdelen.md).
Reglene har én linje til, foran linja om at hovedindeksen og bransjen ikke
forklarer signalet: i tillegg til sjekkene skal teksten si med ord hvordan
dagen var rundt aksjen, ut fra hovedindeksen, bransjen og antallene som steg
og falt. Alle andre regler staar, og grunnlaget, kontrollen (FR-603) og
vakta (NFR-06) er ikke endret. Versjonen er 4, fordi ose.db har tekster med
versjon 3 (svaret 25.10 kl. 20:54 b).

Versjon 4 rettet (gjennomgangen av 10.2i, ECH1 og BH3): linja krevde
hovedindeksen og bransjen ogsaa naar feltet mangler, mot linjene over om at
teksten ikke sier noe om et felt som mangler. Linja sier naa «når feltet står
i opplysningene». Versjonen staar som 4, fordi ingen tekst i ose.db er laget
med versjon 4 ennaa, og avtrykket, demotekstene og proevekjoeringen
(malinger.md §54) er laget paa nytt.

Versjon 4, appen skriver dagen (gruppens svar 5.11 kl. 19:13 og 23:36, BH6
og BH7 i PR #113): grunnlaget har ikke lenger bransjen og antallene, men
retningen paa aksjen selv (ki_grunnlag.py), og linja om hvordan dagen var
rundt aksjen er tatt ut. Appen skriver hovedindeksen, bransjen og antallene
selv under teksten (setning_om_samme_dag i dagene.py). Versjonen staar som 4,
fordi versjon 4 ikke er flettet og ingen tekst i ose.db har versjon 4, som
unntaket i 10.2f-10.2h foer versjon 3 var i bruk. Avtrykket og demotekstene
er laget paa nytt.

Versjon 4, ordlyden om hovedindeksen (gruppens svar 5.11 kl. 19:13): modellen
faar ferdig ordlyd, laget her av grunnlaget (ordlyd_om_hovedindeksen), om
aksjen gikk samme vei som hovedindeksen eller motsatt, som ordlyden for
dagene i tredje forsoek av versjon 3. Ordlyden er en hel setning, saa den
ikke settes inn i en annen setning, slik ordlyden for dagene ble (§44). Den
gis bare naar baade aksjen og hovedindeksen steg eller falt, og reglene sier
at teksten bruker den ordrett eller ikke sier noe om hovedindeksen.
Kontrollen i FR-603 bruker den samme funksjonen. Ordlyden og funksjonen er
med i avtrykket (VG2 i 10.2e). Versjonen staar som 4, av samme grunn som over.

Versjon 4, gjennomgangen av svarene (BH8, ECH5): linja om hovedindeksen sa
«Mangler feltet, skal du ikke si noe om hovedindeksen», som kunne leses som at
teksten kan nevne den naar feltet er der. Den sier naa at feltet er med for
ordlyden, og linja om aksjen har forbeholdet om at feltet kan mangle.
Versjonen staar som 4, av samme grunn som over.

Versjon 5 (story 10.9, gruppens svar 06.11 kl. 20:35, 20:38 og 22:05, og
07.11 kl. 08:58): KI-teksten gjentok bare navnene paa sjekkene (U82 i
docs/ux-logg.md). Reglene ber om én setning per sjekk, i rekkefoelgen trend,
bevegelse og interesse, som sier med vanlige ord hva sjekken maaler og hva
den ga, med én form for hvert fortegn og «fordi» etter utslaget, som
regelen fra versjon 2, og saa én setning om de tre moenstrene appen har regnet ut
(moenstrene.py), med tallene fra opplysningene og formene under. Modellen
finner aldri moenstre selv, og sier ikke hva de betyr for kursen videre.
Ordlyden om hovedindeksen staar som i versjon 4, og setningen om moenstrene
er det eneste andre stedet teksten kan nevne hovedindeksen. Alle andre regler
staar. Versjonen er 5, fordi versjon 4 er flettet, og fra hentingen 26.10 gir
enhver endring i prompten en ny versjon (versjon 3 over). ose.db hadde ingen
tekst med versjon 4 da versjon 5 ble laget (lest 07.11): de foerste kommer med
hentingen 09.11.

Versjon 5, gjennomgangen av 10.9 (BH7): appens setninger staar over teksten i
rammen «Signalet forklart», saa to linjer i reglene sier «over teksten», ikke
«under». Versjonen staar som 5, fordi versjon 5 ikke er flettet og ingen tekst
i ose.db har versjon 5, som i 10.2i. Avtrykket, demotekstene og
proevekjoeringen (malinger.md §56) er laget paa nytt.

Versjon 6 (story 10.10, gruppens svar 10.11 kl. 16:18): kortere setninger,
og tall som er 0 tas ikke med. Brukertesten 10.11 fant at testpersonen ikke
forsto alt (docs/brukertest.md, «Funnene»). Formen for bevegelsen er kortere,
hvert moenster faar sin egen korte setning, og en form med tallet 0 skrives
ikke: «positivt 0» staar ikke, og er siste_5_samme_vei eller
siste_måned_skift 0, skrives ikke den setningen. Kontrollen stopper en form
for moenstrene med 0 (ki_kontroll.py). Linja om raad sier ogsaa «bør»,
«verdt å følge» og «følg med» (NFR-06). Versjonen er 6, fordi ose.db har
tekster med versjon 5 (lest 11.11 med mode=ro). Demotekstene er laget paa
nytt som eksempeltekster uten modell (ki_eksempel.py, spoersmaal 6 i
spec-10-10-rikere-ki-tekster.md), fordi Ollama ikke skulle startes.

Versjon 7 (story 10.16, gruppens svar 01.12 kl. 10:07 paa spoersmaal 7 og 8
i spec-10-16-teksten-bestaar-bare-med-formene.md): kontrollen (FR-603) lar
en tekst bestaa bare naar hver setning er en av formene, saa prompten sier
det samme. Reglene sier at teksten bare kan ha setningene i lista, ordrett,
og ingen andre. Hver form gis ordrett: de ni for sjekkene, én setning for
hver retning (versjon 6 ga ingen), merket for en egen aksje utenfor
maalingen («Grensene er ikke målt på denne aksjen.», som versjon 6 bare ga
som en bisetning), ordlyden om hovedindeksen og setningene om moenstrene.
Linjene som ba om andre setninger, er tatt ut: at forklaringen skal vaere
lett aa forstaa, «si med vanlige ord», «beskriv hver sjekk», navnet paa
sjekken og «ingen sjekk», rekkefoelgen naar flere sjekker nevnes, «skriv at
signalet ikke har noen retning», «se endringen i tabellen», «du kan forklare
regelen», og de to linjene om «fordi». Forbudene staar. Formene staar i
ki_formene.py, og reglene bygges av dem (regler), saa prompten, kontrollen
og eksempelskriveren ikke kan si ulikt. Ordlyden om hovedindeksen og
setningen om de siste 20 boersdagene er flyttet dit, og navnene staar her
som foer. Opplysningene modellen faar, er de samme. Versjonen er 7, fordi
ose.db har tekster med versjon 6 (lest 01.12 med mode=ro). Demotekstene er
laget paa nytt med Gemma (demo_ki.py), som gruppen avgjorde 11.11.

Versjon 7, gjennomgangen 01.12 (GT1-GT4): versjonen staar som 7, fordi den
ikke er flettet og ingen tekst i ose.db har versjon 7, som i 10.2i og 10.9.
Avtrykket er satt paa nytt, og demotekstene og proevekjoeringen er tatt paa
nytt. GT1: linja om feltet aksjen sier at feltet bare er med for ordlyden,
og linja om tallene sier at teksten bare har tallene i formene og ikke
nevner styrken. GT2: rekkefoelgen sies paa én maate. Reglene sier «Til
slutt» om moenstrene, og linjene under opplysningene kommer som i lista:
grensene, ordlyden om hovedindeksen og setningen om de siste 20. GT3: to
forbud som falt ut med linjene de sto i, staar igjen som rene forbud: «Ikke
bruk «skyldes» eller «indikerer»» (beslutningen 16.10 kl. 22:33) og at
teksten ikke sier at en sjekk ga et annet utslag enn opplysningene. GT4: ett
skift skrives «1 gang».

Versjon 8 (story 4.4, gruppens svar 18.12 kl. 22:45): setningene om de siste
5 boersdagene og den siste maaneden gis ferdig under opplysningene, som
setningen om de siste 20, og bare naar feltet finnes (setning_om_samme_vei og
setning_om_skift i ki_formene.py). Reglene viste formene med ‹ › ogsaa naar
feltet manglet, og formen for skift med «ganger» ogsaa for 1, saa kontrollen
stoppet «1 ganger». Linjene om «minst», «1 gang» og tall som er 0 er tatt ut,
fordi appen skriver dem. Opplysningene og kontrollen er de samme. Versjonen
er 8, fordi ose.db har tekster med versjon 7. Demotekstene er laget med
versjon 7 og staar (spec-4-4-ferdige-setninger-naar-feltet-finnes.md).

Funn fra gruppens proeve 19.12 (gruppens svar kl. 16:45 og 16:50 (2)): som
reglene for dagen nevnte reglene her alle merkelappene, ogsaa naar setningen
ikke sto under opplysningene. regler(grunnlag) nevner naa bare merkelappene
for setningene som staar der, beskriver bare moenstrene som finnes, og sier
at teksten tar med bare setningen etter kolon, aldri merkelappen. REGLER er
reglene med alle setningene. Kontrollen er den samme: den stoppet alt en
setning med merkelappen, fordi setningen ikke er en av formene. Versjonen er
fortsatt 8: main og kveldsjobben har versjon 7, saa ingen tekst i ose.db kan
ha versjon 8.
"""

import json
from collections.abc import Mapping

from ki_formene import (
    MED_RETNING,
    MERKET,
    MOTSATT_VEI,
    SAMME_VEI,
    SJEKKENE,
    UTEN_RETNING,
    ordlyd_om_hovedindeksen,
    setning_om_retningene,
    setning_om_samme_vei,
    setning_om_skift,
)

__all__ = [
    "MOTSATT_VEI",
    "ORDLYDEN",
    "PROMPTVERSJON",
    "REGLER",
    "SAMME_VEI",
    "SETNINGEN_20",
    "SETNINGEN_5",
    "SETNINGEN_MAANED",
    "UTENFOR",
    "lag_prompt",
    "ordlyd_om_hovedindeksen",
    "regler",
    "setning_om_retningene",
]

PROMPTVERSJON = "8"

_INNLEDNING = """Du skriver en kort tekst på norsk om et regelbasert signal for én aksje på Oslo Børs.
Teksten kan bare ha setningene som står under «Regler for teksten», ordrett. Du velger setningene etter opplysningene. Du skriver ingen andre setninger.

Signalet bygger på tre sjekker. Hver gir et positivt utslag, et negativt utslag eller ikke noe utslag:
- trend: om kursen ligger over eller under snittet for de siste 50 børsdagene.
- bevegelse: om dagens endring var stor sammenlignet med de siste 20 dagene.
- interesse: om det ble handlet mer enn vanlig. Fortegnet for interessen følger dagens kursendring, ikke volumet: et positivt utslag betyr stor handel på en dag kursen steg, og et negativt utslag stor handel på en dag kursen falt.
Styrken er hvor mange av sjekkene som ga utslag. Teksten nevner ikke styrken. Retningen er Positiv, Negativ, Blandet eller Ingen.
I opplysningene under står 1 for positivt utslag, -1 for negativt og 0 for ikke noe utslag.

Opplysningene sier også hvordan dagen var:
- hovedindeksen: om hovedindeksen på Oslo Børs steg, falt eller var uendret i dag. Feltet er med for ordlyden under, og teksten nevner hovedindeksen bare med den.
- aksjen: om aksjen selv steg, falt eller var uendret i dag. Feltet er bare med for ordlyden under, og teksten sier ikke selv hvordan aksjen gikk.

"""

# Gruppens svar 19.12 kl. 16:50 (2): et moenster beskrives bare naar feltet
# finnes, og avsnittet staar bare naar minst ett gjoer det.
_MOENSTRENE = "Opplysningene kan også ha tre mønstre appen har regnet ut av signalene som er lagret. Et mønster mangler når det er for få dager:\n"
_MOENSTER_20 = "- siste_20_vurdert, siste_20_positiv, siste_20_negativ, siste_20_blandet og siste_20_ingen: hvor mange av de siste 20 børsdagene signalet ble vurdert, og hvor mange av dem retningen var Positiv, Negativ, Blandet og Ingen.\n"
_MOENSTER_5 = "- siste_5_kunne_telles og siste_5_samme_vei: hvor mange av de siste 5 børsdagene som kunne telles, og hvor mange av dem aksjen gikk samme vei som hovedindeksen.\n"
_MOENSTER_MAANED = "- siste_måned_skift: hvor mange ganger retningen skiftet den siste måneden. Står siste_måned_merke med «minst», mangler noen dager, og antallet er det minste det kan være.\n"

# Forbudene ber ikke om noen setning. Gjennomgangen av versjon 7 (GT1, GT3):
# tallene er bare de i formene, styrken nevnes ikke, og forbudene mot
# «skyldes» og «indikerer» (beslutningen 16.10 kl. 22:33) og mot et annet
# utslag enn opplysningene staar som rene forbud.
# Versjon 8 (story 4.4): linja om tall som er 0 er tatt ut, fordi appen bare
# gir setningene for moenstrene naar tallet ikke er 0.
_FORBUDENE = """- De eneste tallene i teksten er de som står i setningene over og under opplysningene. Ikke nevn styrken, kurser, prosenter eller andre tall, og skriv ikke utslagene som tall.
- Ikke si at en sjekk ga utslag når den ikke ga det, eller at den ga et annet utslag enn det som står i opplysningene.
- Ikke bruk «skyldes» eller «indikerer».
- Mønstrene sier bare hva som har skjedd. Ikke si hva de betyr for kursen videre, ikke sammenlign tallene med hverandre, og ikke finn mønstre selv. Ikke bruk ordene «mønster», «tendens», «pleier», «gjentar seg» eller «oftere».
- Ikke si noe om bransjen, børsen eller hvor mange aksjer som steg eller falt. Appen skriver det selv over teksten.
- Hovedindeksen og bransjen er ikke en del av regelen. Ikke si at de forklarer signalet.
- Ikke si hvor lenge signalet har vart, om det er nytt, eller om det er første gang. Siden sier over teksten hvor lenge signalet har vart.
- Ikke gi råd om å kjøpe, selge eller holde, ikke skriv «bør», «verdt å følge» eller «følg med», og ikke si noe om hva som vil skje.
- Ikke gjett på årsaker, som nyheter, resultater eller kontrakter.
"""


# Story 10.16 (gruppens svar 01.12 kl. 10:07, spoersmaal 7): merket gis ordrett,
# paa en egen linje under opplysningene, som ordlyden om hovedindeksen.
UTENFOR = f"\nSetningen om grensene: {MERKET}\n"

# Story 10.2i (gruppens svar 5.11 kl. 19:13): linja ordlyden om hovedindeksen
# staar paa i prompten. Setningene staar i ki_formene.py.
ORDLYDEN = "\nOrdlyden om hovedindeksen: {ordlyd}\n"

# Story 10.10: Gemma skrev alle fire retningene i formen for moenster 1, ogsaa
# med 0 og med tall som ikke sto i opplysningene (11.11). Appen gir derfor
# setningen ferdig, som ordlyden om hovedindeksen (setning_om_retningene i
# ki_formene.py), og kontrollen leser den som foer.
SETNINGEN_20 = "\nSetningen om de siste 20 børsdagene: {setning}\n"

# Story 4.4 (versjon 8): de to andre moenstrene gis ferdige paa samme maate,
# bare naar feltet finnes og tallet ikke er 0, med «minst» og «1 gang» fra
# ki_formene.py. Kontrollen sammenligner med de samme funksjonene.
SETNINGEN_5 = "\nSetningen om de siste 5 børsdagene: {setning}\n"
SETNINGEN_MAANED = "\nSetningen om den siste måneden: {setning}\n"


def merkelapp(linje: str) -> str:
    """Merkelappen foran en ferdig setning: det som står før kolon."""
    return linje.strip().split(": ", 1)[0]


def _oppramsing(deler: list[str]) -> str:
    return deler[0] if len(deler) == 1 else ", ".join(deler[:-1]) + " og " + deler[-1]


def regler(grunnlag: Mapping[str, object] | None = None) -> str:
    """Reglene til modellen (versjon 8), bygget av formene i ki_formene.py:
    teksten kan bare ha setningene i lista, og hver av dem staar ordrett.
    Setningene med tall for moenstrene staar ferdige under opplysningene.

    Gruppens svar 19.12 kl. 16:50 (2), som for dagen: med et grunnlag nevner
    reglene bare merkelappene for setningene som staar under opplysningene i
    denne prompten, beskriver bare moenstrene som finnes, og sier at teksten
    tar med bare setningen etter kolon. Uten grunnlag: reglene med alle
    setningene (REGLER)."""
    alle = grunnlag is None
    g: Mapping[str, object] = grunnlag or {}
    sjekkene = "".join(
        f"  - {navn} 1: «{former[1]}» -1: «{former[-1]}» 0: «{former[0]}»\n" for navn, former in SJEKKENE.items()
    )
    retningene = " ".join(
        f"{retning.capitalize()}: «{MED_RETNING.format(retning=retning)}»"
        for retning in ("positiv", "negativ", "blandet")
    )
    beskrevet = [
        beskrivelse
        for beskrivelse, finnes in (
            (_MOENSTER_20, "siste_20_vurdert" in g),
            (_MOENSTER_5, "siste_5_kunne_telles" in g or "siste_5_samme_vei" in g),
            (_MOENSTER_MAANED, "siste_måned_skift" in g),
        )
        if alle or finnes
    ]
    moenstrene = [
        merkelapp(linje)
        for linje, setning in (
            (SETNINGEN_20, setning_om_retningene(g)),
            (SETNINGEN_5, setning_om_samme_vei(g)),
            (SETNINGEN_MAANED, setning_om_skift(g)),
        )
        if alle or setning
    ]
    grensene = alle or bool(g.get("merke"))
    ordlyd = alle or ordlyd_om_hovedindeksen(g) is not None
    tekst = (
        _INNLEDNING
        + (_MOENSTRENE + "".join(beskrevet) + "\n" if beskrevet else "")
        + "Regler for teksten:\n"
        + "- Teksten kan bare ha setningene i denne lista, ordrett, i denne rekkefølgen, og hver setning høyst én gang. "
        "Skriv ingen andre setninger, ingen innledning og ingen avslutning.\n"
        "- Først én setning for hver sjekk, i rekkefølgen trend, bevegelse og interesse, med formen for fortegnet i "
        "opplysningene:\n"
        + sjekkene
        + f"- Så én setning om retningen, etter feltet retning i opplysningene: {retningene} Ingen: «{UTEN_RETNING}»\n"
    )
    if grensene:
        tekst += (
            f"- Står «{merkelapp(UTENFOR)}:» under opplysningene, skriver du setningen etter den, ordrett og som en "
            "egen setning.\n"
        )
    else:
        tekst += "- Skriv ingenting om grensene.\n"
    if ordlyd:
        tekst += (
            f"- Om hovedindeksen kan teksten bare bruke setningen etter «{merkelapp(ORDLYDEN)}:» under "
            "opplysningene, ordrett og som en egen setning, eller ikke si noe om hovedindeksen.\n"
        )
    else:
        tekst += "- Teksten skal ikke si noe om hovedindeksen.\n"
    if moenstrene:
        lappene = _oppramsing([f"«{lapp}:»" for lapp in moenstrene])
        if len(moenstrene) == 1:
            tekst += f"- Til slutt mønstrene. Om dem kan teksten bare bruke setningen etter {lappene} under "
            tekst += "opplysningene, ordrett og som en egen setning."
        else:
            tekst += f"- Til slutt mønstrene. Om dem kan teksten bare bruke setningene etter {lappene} under "
            tekst += "opplysningene, ordrett, hver som en egen setning og i den rekkefølgen."
        if merkelapp(SETNINGEN_5) in moenstrene:
            tekst += f" {merkelapp(SETNINGEN_5)} er den eneste andre setningen som nevner hovedindeksen."
        tekst += " Skriv aldri navnet på et felt i teksten.\n"
    else:
        tekst += "- Skriv ingen setning om mønstrene. Skriv aldri navnet på et felt i teksten.\n"
    if grensene or ordlyd or moenstrene:
        tekst += (
            "- Under opplysningene står hver ferdig setning etter en merkelapp som slutter med kolon. "
            "Ta bare med setningen etter kolon, aldri merkelappen.\n"
        )
    return tekst + _FORBUDENE


REGLER = regler()


def lag_prompt(grunnlag: Mapping[str, object]) -> str:
    """Reglene for dette grunnlaget, grunnlaget som JSON, og under det
    setningen om grensene, ordlyden om hovedindeksen og setningene om de tre
    moenstrene naar de finnes, i rekkefoelgen reglene gir dem. Ingenting
    annet kommer med."""
    prompt = regler(grunnlag)
    prompt += "\nOpplysningene:\n" + json.dumps(dict(grunnlag), ensure_ascii=False, sort_keys=True) + "\n"
    if grunnlag.get("merke"):
        prompt += UTENFOR
    # Gjennomgangen av versjon 7 (GT2): i samme rekkefoelge som lista i reglene.
    ordlyd = ordlyd_om_hovedindeksen(grunnlag)
    if ordlyd:
        prompt += ORDLYDEN.format(ordlyd=ordlyd)
    setning = setning_om_retningene(grunnlag)
    if setning:
        prompt += SETNINGEN_20.format(setning=setning)
    for linje, setning in (
        (SETNINGEN_5, setning_om_samme_vei(grunnlag)),
        (SETNINGEN_MAANED, setning_om_skift(grunnlag)),
    ):
        if setning:
            prompt += linje.format(setning=setning)
    return prompt
