-- 0018 - reservetekst. Story 4.4, FR-603, FR-604, FR-607, AD-7, AD-10
-- (gruppens svar 18.12.2026 kl. 22:47, i
-- spec-4-4-ferdige-setninger-naar-feltet-finnes.md).
--
-- Naar kontrollen stopper KI-teksten for en aksje eller for dagen, lager
-- hentingen en tekst etter faste regler av det samme grunnlaget
-- (ki_eksempel.py), kjoerer den gjennom den samme kontrollen og lagrer den
-- her, med det samme. Den stoppede teksten staar i ki_logg med grunnen, som
-- foer. Raden i ki_logg kan ikke endres (0005, AD-7), saa reserveteksten faar
-- sin egen tabell. Webserveren leser bare (AD-10).
--
-- Reglene er de samme som i 0005, der de gjelder:
--   1. Slaget er aksje (symbol satt) eller dag (symbol NULL).
--   2. besto = 1 uten grunn, eller besto = 0 med grunn. Teksten er alltid satt.
--   3. Én rad per emne: den unike indeksen, og en trigger med RAISE(IGNORE),
--      saa adapterens INSERT ... ON CONFLICT DO NOTHING gir 0 rader.
--   4. En rad avvises uten en rad i ki_logg for samme emne der kontrollen
--      stoppet en tekst (besto = 0 og tekst satt). Feilet modellen, finnes
--      ingen reservetekst.
--   5. To triggere avviser UPDATE og DELETE (AD-7).
--
-- dato er YYYY-MM-DD, som i ki_logg. Adapteren oversetter ved grensen.

CREATE TABLE reservetekst (
    nr            INTEGER PRIMARY KEY,
    slag          TEXT    NOT NULL CHECK (slag IN ('aksje', 'dag')),
    dato          TEXT    NOT NULL CHECK (dato IS date(dato)),
    symbol        TEXT    CHECK (symbol IS NULL OR (symbol <> '' AND symbol = trim(symbol) AND symbol = upper(symbol))),
    tekst         TEXT    NOT NULL CHECK (trim(tekst) <> ''),
    besto         INTEGER NOT NULL CHECK (besto IN (0, 1)),
    grunn         TEXT    CHECK (grunn IS NULL OR trim(grunn) <> ''),
    promptversjon TEXT    NOT NULL CHECK (trim(promptversjon) <> ''),
    CHECK (
        (slag = 'aksje' AND symbol IS NOT NULL)
        OR (slag = 'dag' AND symbol IS NULL)
    ),
    CHECK (
        (besto = 1 AND grunn IS NULL)
        OR (besto = 0 AND grunn IS NOT NULL)
    )
);

CREATE UNIQUE INDEX reservetekst_ett_emne
    ON reservetekst (slag, dato, ifnull(symbol, ''));

CREATE TRIGGER reservetekst_bare_etter_stoppet_tekst
BEFORE INSERT ON reservetekst
WHEN NOT EXISTS (
    SELECT 1 FROM ki_logg
    WHERE slag = NEW.slag AND dato = NEW.dato
      AND ifnull(symbol, '') = ifnull(NEW.symbol, '')
      AND melding_id IS NULL
      AND besto = 0 AND tekst IS NOT NULL
)
BEGIN
    SELECT RAISE(ABORT, 'en reservetekst krever en KI-tekst kontrollen stoppet for samme emne');
END;

CREATE TRIGGER reservetekst_erstattes_ikke
BEFORE INSERT ON reservetekst
WHEN EXISTS (
    SELECT 1 FROM reservetekst
    WHERE slag = NEW.slag AND dato = NEW.dato
      AND ifnull(symbol, '') = ifnull(NEW.symbol, '')
)
BEGIN
    SELECT RAISE(IGNORE);
END;

CREATE TRIGGER reservetekst_endres_ikke
BEFORE UPDATE ON reservetekst
BEGIN
    SELECT RAISE(ABORT, 'en rad i reservetekst endres ikke (AD-7)');
END;

CREATE TRIGGER reservetekst_slettes_ikke
BEFORE DELETE ON reservetekst
BEGIN
    SELECT RAISE(ABORT, 'en rad i reservetekst slettes ikke (AD-7)');
END;
