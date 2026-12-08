-- 0017 - notatlinje. Story 8.37b, AD-3, AD-16 (gruppens svar 07.12.2026
-- kl. 10:49 og 22:29, i spec-8-37-ombyggingen-av-notatene.md).
--
-- Ett notatkort per aksje. Det foerste notatet staar i notat som foer, og
-- det som skrives om aksjen senere, er linjer i notatlinje, hver med sin
-- egen dato. Webserveren er eneste skriver, som for notat.
--
-- Rekkefoelgen i fila er vesentlig:
--   1. Regelen fra 0012 som sletter et tenkt kjoep sammen med notatet,
--      fjernes foer noe flyttes. Tabellen med de tenkte kjoepene og radene i
--      den roeres ikke, verken her eller senere i fila.
--   2. Tabellen notatlinje lages.
--   3. Notater som alt staar paa samme aksje, slaas sammen: det eldste
--      (lavest dato, saa laget, saa id) blir staaende i notat som kortets
--      foerste, og de senere kopieres til notatlinje med sin egen dato,
--      tekst og laget, og slettes saa fra notat. Ingen tekst endres.
--   4. Basen holder paa ett kort per aksje, paa at en linje hoerer til et
--      kort og ikke har en dag foer kortets, paa at linjene slettes med
--      kortet, og paa at ingen kolonne i et notat eller en linje kan endres:
--      verken teksten, datoen, tidspunktet, aksjen eller id-en.
--
-- Loeperen kjoerer fila i en transaksjon, saa enten skjer alt eller ingenting.

DROP TRIGGER notat_slett_tenkt_kjoep;

CREATE TABLE notatlinje (
    id INTEGER PRIMARY KEY,
    notat INTEGER NOT NULL,
    dato TEXT NOT NULL CHECK (
        length(dato) = 10 AND dato GLOB '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]' AND date(dato) IS dato
    ),
    tekst TEXT NOT NULL CHECK (length(trim(tekst)) >= 1 AND length(tekst) <= 280),
    laget TEXT NOT NULL CHECK (julianday(laget) IS NOT NULL)
);

CREATE INDEX notatlinje_notat ON notatlinje (notat, dato, laget);

-- De senere notatene paa en aksje blir linjer paa det eldste, i den
-- rekkefoelgen de ble skrevet.
INSERT INTO notatlinje (notat, dato, tekst, laget)
SELECT foerste.id, senere.dato, senere.tekst, senere.laget
FROM notat AS senere
JOIN notat AS foerste ON foerste.symbol = senere.symbol
WHERE foerste.id <> senere.id
  AND NOT EXISTS (
      SELECT 1 FROM notat AS eldre
      WHERE eldre.symbol = foerste.symbol
        AND (eldre.dato, eldre.laget, eldre.id) < (foerste.dato, foerste.laget, foerste.id)
  )
ORDER BY senere.dato, senere.laget, senere.id;

-- Det eldste paa hver aksje har ingen eldre og blir staaende.
DELETE FROM notat
WHERE EXISTS (
    SELECT 1 FROM notat AS eldre
    WHERE eldre.symbol = notat.symbol
      AND (eldre.dato, eldre.laget, eldre.id) < (notat.dato, notat.laget, notat.id)
);

CREATE UNIQUE INDEX notat_ett_kort ON notat (symbol);

CREATE TRIGGER notatlinje_kjent_notat_insert
BEFORE INSERT ON notatlinje
WHEN NOT EXISTS (SELECT 1 FROM notat WHERE id = NEW.notat)
BEGIN
    SELECT RAISE(ABORT, 'linje uten notat');
END;

CREATE TRIGGER notatlinje_ikke_foer_notatet_insert
BEFORE INSERT ON notatlinje
WHEN EXISTS (SELECT 1 FROM notat WHERE id = NEW.notat AND dato > NEW.dato)
BEGIN
    SELECT RAISE(ABORT, 'linje med en dag foer notatet');
END;

-- Slettes kortet, slettes linjene med det.
CREATE TRIGGER notat_slett_linjene
BEFORE DELETE ON notat
BEGIN
    DELETE FROM notatlinje WHERE notat = OLD.id;
END;

-- Et notat og en linje kan slettes, men ikke endres. Det gjelder alle
-- kolonnene, saa et kort heller ikke kan flyttes til en annen aksje
-- (symbol) eller faa et annet tidspunkt (laget).
CREATE TRIGGER notat_endres_ikke
BEFORE UPDATE OF id, symbol, dato, tekst, laget ON notat
BEGIN
    SELECT RAISE(ABORT, 'et notat kan ikke endres');
END;

CREATE TRIGGER notatlinje_endres_ikke
BEFORE UPDATE ON notatlinje
BEGIN
    SELECT RAISE(ABORT, 'en linje kan ikke endres');
END;
