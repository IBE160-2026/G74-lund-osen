"""Sjekker nøkkelen til EODHD før startvinduet lagrer den - story 8.47, T2 i
gjennomgangen 14.12 (gruppens svar 14.12, «Sjekk med /api/user»), AD-2.

    uv run python src/sjekk_noekkel.py

Nøkkelen leses bare fra EODHD_API_KEY i miljøet, aldri fra kommandolinja
eller .env. Kallet til /api/user, som er gratis, går gjennom hent_kvote i
fetch_prices.py, den eneste hentefunksjonen for EODHD (AD-2), og koden er
den fra fetch_prices.py --sjekk-noekkel: 0 når EODHD godtok nøkkelen, 5 når
den ble avvist med 401 eller 403, og 6 når den ikke kunne sjekkes.

Kommandoen er en egen fil, fordi startskriptene har kommandoen for hentingen,
uv run python src/fetch_prices.py, nøyaktig én gang, og testene av
rekkefølgen i skriptene finner den på teksten.
"""

import fetch_prices

if __name__ == "__main__":
    fetch_prices.main(["--sjekk-noekkel"])
