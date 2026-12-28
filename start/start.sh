#!/bin/bash
# Story 3.5a: start med dobbeltklikk med uv, uten Docker (gruppens svar
# 23.10 kl. 16:16 og 16:37). Startes av «Start demoen.command» og «Start den
# ekte versjonen.command» i rota, med demo eller ekte. Skrevet for bash 3.2,
# som macOS har.
#
# Webserveren startes med waitress bare på 127.0.0.1:8000, aldri med debug,
# og aldri med src/app.py som skript, som var med debug=True til 8.20c
# (U76) og bruker Flasks egen server. Nøkkelen vises
# aldri og skrives bare til .env.
#
# Story 8.47 (gruppens svar 13.12 kl. 21:55, 14.12 kl. 00:12 og 00:28):
# vinduet spør ikke om noe, utenom nøkkelen fra EODHD første gang, og venter
# bare på Enter etter en feil. Mac henter ikke Gemma (svaret kl. 00:28), og
# adressen er fortsatt http://127.0.0.1:8000 (spørsmål 7 i spesifikasjonen).
#
# OSE_START_SVAR_JA=1 venter ikke på Enter (CI). OSE_START_UTEN_NETTLESER=1
# åpner ingen nettleser (CI). OSE_START_UTEN_INSTALLASJON=1 installerer
# ikke uv (testene).

set -u

ADRESSE="http://127.0.0.1:8000"
# Story 8.47 (tillegget 14.12 kl. 01:44): tiden første gang, fra nøkkelen er
# limt inn til appen er åpen i nettleseren. Gruppens svar 14.12 kl. 18:35:
# ca. 8 minutter (7 målt i installasjonstesten på Windows med Gemma, pluss ca.
# 1 minutt for hentingen av kursene). Ikke målt på Mac.
FOERSTE_GANG_TID='ca. 8 minutter'
VERSJON="${1:-demo}"
SVAR_JA="${OSE_START_SVAR_JA:-}"
UTEN_NETTLESER="${OSE_START_UTEN_NETTLESER:-}"
# 3.5e: den andre versjonen fra mappa kjører fortsatt mens uv sync går.
ANDRE_VERSJON=""
# Forprøven 24.10 (funn 4): Python skriver æ, ø og å som UTF-8, også når
# utskriften går til en fil.
export PYTHONIOENCODING=utf-8

vent_paa_enter() {
    if [ "$SVAR_JA" != "1" ]; then
        read -r -p "Trykk Enter for å lukke vinduet. " _
    fi
}

stopp() {
    echo
    echo "Noe gikk galt: $1"
    echo "Står det fortsatt fast, er det mer hjelp under «Start med dobbeltklikk» i docs/hjelp.md i mappa."
    vent_paa_enter
    exit 1
}

svarer() {
    curl -fsS --max-time 2 -o /dev/null "$ADRESSE/" 2>/dev/null
}

# Svarer noe på porten, uansett hva (gjennomgangen, BH16 og ECH7). Med
# /dev/tcp i bash, så en manglende curl ikke ser ut som en opptatt port
# (spesifikasjonen 3.5d).
opptatt() {
    (exec 3<>/dev/tcp/127.0.0.1/8000) 2>/dev/null
}

# Forprøven 24.10 (funn 7, gruppens svar kl. 12:04): den andre versjonen av
# OSE Signal kjennes på kommandolinja fra skriptene, med waitress-serve,
# --listen=127.0.0.1:8000 og app:app. Alt annet stoppes aldri.
er_ose_signal() {
    case " $1 " in *" --listen=127.0.0.1:8000 "*) ;; *) return 1 ;; esac
    case " $1 " in *" app:app "*) ;; *) return 1 ;; esac
    # Gjennomgangen av 3.5d (BH3, ECH2): bare waitress-serve fra .venv i denne
    # mappa, så en annen app med app:app på porten aldri stoppes.
    for mappe in "$(pwd -P)" "$PWD"; do
        case " $1 " in *" $mappe/.venv/bin/waitress-serve "*) return 0 ;; esac
    done
    return 1
}

# Prosessene som lytter på port 8000. Uten lsof er de ukjente.
lyttere() {
    lsof_sti="$(command -v lsof 2>/dev/null)"
    [ -n "$lsof_sti" ] || { [ -x /usr/sbin/lsof ] && lsof_sti=/usr/sbin/lsof; }
    [ -n "$lsof_sti" ] || return 0
    "$lsof_sti" -nP -iTCP:8000 -sTCP:LISTEN -t 2>/dev/null | sort -u
}

# Gruppens svar 24.10 kl. 20:00 (3.5e): før uv sjekkes porten, og et annet
# program stopper skriptet der. Den andre versjonen fra mappa stoppes først
# rett før webserveren, med stopp som argument, så den kjører videre hvis skriptet stopper før det, for eksempel fordi uv eller
# uv sync feiler. Feiler hentingen, starter appen likevel, og da stoppes den.
frigjoer_porten() {
    opptatt || return 0
    ider="$(lyttere)"
    # Gjennomgangen av 3.5d (ECH4): lytteren stoppet av seg selv i mellomtiden.
    if [ -z "$ider" ] && ! opptatt; then return 0; fi
    fremmede=""
    for id in $ider; do
        if ! er_ose_signal "$(ps -p "$id" -o command= 2>/dev/null)"; then
            navn="$(ps -p "$id" -o comm= 2>/dev/null)"
            # Gjennomgangen av 3.5d (BH7): prosessen er borte, eller er en annen brukers.
            [ -n "$navn" ] || navn="et program skriptet ikke fant navnet på"
            fremmede="$fremmede, ${navn##*/} (prosess $id)"
        fi
    done
    if [ -z "$ider" ] || [ -n "$fremmede" ]; then
        hvem="${fremmede#, }"
        [ -n "$hvem" ] || hvem="et program skriptet ikke fant navnet på"
        stopp "et annet program svarer allerede på $ADRESSE, og det er ikke OSE Signal fra denne mappa. Programmet er $hvem. Skriptet stopper aldri andre programmer. Er det demoen eller appen i Docker, stopper du den med docker compose --profile demo down i et terminalvindu i mappa med koden. Ellers lukker du programmet. Dobbeltklikk så på nytt."
    fi
    if [ "${1:-}" != "stopp" ]; then
        prosesser="$(echo $ider)"
        echo "Den andre versjonen av OSE Signal kjører allerede på $ADRESSE (prosess ${prosesser// /, }). Den stoppes rett før denne starter appen, så den kjører videre hvis skriptet stopper før det."
        ANDRE_VERSJON=1
        return 0
    fi
    for id in $ider; do
        echo "Den andre versjonen av OSE Signal (prosess $id) stoppes nå, så denne kan starte."
        kill "$id" 2>/dev/null
    done
    i=0
    while opptatt && [ $i -lt 30 ]; do
        sleep 1
        i=$((i + 1))
    done
    if opptatt; then
        stopp "porten $ADRESSE ble ikke ledig etter 30 sekunder. Lukk vinduet der den andre versjonen kjører, og dobbeltklikk på nytt."
    fi
    echo "Den andre versjonen er stoppet, og porten er ledig."
}

# Story 8.47 (tillegget 14.12 kl. 01:44): nøkkelen vises som stjerner, som på
# Windows. Ett tegn om gangen, uten ekko. Tilbaketasten sletter, og
# kontrolltegn, som Ctrl+V i Terminal, tas ikke med. Nøkkelen skrives
# aldri ut, bare en stjerne per tegn.
les_noekkel() {
    noekkel=""
    while IFS= read -r -s -n1 tegn; do
        [ -z "$tegn" ] && break
        case "$tegn" in
            $'\177'|$'\b')
                [ -z "$noekkel" ] && continue
                noekkel="${noekkel%?}"
                printf '\b \b'
                continue
                ;;
            $'\033')
                # Gjennomgangen 14.12, BL11: resten av en escape-sekvens,
                # som «[200~» og «[201~» fra «bracketed paste», tas ikke med.
                while IFS= read -r -s -n1 tegn; do
                    case "$tegn" in ''|[A-Za-z~]) break ;; esac
                done
                [ -z "$tegn" ] && break
                continue
                ;;
            [[:cntrl:]])
                continue
                ;;
        esac
        noekkel+=$tegn
        printf '*'
    done
    echo
}

# Story 8.47, T2 (gruppens svar 14.12, «Sjekk med /api/user»): nøkkelen
# sjekkes med /api/user, som er gratis, gjennom hent_kvote i fetch_prices.py
# (AD-2), før den lagres. Nøkkelen går til kommandoen i miljøet, aldri på
# kommandolinja, og utskriften går til loggfila. Gir 0 (godtatt), 5 (avvist
# med 401 eller 403) eller en annen kode (kunne ikke sjekkes).
sjekk_noekkel() {
    mkdir -p "${LOGG%/*}"
    {
        echo "=== $(date '+%Y-%m-%d %H:%M:%S') Sjekker nøkkelen hos EODHD ==="
        EODHD_API_KEY="$1" uv run python src/sjekk_noekkel.py
    } >>"$LOGG" 2>&1
}

aapne() {
    if [ "$UTEN_NETTLESER" != "1" ]; then
        open "$1" 2>/dev/null || xdg-open "$1" 2>/dev/null || true
    fi
}

# Gruppens svar 14.12 kl. 18:35 (installasjonstesten, rådet anbefalte det):
# eodhd.com åpnes etter 15 sekunder, så boksen kan leses først. Uten
# nettleser (testene og CI) ventes det ikke.
PAUSE_FOER_EODHD=15
aapne_etter_pause() {
    if [ "$UTEN_NETTLESER" != "1" ]; then
        sleep "$PAUSE_FOER_EODHD"
        aapne "$1"
    fi
}

# Til mappa skriptet ligger i, uansett hvor det ble startet fra.
cd "$(dirname "$0")/.." || stopp "fant ikke mappa til appen. Pakk ut ZIP-fila på nytt, og dobbeltklikk på nytt."

# Story 8.47 (gruppens svar 14.12 kl. 01:47): vinduet viser korte linjer med
# vanlige ord. Det tekniske fra uv sync, demoen og hentingen går til
# loggfila, og webserveren skriver til sin egen. Feiler noe, sier vinduet
# det med én linje og stien til loggfila.
LOGG="$PWD/data/start.log"
LOGG_WEB="$PWD/data/webserver.log"

# Story 8.57 (gruppens svar 28.12 kl. 12:22 og 16:01), som i start.ps1:
# KODE_BARE_INDEKSEN og KODE_BARE_TATT_INN i src/fetch_prices.py. Kursene er
# hentet: bare hovedindeksen mangler, eller bare en aksje som ble fulgt etter
# kveldens henting.
KODE_BARE_INDEKSEN=3
KODE_BARE_TATT_INN=4

# Kjører kommandoen med utskriften i loggfila, og viser bare «‹tekst› …» med
# «ferdig», «ferdig, men hovedindeksen mangler» eller «feilet». Gir koden
# kommandoen gikk ut med.
kjoer_steg() {
    tekst=$1
    shift
    printf '%s … ' "$tekst"
    mkdir -p "${LOGG%/*}"
    {
        echo "=== $(date '+%Y-%m-%d %H:%M:%S') $tekst: $* ==="
        "$@"
    } >>"$LOGG" 2>&1
    steg_kode=$?
    case "$steg_kode $*" in
        "0 "* | "$KODE_BARE_TATT_INN "*/fetch_prices.py) echo "ferdig" ;;
        "$KODE_BARE_INDEKSEN "*/fetch_prices.py) echo "ferdig, men hovedindeksen mangler" ;;
        *) echo "feilet" ;;
    esac
    return "$steg_kode"
}

if [ "$VERSJON" = "demo" ]; then
    echo "OSE Signal: demoen, med oppdiktede selskaper og kurser."
else
    echo "OSE Signal: den ekte versjonen, med kurser fra EODHD."
fi
echo "Vinduet må være åpent mens appen kjører. Stopp appen ved å lukke vinduet, eller med Ctrl+C."
echo

# Gruppens svar 23.10 kl. 23:31 (b): i en mappe med .git, en klon, stopper
# den ekte versjonen før uv, .env og hentingen, også på main, så et
# dobbeltklikk i en klon aldri henter med gruppens nøkkel. En ZIP-fil har
# ingen .git. Erstatter vernet «bare fra main» (VG1 og ECH9).
if [ "$VERSJON" = "ekte" ] && [ -e .git ]; then
    stopp "mappa har .git (en klon av repoet eller et eget git-repo), og der starter ikke den ekte versjonen. Last ned en egen kopi med «Download ZIP» på GitHub, pakk den ut, og bruk din egen nøkkel fra EODHD. Demoen kan startes herfra."
fi

# Porten før uv og hentingen (forprøven 24.10, funn 7): et annet program
# stopper skriptet her. Den andre versjonen stoppes rett før webserveren (3.5e).
frigjoer_porten sjekk

# uv: på PATH, i .local/bin i brukermappa, eller installert nå, uten
# spørsmål (story 8.47).
if ! command -v uv >/dev/null 2>&1 && [ -x "$HOME/.local/bin/uv" ]; then
    PATH="$HOME/.local/bin:$PATH"
fi
if ! command -v uv >/dev/null 2>&1; then
    echo "Appen trenger uv, som installerer Python og pakkene appen bruker."
    if [ "${OSE_START_UTEN_INSTALLASJON:-}" = "1" ]; then
        stopp "uv er ikke installert, og OSE_START_UTEN_INSTALLASJON=1 lar ikke vinduet installere den."
    fi
    echo "uv er ikke installert, så den installeres nå med den offisielle installasjonen fra astral.sh, i brukermappa di."
    curl -LsSf https://astral.sh/uv/install.sh | sh || stopp "installasjonen av uv feilet. Sjekk at maskinen er koblet til nettet, og dobbeltklikk på nytt."
    PATH="$HOME/.local/bin:$PATH"
    command -v uv >/dev/null 2>&1 || stopp "uv ble ikke funnet etter installasjonen. Lukk vinduet og dobbeltklikk på nytt."
fi

kjoer_steg "Installerer appen" uv sync
if [ $? != 0 ]; then
    # Gjennomgangen av 3.5e (BH, ECH): den andre versjonen kan holde filer i
    # .venv åpne, og da er nettet feil grunn.
    [ -z "$ANDRE_VERSJON" ] || stopp "Installasjonen av appen feilet, fordi den andre versjonen av OSE Signal kjører fra denne mappa. Lukk vinduet der den kjører, og dobbeltklikk på nytt. Loggfila: $LOGG"
    stopp "Installasjonen av appen feilet. Sjekk at maskinen er koblet til nettet, og dobbeltklikk på nytt. Loggfila: $LOGG"
fi

if [ "$VERSJON" = "demo" ]; then
    kjoer_steg "Lager demodataene" uv run python src/demo.py || stopp "Demodataene kunne ikke lages. Lukk andre vinduer der demoen kjører, og dobbeltklikk på nytt. Loggfila: $LOGG"
    export OSE_DEMO=1
else
    unset OSE_DEMO
    [ -f .env ] || cp .env.example .env
    if ! grep -q '^EODHD_API_KEY=[^[:space:]]' .env; then
        # Story 8.47, tillegget 14.12 kl. 01:44 (rådet anbefalte det): boksen med de
        # tre stegene ordrett, som på Windows, før nettleseren åpner EODHD, og
        # spørsmålet rett under. Dashbordet åpnes direkte (sjekket 14.12).
        strek="========================================================================"
        echo
        echo "$strek"
        echo "1. Lag en gratis konto, eller logg inn."
        echo "2. Kopier «API token» med kopiknappen på https://eodhd.com/cp/dashboard."
        # Gruppens svar 14.12 kl. 02:05 (spørsmål 11): Cmd+V limer inn i Terminal.
        echo "3. KOM TILBAKE TIL DETTE VINDUET og lim inn nøkkelen: høyreklikk eller Cmd+V, og trykk Enter."
        echo "Nettleseren åpner eodhd.com om 15 sekunder."
        echo "$strek"
        aapne_etter_pause "https://eodhd.com/cp/dashboard"
        # T2 i gjennomgangen 14.12 (gruppens svar 14.12): avviser EODHD
        # nøkkelen med 401 eller 403, spør vinduet igjen uten å lagre. Kan den
        # ikke sjekkes, lagres den som før, og vinduet sier det kort.
        while :; do
            printf '%s' "Lim inn nøkkelen her og trykk Enter: "
            les_noekkel
            noekkel="${noekkel//[[:space:]]/}"
            [ -n "$noekkel" ] || stopp "ingen nøkkel ble limt inn. Dobbeltklikk på nytt, og lim inn nøkkelen når vinduet spør."
            sjekk_noekkel "$noekkel"
            sjekk=$?
            [ "$sjekk" = 5 ] || break
            echo "EODHD godtok ikke nøkkelen. Lim den inn på nytt."
        done
        [ "$sjekk" = 0 ] || echo "Nøkkelen kunne ikke sjekkes hos EODHD nå, så den lagres uten sjekk."
        # Bare eieren kan lese .env.ny, som blir .env (gjennomgangen, BH6).
        (umask 077 && grep -v '^EODHD_API_KEY=' .env > .env.ny)
        printf 'EODHD_API_KEY=%s\n' "$noekkel" >> .env.ny
        mv .env.ny .env
        unset noekkel
        # Tillegget kl. 01:44: takke-setningen, uten Gemma på Mac (svaret kl. 00:28).
        echo "Takk! Nøkkelen er lagret. Nå installeres resten av appen. Første gang tar det $FOERSTE_GANG_TID. Du trenger ikke gjøre noe. OSE Signal åpnes av seg selv i nettleseren når den er klar."
    fi
    kjoer_steg "Henter kursene, regner signalet og lager KI-tekst" uv run python src/fetch_prices.py
    kode=$?
    [ "$kode" = 0 ] || [ "$kode" = "$KODE_BARE_INDEKSEN" ] || [ "$kode" = "$KODE_BARE_TATT_INN" ] || echo "Kursene ble ikke hentet. Appen åpnes likevel, med det som er hentet før. Loggfila: $LOGG"
fi

# 3.5e: den andre versjonen stoppes først nå. Svarer et annet program på
# porten nå, stoppes det ikke, og vinduet sier hva man gjør.
frigjoer_porten stopp

echo "Åpner OSE Signal …"
mkdir -p "${LOGG_WEB%/*}"
# Forprøven 24.10 (funn 6): 8 tråder, så waitress ikke skriver «Task queue depth».
PYTHONPATH=src uv run waitress-serve --listen=127.0.0.1:8000 --threads=8 app:app 2>"$LOGG_WEB" &
server=$!
trap 'kill "$server" 2>/dev/null' EXIT
# Gjennomgangen (BH5, ECH8): Ctrl+C og et lukket vindu stopper også skriptet.
trap 'exit 130' INT TERM HUP

klar=0
i=0
while [ $i -lt 120 ]; do
    kill -0 "$server" 2>/dev/null || break
    if svarer; then klar=1; break; fi
    sleep 1
    i=$((i + 1))
done
[ "$klar" = 1 ] || stopp "appen svarte ikke etter 2 minutter. Lukk vinduet og dobbeltklikk på nytt. Loggfila: $LOGG_WEB"

echo
# T7 i gjennomgangen 14.12 (gruppens svar 14.12, «Linja tilbake på Mac»):
# adressen står som før 8.47, fordi Terminal kanskje ikke kan trykke på
# lenken under, og http://127.0.0.1:8000 virker alltid på Mac.
echo "Appen kjører på $ADRESSE."
echo "Lukk dette vinduet, eller trykk Ctrl+C, for å stoppe den."
aapne "$ADRESSE"
# Story 8.47 (gruppens tekst 14.12 kl. 00:12): lenken uten adressen, som en
# lenke med tekst (OSC 8), etter nettleseren.
printf '\033]8;;%s\033\\%s\033]8;;\033\\\n' "$ADRESSE" "Trykk her for å åpne OSE Signal"
wait "$server"
kode=$?
# Gjennomgangen (BH2, VG2): stopper appen av seg selv, står beskjeden.
[ "$kode" = 0 ] || stopp "appen stoppet med kode $kode. Startet du demoen eller den ekte versjonen i et annet vindu, er det den som kjører nå, og dette vinduet kan lukkes. Ellers står grunnen i loggfila $LOGG_WEB: lukk vinduet og dobbeltklikk på nytt."
