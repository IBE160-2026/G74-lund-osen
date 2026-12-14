// Story 8.0f: hjelpen ved «?» i ett fast felt som ikke dekker siden
// (avgjort 21.10 kl. 22:47 og 24.10 kl. 11:31 og 11:34). Uten skriptet er
// vinduene popover (auto) midt på skjermen, som i 8.0b. Skriptet setter
// klassen hjelpefelt på <html>, og bare da gjelder stilen for feltet.
// Fra 1056 px står feltet fast i kanten, og stilen gir plass. Smalere står
// det over en tom plass rett under «?», like høy som feltet.
"use strict";

(function () {
  // Story 8.25: testene kjører omvisningen under med Node, uten en side.
  if (typeof HTMLElement === "undefined") return;
  // Gjennomgangen (ECH3): uten popover i nettleseren står hjelpen som før.
  if (!("popover" in HTMLElement.prototype)) return;
  const BRED = window.matchMedia("(min-width: 1056px)");
  const rot = document.documentElement;
  let knappen = null; // «?» som åpnet feltet, og som får fokus tilbake
  let plassen = null; // den tomme plassen under «?» på smal skjerm
  const SIDEN = "hjelpefelt-side"; // venstre eller hoeyre, i sessionStorage

  function aapent() {
    return document.querySelector(".hjelpevindu:popover-open");
  }

  // Blokken som går over hele bredden, 16 px fra kantene som feltet, så
  // ingenting står ved siden av plassen.
  function hel(el) {
    const b = el.getBoundingClientRect();
    const bredde = document.documentElement.clientWidth;
    return !getComputedStyle(el).display.startsWith("inline") && b.left <= 17 && b.right >= bredde - 17;
  }

  function fjernPlassen() {
    if (plassen) plassen.remove();
    plassen = null;
  }

  // Setter inn plassen under «?» og legger feltet over den. Høyden settes
  // når feltet vises (hoeyde), fordi det ikke kan måles før. En rad i en
  // tabell får plassen som en ny rad når tabellen går over hele bredden
  // (gjennomgangen, BH7).
  function lagPlassen(felt, knapp) {
    fjernPlassen();
    if (BRED.matches || !knapp) return;
    const rad = knapp.closest("tr");
    if (rad && hel(rad.closest("table"))) {
      plassen = document.createElement("tr");
      const celle = plassen.insertCell();
      celle.colSpan = Array.from(rad.cells).reduce((sum, c) => sum + c.colSpan, 0);
      rad.after(plassen);
    } else {
      // Gjennomgangen (ECH4, BH8): aldri forbi et barn av <body>.
      let blokk = (rad ? rad.closest("table") : knapp).parentElement;
      while (blokk.parentElement && blokk.parentElement !== document.body && !hel(blokk)) blokk = blokk.parentElement;
      plassen = document.createElement("div");
      blokk.after(plassen);
    }
    plassen.className = "hjelpeplass";
    plassen.setAttribute("aria-hidden", "true");
    plasser(felt);
  }

  function plasser(felt) {
    if (plassen) felt.style.setProperty("--topp", plassen.getBoundingClientRect().top + window.scrollY + "px");
  }

  function hoeyde(felt) {
    if (plassen) plassen.style.height = felt.offsetHeight + 16 + "px";
  }

  // Gjennomgangen (BH4, ECH1): feltet og plassen følger med når siden eller
  // feltet endrer størrelse, for eksempel når skriftene er lastet eller
  // telefonen snus.
  const observatoer = new ResizeObserver(() => {
    const felt = aapent();
    if (felt && plassen) {
      hoeyde(felt);
      plasser(felt);
    }
  });
  observatoer.observe(document.body);

  document.addEventListener("click", (e) => {
    const knapp = e.target.closest("button.hjelpeknapp");
    if (!knapp) return;
    const forrige = knappen;
    knappen = knapp;
    // Gjennomgangen av 8.2b (BH1): vinduene for «Ga» og «Målt mot» har en
    // knapp i hvert sjekkort (gruppens svar 04.11 kl. 09:58). Er vinduet
    // alt åpent fra en annen knapp, gir «show» ingen toggle, så feltet
    // flyttes hit her.
    const felt = knapp.popoverTargetElement;
    // Story 8.23 (A3, brukertesten 10.11): et nytt trykk på samme «?» lukker
    // hjelpen. Knappen har action «show», så klikket stoppes her, og feltet
    // lukkes som med «Lukk».
    if (felt && felt.matches(":popover-open") && forrige === knapp) {
      e.preventDefault();
      felt.hidePopover();
      return;
    }
    if (felt && felt.matches(":popover-open") && forrige !== knapp) {
      lagPlassen(felt, knapp);
      hoeyde(felt);
      felt.focus({ preventScroll: BRED.matches });
    }
  }, true);

  // beforetoggle og toggle bobler ikke, så de fanges på vei ned.
  document.addEventListener("beforetoggle", (e) => {
    const felt = e.target;
    if (!felt.classList || !felt.classList.contains("hjelpevindu")) return;
    if (e.newState === "open") {
      const forrige = aapent();
      if (forrige && forrige !== felt) forrige.hidePopover();
      lagPlassen(felt, knappen);
    } else {
      fjernPlassen();
    }
  }, true);

  document.addEventListener("toggle", (e) => {
    const felt = e.target;
    if (!felt.classList || !felt.classList.contains("hjelpevindu")) return;
    if (e.newState === "open") {
      hoeyde(felt);
      observatoer.observe(felt);
      felt.focus({ preventScroll: BRED.matches });
    } else {
      observatoer.unobserve(felt);
      // Gjennomgangen (BH1, ECH5): fokus tilbake uten å bla, så den som har
      // bladd med feltet åpent, blir der, og bare til et «?» som vises.
      if (!aapent() && knappen && knappen.isConnected && knappen.getClientRects().length) {
        knappen.focus({ preventScroll: true });
      }
    }
  }, true);

  document.addEventListener("keydown", (e) => {
    const felt = aapent();
    // Gjennomgangen (BH11, ECH6): ikke når en annen kontroll har brukt Esc.
    if (e.key === "Escape" && felt && !e.defaultPrevented) felt.hidePopover();
  });

  // Valget huskes mens fanen er åpen. Er lagringen slått av, kaster
  // sessionStorage, og feltet flyttes likevel, men bare på denne siden.
  function lagret() {
    try {
      return sessionStorage.getItem(SIDEN);
    } catch {
      return null;
    }
  }

  function side(venstre) {
    rot.classList.toggle("felt-venstre", venstre);
    for (const k of document.querySelectorAll(".hjelpevindu button.flytt")) {
      k.textContent = venstre ? "Flytt til høyre" : "Flytt til venstre";
    }
  }

  document.addEventListener("click", (e) => {
    if (!e.target.closest(".hjelpevindu button.flytt")) return;
    const venstre = !rot.classList.contains("felt-venstre");
    side(venstre);
    try {
      sessionStorage.setItem(SIDEN, venstre ? "venstre" : "hoeyre");
    } catch {
      // Lagringen er slått av.
    }
  });

  BRED.addEventListener("change", () => {
    const felt = aapent();
    if (felt) {
      lagPlassen(felt, knappen);
      hoeyde(felt);
    }
  });

  for (const felt of document.querySelectorAll(".hjelpevindu[popover]")) {
    felt.popover = "manual";
    felt.tabIndex = -1;
  }
  for (const knapp of document.querySelectorAll("button.hjelpeknapp")) {
    knapp.popoverTargetAction = "show";
  }
  side(lagret() === "venstre");
  // Gjennomgangen (ECH7): en side fra hurtigbufferen ved «Tilbake» leser
  // valget på nytt.
  window.addEventListener("pageshow", (e) => {
    if (e.persisted) side(lagret() === "venstre");
  });
  rot.classList.add("hjelpefelt");
})();


// Story 8.37c: omvisningen (gruppens tekst i sju deler, dagsfila 08.12, og
// svarene kl. 16:55, 17:44, 21:43 og 22:20 i spec-8-37c-omvisningen.md).
// Den erstatter de to knappene for omvisningen og tilbudet første gang (8.9,
// 8.25 og 8.26). Stegene står som data i rammen (id-en omvisning), med teksten
// for stegene på siden som vises (omvisning.py). Boksen står fast nede til
// høyre, og knappene står på samme sted i alle steg. Ringene tegnes over
// siden, og siden rulles så det ringede ikke ligger under boksen (del 6).
// Hvor omvisningen er, står i sessionStorage, så den følger med fra side til
// side. Hvor mange ganger den har åpnet seg selv, og om del 1 er gått
// gjennom (story 8.48), står i localStorage, så det trengs ingen migrasjon. Avgjørelsene står her som rene funksjoner, så
// testene kan kjøre dem med Node.
const OMVISNING = {
  ADRESSE: {
    oversikt: "/",
    boersometer: "/boersometer",
    min_liste: "/min-liste?vis=alle",
    folg: "/folg",
    innstillinger: "/innstillinger",
  },
  STEGET: "ose-omvisning", // sessionStorage: steget, retningen og adressen
  AKSJEN: "ose-omvisning-aksje", // sessionStorage: adressen til aksjesiden
  HOPP: "ose-omvisning-hopp", // sessionStorage: stegene som hoppes over
  MANGLER: "ose-omvisning-mangler", // sessionStorage: steg som manglet på siden sin
  // Story 8.48 (instruksjonen 13.12 kl. 23:47, steg 3): den åpner seg selv på
  // del 1 de tre første gangene appen åpnes, og ikke etter at del 1 er gått
  // gjennom («Utforsk selv» eller «Fortsett til del 2»). «Lukk» midt i del 1
  // stopper bare den gangen (gruppens svar 14.12 kl. 01:08). Gangene, eller
  // DEL1, står i localStorage med én nøkkel for demoen og én for den ekte
  // versjonen (vistNoekkel), som i 8.44 (gruppens svar 14.12 kl. 10:50,
  // spørsmål 10). Den gamle nøkkelen «ose-omvisning-vist» leses ikke, så den
  // regnes som ingen gang.
  GANGER: 3,
  DEL1: "del1",
  // Gjennomgangen 14.12 (ECH7 i 8.44): én nøkkel for hver versjon (iFanenNoekkel).
  I_FANEN: "ose-omvisning-i-fanen", // sessionStorage, med -demo eller -ekte
  DELEN: "ose-omvisning-delen", // sessionStorage: "1", "2" eller "hele"
  BRED: 1056, // fra denne bredden står hjelpen og panelet i kanten
  LUFT: 8, // ringen står så langt utenfor det ringede

  // Om steget hoppes over: nummeret står i hopp.
  hoppes(s, hopp) {
    return Array.isArray(hopp) && hopp.includes(s.nr);
  },

  // Adressen et steg står på: stegets egen, aksjesiden fra oversikten, eller
  // investorsiden for den samme aksjen (steg 20). null når den ikke er kjent.
  // Story 8.48: et steg med fra står på aksjesiden åpnet fra den siden, så
  // lenken øverst sier hvor man kom fra («‹ Min liste»).
  adresse(s, aksjen) {
    if (s.adresse) return s.adresse;
    if (s.side === "aksje") {
      if (!aksjen) return null;
      if (!s.fra) return aksjen;
      return aksjen + (aksjen.includes("?") ? "&" : "?") + "fra=" + encodeURIComponent(s.fra);
    }
    if (s.side === "investorside") {
      const symbol = (aksjen || "").replace(/^\/aksje\//, "").split(/[?#]/)[0];
      return symbol ? "/investorside/" + encodeURIComponent(symbol) : null;
    }
    return OMVISNING.ADRESSE[s.side] || null;
  },

  // Om steget kan vises her uten å gå til en annen side: samme side, og
  // samme adresse når steget har en (steg 8 er oversikten sortert).
  her(s, side, her) {
    return s.side === side && (!s.adresse || OMVISNING.sammeAdresse(s.adresse, her));
  },

  // Gjennomgangen av PR 2 (ECH9): «Følg en aksje» skriver om adressen når
  // brukeren søker og filtrerer, men det er samme side.
  // Svaret 09.12 kl. 11:12 på R5: men ikke med kode= eller bytt=, som er
  // «Følg» og «Bytt inn» på en rad; da lukkes omvisningen som ved en lenke.
  sammeAdresse(a, b) {
    if (a === b) return true;
    const sti = (x) => String(x || "").split(/[?#]/)[0];
    const valg = (x) => new URLSearchParams(String(x || "").split("#")[0].split("?")[1] || "");
    const enRad = (x) => valg(x).has("kode") || valg(x).has("bytt");
    return sti(a) === "/folg" && sti(b) === "/folg" && !enRad(a) && !enRad(b);
  },

  // Indeksen til steget man kommer til fra i i retningen (1 eller -1). Et
  // steg i hopp, og et steg her uten det det ringer, hoppes over; et steg på
  // en annen side kan ikke sjekkes her, så det gis tilbake. -1 når det ikke
  // er flere steg.
  nesteSteg(steg, i, retning, side, her, finnes, hopp) {
    for (let j = i; j >= 0 && j < steg.length; j += retning) {
      const s = steg[j];
      if (OMVISNING.hoppes(s, hopp)) continue;
      if (!OMVISNING.her(s, side, her) || finnes(s)) return j;
    }
    return -1;
  },

  // Svaret 09.12 kl. 01:35 på G3: stegene her som mangler det de ringer.
  // Skriptet husker dem resten av omvisningen, så telleren ikke teller dem,
  // heller ikke på neste side.
  mangler(steg, side, her, finnes) {
    return steg.filter((s) => OMVISNING.her(s, side, her) && !finnes(s)).map((s) => s.nr);
  },
  // Lista over stegene som mangler, etter siden her: stegene her som mangler
  // nå, legges til, og stegene her som finnes nå, tas ut, så et steg som har
  // kommet til, telles igjen (gjennomgangen av rettingene, ECH5: ellers «Steg 0
  // av N»). Stegene på andre sider står som de var.
  oppdaterMangler(naa, steg, side, her, finnes) {
    const herNaa = steg.filter((s) => OMVISNING.her(s, side, her)).map((s) => s.nr);
    const mangler = OMVISNING.mangler(steg, side, her, finnes);
    return [...naa.filter((nr) => !herNaa.includes(nr)), ...mangler];
  },

  // «Steg 3 av 21»: nummeret blant stegene som vises (spørsmål 3), så
  // telleren er antallet steg i versjonen når alt finnes. hopp er stegene
  // eksempelet hopper over og stegene som manglet på siden sin (G3).
  // Story 8.48: i to deler telles hver del for seg, «Del 1: 3 av 13», og
  // valgsteget har ingen teller.
  teller(steg, j, hopp) {
    const s = steg[j];
    if (s && s.valg) return "";
    const delen = s && s.del ? s.del : 0;
    const vises = steg.filter((x) => !OMVISNING.hoppes(x, hopp) && !x.valg && (x.del || 0) === delen);
    const nr = vises.indexOf(s) + 1;
    return delen ? `Del ${delen}: ${nr} av ${vises.length}` : `Steg ${nr} av ${vises.length}`;
  },

  // Story 8.48: stegene valget under «Omvisning» hopper over. Del 2 hopper
  // over del 1 og valgsteget, og hele omvisningen over valgsteget. Del 1
  // hopper ikke over noe: del 2 nås med «Fortsett til del 2».
  hoppForDelen(steg, delen) {
    if (delen === "2") return steg.filter((s) => s.del === 1).map((s) => s.nr);
    if (delen === "hele") return steg.filter((s) => s.valg).map((s) => s.nr);
    return [];
  },

  // Tilstanden som lagres når omvisningen går til en side.
  tilstand(i, retning, adresse, nr) {
    return JSON.stringify(nr === undefined ? { i, retning, adresse } : { i, retning, adresse, nr });
  },

  // Om omvisningen skal fortsette på siden med adressen her: bare når siden
  // er den omvisningen selv gikk til, så en lenke eller nettleserens Tilbake
  // lukker den. En side som ikke får lest basen, har ingen omvisning, og
  // tilstanden står, så omvisningen fortsetter på steget etter F5 når basen
  // virker igjen (gjennomgangen av rettingene, ECH9). Gir {i, retning} eller
  // null.
  fortsett(lagret, her, antall, steg) {
    let t;
    try {
      t = JSON.parse(lagret);
    } catch {
      return null;
    }
    if (!t || typeof t !== "object" || !OMVISNING.sammeAdresse(t.adresse, her)) return null;
    // Gjennomgangen av PR 2 (ECH11): stegnummeret går foran indeksen.
    if (Array.isArray(steg) && Number.isInteger(t.nr)) {
      const j = steg.findIndex((s) => s.nr === t.nr);
      if (j >= 0) return { i: j, retning: t.retning === -1 ? -1 : 1 };
    }
    if (!Number.isInteger(t.i) || t.i < 0 || t.i >= antall) return null;
    return { i: t.i, retning: t.retning === -1 ? -1 : 1 };
  },

  // Om «Tilbake» virker, og om steget er det siste («Ferdig» på Nestes plass).
  knappene(steg, j, side, her, finnes, hopp) {
    return {
      tilbake: OMVISNING.nesteSteg(steg, j - 1, -1, side, her, finnes, hopp) >= 0,
      ferdig: OMVISNING.nesteSteg(steg, j + 1, 1, side, her, finnes, hopp) < 0,
    };
  },

  // Esc lukker omvisningen, men ikke når et hjelpevindu er åpent og ikke i
  // steg 3, der omvisningen selv har åpnet hjelpen: da lukker Esc begge.
  skalLukke(tast, vinduAapent, omvisningensVindu) {
    return tast === "Escape" && (!vinduAapent || omvisningensVindu);
  },

  // Om steget i hører til siden: en annen side på samme adresse har et annet
  // navn, og da lukkes omvisningen i stedet for å laste siden på nytt. (En
  // side med basefeil har ingen omvisning, se fortsett.)
  paaSiden(steg, i, side) {
    return Boolean(steg[i]) && steg[i].side === side;
  },

  // Del 1, steg 2: omvisningen åpner seg selv bare på oversikten
  // (spørsmål 20), og det huskes i nettleseren. Story 8.48: de tre første
  // gangene, og ikke etter at del 1 er gått gjennom.
  gangene(vist) {
    if (vist === null || vist === undefined) return 0;
    return /^[0-9]+$/.test(vist) ? Number(vist) : Infinity;
  },
  etterAapning(vist) {
    return String(OMVISNING.gangene(vist) + 1);
  },
  skalAapneSelv(side, vist, iGang) {
    return side === "oversikt" && !iGang && OMVISNING.gangene(vist) < OMVISNING.GANGER;
  },

  // Nøkkelen i localStorage: hver sin for demoen og den ekte versjonen, som
  // begge står på 127.0.0.1:8000.
  vistNoekkel(versjon) {
    return versjon === "demo" ? "ose-omvisning-demo" : "ose-omvisning-ekte";
  },
  // Gjennomgangen 14.12 (ECH7): at omvisningen har vært i gang i fanen,
  // huskes for hver versjon, så demoen ikke stopper den ekte versjonen.
  iFanenNoekkel(versjon) {
    return OMVISNING.I_FANEN + (versjon === "demo" ? "-demo" : "-ekte");
  },

  // Spørsmål 18: omvisningen starter på oversikten uten valg. Står siden et
  // annet sted, eller med et valg (/?vis=min, en sortering), går den dit
  // først (gjennomgangen av PR 1, TH3).
  startHer(side, her) {
    return side === "oversikt" && her === OMVISNING.ADRESSE.oversikt;
  },

  // Rutene: { top, bottom, left, right } i vinduet.
  samlet(ruter) {
    const ekte = ruter.filter((r) => r && r.right > r.left && r.bottom > r.top);
    if (!ekte.length) return null;
    return {
      top: Math.min(...ekte.map((r) => r.top)),
      bottom: Math.max(...ekte.map((r) => r.bottom)),
      left: Math.min(...ekte.map((r) => r.left)),
      right: Math.max(...ekte.map((r) => r.right)),
    };
  },
  dekker(a, b) {
    return Boolean(a && b) && a.left < b.right && a.right > b.left && a.top < b.bottom && a.bottom > b.top;
  },
  flyttet(r, dy) {
    return r && { top: r.top - dy, bottom: r.bottom - dy, left: r.left, right: r.right };
  },

  // Regelen for ringene (del 6, gruppen 07.12 kl. 17:55): siden rulles så
  // det ringede står et stykke ned, med sammenhengen over synlig, og lenger,
  // til det ringede står øverst, bare når boksen ellers dekker ringen. En
  // stor ring rundt mer enn vinduet kan gå under boksen nederst; de små
  // ringene aldri. Gir hvor mye siden skal rulles (0: ingen rulling).
  rulling(stor, smaa, boks, hoeyde) {
    const l = OMVISNING.LUFT;
    const alle = OMVISNING.samlet([stor, ...smaa]);
    if (!alle) return 0;
    // Den store ringen teller med bare når den får plass over boksen.
    const maaFri = (dy) => {
      const liten = smaa.some((r) => OMVISNING.dekker(OMVISNING.flyttet(r, dy), boks));
      const plass = stor && stor.bottom - stor.top + 2 * l <= boks.top - 2 * l;
      return liten || (plass && OMVISNING.dekker(OMVISNING.flyttet(stor, dy), boks));
    };
    const synlig = alle.top - l >= 0 && alle.bottom + l <= hoeyde;
    if (synlig && !maaFri(0)) return 0;
    const stykkeNed = Math.round(Math.min(hoeyde * 0.2, 160));
    let dy = alle.top - l - stykkeNed;
    if (maaFri(dy)) dy = alle.top - l - 16;
    return dy;
  },
  // Story 8.39 (spørsmål 20, svaret 11.12 kl. 13:45): står boksen øverst,
  // rulles siden så ringen begynner rett under boksen, med luft imellom.
  rullingUnder(stor, smaa, boks) {
    const l = OMVISNING.LUFT;
    const alle = OMVISNING.samlet([stor, ...smaa]);
    if (!alle || !boks) return 0;
    return Math.round(alle.top - l - (boks.bottom + l));
  },
};

// Story 8.26 (gruppens svar 11.11 kl. 22:04, tillegg 17): «Følg en aksje»
// filtrerer og sorterer i nettleseren med en gang ved klikk på en brikke, en
// omsetning eller en sortering, som ferdige_lister.filtrer og .sorter gjør på
// serveren. Rene funksjoner, så testene kan kjøre dem med Node.
const FOLGLISTA = {
  // Om raden (dataset fra malen) passer med søket, bransjene og omsetningen.
  passer(rad, tekst, bransjer, omsetning) {
    const t = (tekst || "").trim().toLowerCase();
    if (t && !rad.kode.includes(t) && !rad.navn.includes(t)) return false;
    if (bransjer.length && !bransjer.includes(rad.bransje)) return false;
    if (omsetning && rad.omsetning !== omsetning) return false;
    return true;
  },
  // Story 8.46 (AK7): med et søk står radene der tickeren eller navnet
  // begynner med teksten, først, som ferdige_lister.soekeorden. Gir -1, 1
  // eller 0; ved 0 avgjør sorteringen, så rekkefølgen innen hver gruppe er
  // den samme som før.
  foran(a, b, tekst) {
    const t = (tekst || "").trim().toLowerCase();
    if (!t) return 0;
    const fa = a.kode.startsWith(t) || a.navn.startsWith(t);
    const fb = b.kode.startsWith(t) || b.navn.startsWith(t);
    return fa === fb ? 0 : fa ? -1 : 1;
  },
  // Sammenligningen for sorteringen: «omsatt» (høyest median først, ikke
  // målt sist), «navn» (A–Å, med Æ, Ø og Å sist) og «bransje» (rangen, så
  // navnet). Likt ordnes etter navnet og så tickeren.
  // Gjennomgangen (ECH1): samme nøkkel som ferdige_lister._norsk, med æ, ø og
  // å sist, ikke localeCompare, som i nb regner «aa» som å.
  norsk(navn) {
    return navn.toLowerCase().replace(/æ/g, "{0").replace(/ø/g, "{1").replace(/å/g, "{2");
  },
  sammenlign(a, b, sortering) {
    const na = FOLGLISTA.norsk(a.navn);
    const nb = FOLGLISTA.norsk(b.navn);
    const navn = (na < nb ? -1 : na > nb ? 1 : 0) || (a.kode < b.kode ? -1 : a.kode > b.kode ? 1 : 0);
    if (sortering === "navn") return navn;
    if (sortering === "bransje") return Number(a.rang) - Number(b.rang) || navn;
    const ma = a.median === "" ? null : Number(a.median);
    const mb = b.median === "" ? null : Number(b.median);
    if ((ma === null) !== (mb === null)) return ma === null ? 1 : -1;
    return (mb || 0) - (ma || 0) || navn;
  },
};

// Story 8.27: avgjørelsene i panelet «Mine notater», uten en side, så
// testene kan kjøre dem med Node (gjennomgangen, VG2 og VG3). Skriptet for
// panelet nederst bruker dem.
const NOTATPANEL = {
  AAPENT: "ose-notatpanel", // localStorage: "ja" når panelet er åpent
  SIDEN: "ose-notatpanel-side", // localStorage: "venstre" eller "hoeyre"
  ANKER: "#notatpanel", // appen sender tilbake hit etter lagring
  // Story 8.37b (akseptkriterium 29): etter «Legg til» og «Slett» sender
  // appen tilbake til kortet i panelet, med symbolet etter dette.
  KORT: "#notatpanel-kort-",

  // Panelet står bare fra 1056 px, og bare når det er åpent.
  synlig(aapen, bred) {
    return Boolean(aapen) && Boolean(bred);
  },
  // Åpent ved start når det er husket som åpent, eller siden kom fra et
  // skjema i panelet.
  aapentVedStart(lagret, anker) {
    return lagret === "ja" || NOTATPANEL.fraSkjema(anker);
  },
  // Siden kom fra et skjema i panelet: til panelet, eller til et kort i det.
  fraSkjema(anker) {
    return anker === NOTATPANEL.ANKER || NOTATPANEL.kortet(anker) !== null;
  },
  // Symbolet til kortet adressen peker på, eller null.
  kortet(anker) {
    if (typeof anker !== "string" || !anker.startsWith(NOTATPANEL.KORT)) return null;
    const symbol = anker.slice(NOTATPANEL.KORT.length);
    return /^[A-Za-z0-9._-]{1,32}$/.test(symbol) ? symbol : null;
  },
  // Det som lagres når knappen trykkes: åpent når panelet var skjult.
  etterKnappen(skjult) {
    return skjult ? "ja" : null;
  },
  venstre(lagret) {
    return lagret === "venstre";
  },
  // Det som lagres når «Flytt» trykkes, og teksten på knappen etterpå.
  flytt(venstreNaa) {
    return venstreNaa ? "hoeyre" : "venstre";
  },
  flyttTekst(venstre) {
    return venstre ? "Flytt til høyre" : "Flytt til venstre";
  },
  // Esc lukker panelet bare når fokus er i det, og ingen annen boks er åpen
  // (hjelpen eller omvisningen), og ingen annen kontroll har brukt tasten.
  // Gjennomgangen (ECH4): da lukker ett trykk bare den øverste.
  escLukker(tast, brukt, skjult, fokusIPanelet, annenAapen) {
    return tast === "Escape" && !brukt && !skjult && fokusIPanelet && !annenAapen;
  },
};

if (typeof module === "object" && module.exports) {
  module.exports = OMVISNING;
  module.exports.FOLGLISTA = FOLGLISTA;
  module.exports.NOTATPANEL = NOTATPANEL;
}

(function () {
  if (typeof document === "undefined") return;
  const data = document.getElementById("omvisning");
  if (!data) return;
  let steg;
  try {
    steg = JSON.parse(data.dataset.steg);
  } catch {
    return;
  }
  if (!Array.isArray(steg) || steg.length === 0) return;
  const O = OMVISNING;
  const SIDE = data.dataset.side;
  const vist = O.vistNoekkel(data.dataset.versjon);
  const iFanenNoekkel = O.iFanenNoekkel(data.dataset.versjon);
  const rot = document.documentElement;
  let boksen = null;
  let ringene = [];
  let naa = -1; // steget som vises
  let fokusFoer = null;
  let hjelpen = null; // { felt, venstre } når steg 3 har åpnet hjelpen
  let fokusEtter = null; // det som får fokus når omvisningen er lukket

  // Gjennomgangen av PR 1 (ECH7): er lagringen blokkert, kaster allerede
  // oppslaget av localStorage og sessionStorage, så navnet slås opp i try.
  // Det som skrives, huskes også i minnet for siden.
  const minnet = {};
  function lagret(navn) {
    try {
      return window[navn];
    } catch {
      return null;
    }
  }
  function les(navn, noekkel) {
    try {
      const v = lagret(navn).getItem(noekkel);
      return v === null && navn + noekkel in minnet ? minnet[navn + noekkel] : v;
    } catch {
      return navn + noekkel in minnet ? minnet[navn + noekkel] : null;
    }
  }
  function skriv(navn, noekkel, verdi) {
    minnet[navn + noekkel] = verdi;
    try {
      if (verdi === null) lagret(navn).removeItem(noekkel);
      else lagret(navn).setItem(noekkel, verdi);
    } catch {
      // Lagringen er slått av: omvisningen virker på denne siden.
    }
  }
  // Nettlesertesten åpner sidene fra fila og sier adressen siden har i appen
  // (tests/test_omvisningen_8_37c_nettleser.py). Ellers er det adressen.
  function her() {
    if (typeof window.omvisningAdressen === "string") return window.omvisningAdressen;
    return window.location.pathname + window.location.search;
  }
  // Til en annen side. Nettlesertesten ser hvor omvisningen går, uten å
  // forlate fila, gjennom window.omvisningGaa (gjennomgangen av PR 1, TH3 og
  // TH5).
  function gaa(adresse) {
    if (typeof window.omvisningGaa === "function") window.omvisningGaa(adresse);
    else window.location.href = adresse;
  }

  // Oversikten sier hvilke steg eksempelet hopper over, og hvor aksjesiden
  // er (app._omvisningen). Det huskes resten av omvisningen.
  function lesOversikten() {
    let hopp = null;
    try {
      hopp = JSON.parse(data.dataset.hopp || "null");
    } catch {
      hopp = null;
    }
    if (Array.isArray(hopp)) {
      skriv("sessionStorage", O.HOPP, JSON.stringify(hopp));
      if (data.dataset.aksjen) skriv("sessionStorage", O.AKSJEN, data.dataset.aksjen);
    }
  }
  function hopp() {
    try {
      const h = JSON.parse(les("sessionStorage", O.HOPP) || "[]");
      return Array.isArray(h) ? h : [];
    } catch {
      return [];
    }
  }
  function aksjen() {
    return les("sessionStorage", O.AKSJEN);
  }
  // Symbolet til aksjen i eksempelet, som stegene på børsometeret ringer.
  function symbolet() {
    return (aksjen() || "").replace(/^\/aksje\//, "").split(/[?#]/)[0];
  }
  // Svaret 09.12 kl. 01:35 på G3: stegene som manglet på siden sin, lagt
  // til når en side vises, så telleren bare teller stegene som vises.
  function manglet() {
    try {
      const m = JSON.parse(les("sessionStorage", O.MANGLER) || "[]");
      return Array.isArray(m) ? m : [];
    } catch {
      return [];
    }
  }
  function merkMangler() {
    const naa = manglet();
    const nye = O.oppdaterMangler(naa, steg, SIDE, her(), finnes);
    if (JSON.stringify(nye) !== JSON.stringify(naa)) skriv("sessionStorage", O.MANGLER, JSON.stringify(nye));
  }

  function elementene(velger) {
    const foerste = velger.startsWith("1:");
    let v = foerste ? velger.slice(2) : velger;
    if (v.startsWith("strek:")) v = v.slice(6);
    if (v.includes("{symbol}")) {
      const s = symbolet();
      if (!s) return [];
      v = v.split("{symbol}").join(s.replace(/["\\]/g, ""));
    }
    let funnet;
    try {
      funnet = Array.from(document.querySelectorAll(v));
    } catch {
      return [];
    }
    // Svaret på S9 (10.12 kl. 00:05): kopiene i boksen er ikke det ringene
    // skal rundt, selv om de har klassene fra siden.
    funnet = funnet.filter((el) => el.getClientRects().length > 0 && !el.closest(".omvisning"));
    return foerste ? funnet.slice(0, 1) : funnet;
  }
  function finnes(s) {
    if (!s.anker || !s.anker.length) return true;
    return s.anker.some((v) => elementene(v).length > 0);
  }

  // Cellene under en kolonneoverskrift: de n første radene, eller alle.
  function kolonnen(th, n) {
    const tabell = th.closest("table");
    const antall = th.parentElement.cells.length;
    const celler = [th];
    for (const rad of tabell.querySelectorAll("tbody tr")) {
      if (n && celler.length > n) break;
      if (rad.cells.length === antall && rad.cells[th.cellIndex]) celler.push(rad.cells[th.cellIndex]);
    }
    return celler;
  }
  function ruten(el) {
    const r = el.getBoundingClientRect();
    return { top: r.top, bottom: r.bottom, left: r.left, right: r.right };
  }
  // Svaret 09.12 kl. 01:35 på G9: på smal skjerm ruller tabellen sidelengs
  // i boksen sin. Et element der ringes bare så langt det synes i boksen,
  // så ringen ikke gjør siden bredere; synes det ikke, gir den null.
  function rulleboksen(el) {
    for (let p = el.parentElement; p && p !== document.body; p = p.parentElement) {
      if (p.scrollWidth > p.clientWidth + 1 && /auto|scroll/.test(getComputedStyle(p).overflowX)) return p;
    }
    return null;
  }
  function synlig(el) {
    const r = ruten(el);
    const boks = rulleboksen(el);
    if (!boks) return r;
    const b = ruten(boks);
    const left = Math.max(r.left, b.left);
    const right = Math.min(r.right, b.right);
    return right > left ? { ...r, left, right } : null;
  }
  // Den store ringen: synes ikke elementet i boksen, ringes tabellen.
  function synligEllerTabellen(el) {
    const boks = rulleboksen(el);
    return synlig(el) || (boks ? ruten(boks) : null);
  }
  function boksrute() {
    return boksen ? ruten(boksen) : null;
  }

  function tegnRing(r, klasse, fast) {
    const l = O.LUFT;
    const ring = document.createElement("div");
    ring.className = "omvisning-ring " + klasse;
    ring.setAttribute("aria-hidden", "true");
    // Gjennomgangen av PR 2 (BL10): ringen rundt noe som står fast i
    // vinduet, som panelet, står også fast. G9: ringen går aldri utenfor
    // kanten av vinduet sidelengs.
    if (fast) ring.style.position = "fixed";
    const venstre = Math.max(r.left - l, 0);
    const hoeyre = Math.min(r.right + l, document.documentElement.clientWidth);
    ring.style.top = r.top + (fast ? 0 : window.scrollY) - l + "px";
    ring.style.left = venstre + (fast ? 0 : window.scrollX) + "px";
    ring.style.width = Math.max(hoeyre - venstre, 0) + "px";
    ring.style.height = r.bottom - r.top + 2 * l + "px";
    document.body.appendChild(ring);
    ringene.push(ring);
  }
  function fjernRingene() {
    for (const r of ringene) r.remove();
    ringene = [];
  }

  // Den store ringen, de små og den gule rammen rundt en kolonne, i vinduet.
  function maalene(s) {
    const store = [];
    for (const v of s.anker || []) {
      for (const el of elementene(v)) {
        if (el.tagName === "TH" && s.kolonnerader) store.push(...kolonnen(el, s.kolonnerader).map(synligEllerTabellen));
        else store.push(synligEllerTabellen(el));
      }
    }
    const stor = O.samlet(store);
    let smaa = [];
    for (const v of s.ringer || []) {
      // Gjennomgangen av PR 1 (AKF12): steg 5 ringer streken til venstre i
      // raden, ikke hele cellen.
      const strek = v.replace(/^1:/, "").startsWith("strek:");
      const ruter = elementene(v).map(synlig).filter(Boolean);
      smaa.push(...ruter.map((r) => (strek ? { ...r, right: r.left + 6 } : r)));
    }
    // Steg 3: bare spørsmålstegnene som står i vinduet.
    if (s.handling === "hjelpen") {
      const b = boksrute();
      smaa = smaa.filter((r) => r.top >= 0 && r.bottom <= window.innerHeight && !O.dekker(r, b));
    }
    // Steg 27: panelet når det er åpnet, ellers bare knappen.
    if (panelet && !panelet.panel.hidden) {
      return { stor: null, fast: ruten(panelet.panel), smaa, kolonne: null };
    }
    const th = s.kolonne ? document.querySelector(s.kolonne) : null;
    const kolonne = th ? O.samlet(kolonnen(th, 0).map(synlig)) : null;
    return { stor, smaa, kolonne };
  }

  function tegnRingene(s) {
    fjernRingene();
    const m = maalene(s);
    if (m.kolonne) tegnRing(m.kolonne, "kolonne-gul");
    if (m.stor) tegnRing(m.stor, "stor");
    if (m.fast) tegnRing(m.fast, "stor", true);
    // Del 6: får ikke alle de små ringene plass over boksen, ringes færre:
    // en liten ring står aldri under boksen. Svaret 09.12 kl. 11:12 på R3
    // (spørsmål 10): en liten ring som ikke kom i vinduet sammen med ankeret
    // etter rullingen, tegnes heller ikke.
    const b = boksrute();
    for (const r of m.smaa) {
      if (!O.dekker(r, b) && r.top >= 0 && r.bottom <= window.innerHeight) tegnRing(r, "liten");
    }
  }

  function rull(s) {
    const m = maalene(s);
    const b = boksrute();
    const stor = O.samlet([m.stor, m.kolonne].filter(Boolean));
    let dy = s.boks === "oeverst" ? O.rullingUnder(stor, m.smaa, b) : O.rulling(stor, m.smaa, b, window.innerHeight);
    // Story 8.38 (AK46): «over» er det som skal stå synlig over ringen, som
    // overskriften «Mine notater», uten egen ring. Siden rulles da mindre,
    // aldri mer, så ringen ikke flyttes ned under boksen uten grunn.
    for (const r of (s.over || []).flatMap((v) => elementene(v)).map(synlig).filter(Boolean)) {
      if (r.top - dy < OMVISNING.LUFT) dy = Math.min(dy, r.top - OMVISNING.LUFT);
    }
    if (dy) window.scrollBy({ top: dy, left: 0, behavior: "instant" });
  }

  // Merkene boksen henter fra siden: teksten i et element, en kopi av et
  // element, og rader som bare står når elementet finnes.
  // Gjennomgangen av PR 2 (BL9, ECH6): en velger nettleseren ikke kan
  // (som :has i en eldre nettleser), gir ingen treff i stedet for en feil.
  function finnEn(velger) {
    try {
      return document.querySelector(velger);
    } catch {
      return null;
    }
  }
  function fyllInn(innhold) {
    for (const el of innhold.querySelectorAll("[data-krever]")) {
      let finnesDet = false;
      try {
        finnesDet = document.querySelector(el.dataset.krever) !== null;
      } catch {
        finnesDet = false;
      }
      if (!finnesDet) el.remove();
    }
    for (const el of innhold.querySelectorAll("[data-symbol]")) {
      const s = symbolet();
      if (s) el.textContent = s;
      else (el.closest("p") || el).remove();
    }
    for (const el of innhold.querySelectorAll("[data-tekst-fra]")) {
      const kilde = finnEn(el.dataset.tekstFra);
      // Story 8.38 (AK45): uten kolon til slutt, som «Desember samlet:».
      if (kilde) el.textContent = kilde.textContent.trim().replace(/:$/, "");
      else (el.closest("li") || el).remove();
    }
    // Svaret på S9 (10.12 kl. 00:05): elementene en kopi står i, som
    // «nav.periodevalg>ul>li» eller «details.tallene[open]».
    const omslag = (kopi, spes) => {
      let ytre = null;
      let indre = null;
      for (const ledd of spes.split(">")) {
        const m = ledd.match(/^([a-z]+)((?:\.[\w-]+)*)((?:\[[\w-]+\])*)$/);
        const e = document.createElement(m[1]);
        if (m[2]) e.className = m[2].slice(1).split(".").join(" ");
        for (const a of m[3].match(/[\w-]+/g) || []) e.setAttribute(a, "");
        if (indre) indre.append(e);
        else ytre = e;
        indre = e;
      }
      indre.append(kopi);
      return ytre;
    };
    for (const el of innhold.querySelectorAll("[data-klon]")) {
      const kilde = finnEn(el.dataset.klon);
      let kopi = null;
      if (kilde) kopi = kilde.cloneNode(true);
      else if (el.dataset.klonReserve) {
        // Svaret på S9: knappen fra appen når siden ikke har den, som
        // «button.knapp.liten|Angre»: elementet med klassene, og teksten.
        const [spes, tekst] = el.dataset.klonReserve.split("|");
        const [tag, ...klasser] = spes.split(".");
        kopi = document.createElement(tag);
        if (klasser.length) kopi.className = klasser.join(" ");
        if (tag === "button") kopi.type = "button";
        kopi.textContent = tekst || "";
      }
      if (!kopi) {
        (el.closest("li") || el).remove();
        continue;
      }
      // Story 8.38 (AK49): en klasse på kopien, som «valgt» på en valgbrikke.
      if (el.dataset.klonKlasse) kopi.classList.add(...el.dataset.klonKlasse.split(" "));
      // Gjennomgangen av 8.38 (BL5, ECH11): kopien uten avkrysningen fra
      // siden, så bare ett valg i en gruppe ser valgt ut.
      if (el.dataset.klonUten === "checked") {
        for (const k of [kopi, ...kopi.querySelectorAll("input")]) {
          if ("checked" in k) k.checked = false;
          k.removeAttribute("checked");
        }
      }
      for (const k of [kopi, ...kopi.querySelectorAll("[id]")]) k.removeAttribute("id");
      for (const a of [kopi, ...kopi.querySelectorAll("a")]) if (a.tagName === "A") a.removeAttribute("href");
      // Gjennomgangen av PR 2 (ECH7): ingen telling fra siden, og ingen
      // kontroll som kan få fokus eller krysses av i boksen.
      for (const k of kopi.querySelectorAll(".antall, .skjult")) k.remove();
      for (const k of [kopi, ...kopi.querySelectorAll("input, button, a, select")]) {
        if (!k.matches("input, button, a, select")) continue;
        k.setAttribute("tabindex", "-1");
        if ("disabled" in k) k.disabled = true;
        k.removeAttribute("name");
      }
      const liste = document.createElement("ul");
      liste.className = "omvisning-klon";
      liste.inert = true;
      liste.append(el.dataset.klonOmslag ? omslag(kopi, el.dataset.klonOmslag) : kopi);
      el.replaceWith(liste);
    }
  }

  // Steg 3: hjelpen for Signalstyrke åpnes til venstre fra 1056 px, uten å
  // endre brukerens valg i sessionStorage, og lukkes når steget forlates.
  function aapneHjelpen() {
    const knapp = document.querySelector('button.hjelpeknapp[popovertarget="hjelp-signalstyrke"]');
    const felt = document.getElementById("hjelp-signalstyrke");
    if (!knapp || !felt) return;
    hjelpen = { felt, venstre: rot.classList.contains("felt-venstre") };
    if (window.innerWidth >= O.BRED) rot.classList.add("felt-venstre");
    // Svaret 09.12 kl. 01:35 på G11: til venstre også når «Mine notater» er
    // åpent til høyre (stil.css, omvisning-hjelpen).
    rot.classList.add("omvisning-hjelpen");
    flyttTekst();
    // Gjennomgangen av PR 1 (BL5): smalere enn 1056 px får plassen under «?»
    // høyden sin etter at feltet er åpnet, så ringene tegnes på nytt da.
    // Svaret på G10: hjelpen gir feltet fokus når det åpnes, så boksen får
    // det tilbake, og tastaturet når «Neste» uten å gå gjennom siden.
    felt.addEventListener(
      "toggle",
      () => {
        paaNytt();
        if (boksen) boksen.focus({ preventScroll: true });
      },
      { once: true }
    );
    if (!felt.matches(":popover-open")) trykkSelv(knapp);
  }
  // Gjennomgangen av PR 1 (AKF8): «Flytt til høyre» når feltet står til venstre.
  function flyttTekst() {
    const venstre = rot.classList.contains("felt-venstre");
    for (const k of document.querySelectorAll(".hjelpevindu button.flytt")) {
      k.textContent = venstre ? "Flytt til høyre" : "Flytt til venstre";
    }
  }
  function lukkHjelpen() {
    if (!hjelpen) return;
    try {
      const aapent = hjelpen.felt.matches(":popover-open");
      // Esc i steg 3: hjelpen har alt lukket feltet, og hendelsen kommer etterpå.
      if (aapent || hjelpen.lukketAvEsc) {
        // G10: hjelpen gir «?» fokus når feltet lukkes; står omvisningen
        // fortsatt, får boksen det tilbake.
        hjelpen.felt.addEventListener(
          "toggle",
          () => {
            if (boksen) boksen.focus({ preventScroll: true });
            // Gjennomgangen av rettingene (ECH8): er omvisningen lukket, får
            // det avslutt ga fokus, det tilbake, ikke «?» i tabellen.
            else if (fokusEtter && document.contains(fokusEtter)) fokusEtter.focus({ preventScroll: true });
          },
          { once: true }
        );
        if (aapent) hjelpen.felt.hidePopover();
      }
    } catch {
      // Uten popover i nettleseren er det ingenting å lukke.
    }
    rot.classList.remove("omvisning-hjelpen");
    rot.classList.toggle("felt-venstre", hjelpen.venstre);
    hjelpen = null;
    flyttTekst();
  }

  // Steg 25: tabellen i børsometeret er åpen fra start. Har brukeren lukket
  // den, åpner steget den, og lukker den igjen når steget forlates
  // (spørsmål 11).
  let tabellen = null;
  function aapneTabellen() {
    const d = document.querySelector("details.tallene");
    if (d && !d.open) {
      d.open = true;
      tabellen = d;
    }
  }
  function lukkTabellen() {
    if (tabellen) tabellen.open = false;
    tabellen = null;
  }

  // Steg 27: panelet «Mine notater» åpnes på venstre side fra 1056 px, og
  // lukkes og settes tilbake når steget forlates, også i localStorage, så
  // brukerens valg står (del 5). Smalere ringes bare knappen (spørsmål 6).
  let panelet = null;
  function aapnePanelet() {
    const panel = document.getElementById("notatpanel");
    const knappen = document.getElementById("notatknapp");
    const bred = window.matchMedia("(min-width: 1056px)").matches;
    if (!panel || !knappen || !bred) return;
    panelet = {
      panel,
      venstre: rot.classList.contains("panel-venstre"),
      aapent: les("localStorage", NOTATPANEL.AAPENT),
      siden: les("localStorage", NOTATPANEL.SIDEN),
      // Svaret 09.12 kl. 01:35 på G14: et panel som alt er åpent, ringes og
      // flyttes til venstre som ellers, så boksen ikke dekker det, og står
      // åpent etter steget.
      varAapent: !panel.hidden,
    };
    rot.classList.add("panel-venstre");
    const flytt = panel.querySelector("button.panelflytt");
    if (flytt) flytt.textContent = NOTATPANEL.flyttTekst(true);
    if (panelet.varAapent) return;
    trykkSelv(knappen);
    // G13: panelskriptet lagrer «åpent» når knappen trykkes. Det gamle valget
    // skrives tilbake med en gang, så en ny lasting, en lenke eller Tilbake i
    // steg 27 ikke lar panelet stå åpent etterpå.
    skriv("localStorage", NOTATPANEL.AAPENT, panelet.aapent);
  }
  function lukkPanelet() {
    if (!panelet) return;
    const { panel, venstre, aapent, siden } = panelet;
    const varAapent = panelet.varAapent;
    panelet = null;
    // Gjennomgangen av rettingene (ECH7): det brukeren har gjort med panelet i
    // steget («Lukk», «Flytt» eller et notat), står. Valget fra før skrives
    // tilbake bare der localStorage fortsatt har det omvisningen la der.
    const aapentNaa = les("localStorage", NOTATPANEL.AAPENT);
    const sidenNaa = les("localStorage", NOTATPANEL.SIDEN);
    if (!panel.hidden && !varAapent && aapentNaa === aapent) {
      const lukk = panel.querySelector("button.panellukk");
      if (lukk) trykkSelv(lukk);
    }
    if (aapentNaa === aapent) skriv("localStorage", NOTATPANEL.AAPENT, aapent);
    const egenSide = sidenNaa !== siden;
    const venstreEtter = egenSide ? NOTATPANEL.venstre(sidenNaa) : venstre;
    rot.classList.toggle("panel-venstre", venstreEtter);
    const flytt = panel.querySelector("button.panelflytt");
    if (flytt) flytt.textContent = NOTATPANEL.flyttTekst(venstreEtter);
  }

  function forlatSteget() {
    lukkHjelpen();
    lukkTabellen();
    lukkPanelet();
    fjernRingene();
  }

  function rydd() {
    forlatSteget();
    naa = -1;
    if (boksen) boksen.remove();
    boksen = null;
    if (observatoeren) observatoeren.disconnect();
    observatoeren = null;
    document.body.classList.remove("omvisning-aapen");
    document.body.style.paddingBottom = "";
    document.removeEventListener("keydown", tast);
    window.removeEventListener("keydown", foerTasten, true);
    document.removeEventListener("scroll", rullet, true);
    window.removeEventListener("resize", paaNytt);
    document.removeEventListener("click", etterKlikk, true);
    document.removeEventListener("toggle", etterKlikk, true);
    document.removeEventListener("focusin", fang);
    window.removeEventListener("keydown", retningen, true);
    for (const type of STOPPES) window.removeEventListener(type, stoppUtenfor, true);
  }
  // Gjennomgangen av PR 2 (ECH10): etter et klikk eller når tabellen åpnes
  // eller lukkes, tegnes ringene på nytt når siden har endret seg.
  function etterKlikk() {
    setTimeout(paaNytt, 0);
  }

  function avslutt() {
    const s = steg[naa];
    skriv("sessionStorage", O.STEGET, null);
    rydd();
    // Steg 8 sorterte tabellen: tilbake til standardrekkefølgen (spørsmål 18).
    if (s && s.handling === "sorter" && her() === s.adresse) {
      gaa(O.ADRESSE.oversikt);
      return;
    }
    const tilbake =
      fokusFoer && fokusFoer !== document.body && document.contains(fokusFoer)
        ? fokusFoer
        : document.querySelector("button.omvisning-start:not([hidden])");
    fokusEtter = tilbake;
    if (tilbake) tilbake.focus();
  }

  // Svaret 09.12 kl. 01:35 på G4: hjelpens lytter lukker vinduet før denne
  // ser tasten, så om et hjelpevindu var åpent, leses i fangstfasen, før
  // begge. Esc i et vindu brukeren har åpnet, lukker bare vinduet.
  let vinduVedTasten = null;
  function foerTasten(e) {
    if (e.key === "Escape") vinduVedTasten = document.querySelector(".hjelpevindu:popover-open");
  }
  function tast(e) {
    if (!boksen) return;
    const aapent = e.key === "Escape" ? vinduVedTasten : null;
    vinduVedTasten = null;
    const felt = e.target;
    if (felt && felt.matches && felt.matches('input[type="search"]') && felt.value) return;
    if (O.skalLukke(e.key, aapent !== null, hjelpen !== null && aapent === hjelpen.felt)) {
      e.preventDefault();
      if (hjelpen !== null && aapent === hjelpen.felt) hjelpen.lukketAvEsc = true;
      avslutt();
    }
  }
  // G9: ringene følger med når tabellen rulles sidelengs i boksen sin.
  let venterRullingen = false;
  function rullet(e) {
    if (e.target === document || venterRullingen) return;
    venterRullingen = true;
    requestAnimationFrame(() => {
      venterRullingen = false;
      paaNytt();
    });
  }

  function paaNytt() {
    if (naa < 0 || !boksen) return;
    document.body.style.paddingBottom = boksen.offsetHeight + 32 + "px";
    tegnRingene(steg[naa]);
  }
  let observatoeren = null;

  function knapp(tekst, klasse, handling) {
    const b = document.createElement("button");
    b.type = "button";
    b.className = klasse;
    b.textContent = tekst;
    b.addEventListener("click", handling);
    return b;
  }

  function sjekk(s) {
    return finnes(s);
  }

  // Story 8.48: stegene delen som er valgt under «Omvisning», hopper over.
  function forDelen() {
    return O.hoppForDelen(steg, les("sessionStorage", O.DELEN));
  }
  // Del 1 er gått gjennom: «Utforsk selv» eller «Fortsett til del 2»
  // (gruppens svar 14.12 kl. 01:08). «Lukk» og Esc stopper bare denne gangen,
  // og hele omvisningen, som ikke har valgsteget, stopper ikke selvåpningen.
  function del1Ferdig() {
    skriv("localStorage", vist, O.DEL1);
  }

  function gaaTil(i, retning) {
    const h = [...hopp(), ...forDelen()];
    const j = O.nesteSteg(steg, i, retning, SIDE, her(), sjekk, h);
    if (j < 0) return avslutt();
    const s = steg[j];
    if (!O.her(s, SIDE, her())) {
      const adresse = O.adresse(s, aksjen());
      if (!adresse) return gaaTil(j + retning, retning);
      forlatSteget();
      skriv("sessionStorage", O.STEGET, O.tilstand(j, retning, adresse, s.nr));
      gaa(adresse);
      return;
    }
    vis(j);
  }

  // Story 8.48 (instruksjonen, steg 3): mens omvisningen er åpen, kan man
  // ikke trykke på siden bak, bare på knappene i boksen, så bare omvisningen
  // gjør det stegene viser. Gjennomgangen av 8.48 (M2, valg b): ikke et lag
  // over siden, men lyttere i fangstfasen, før siden ser hendelsen, som
  // stopper trykk utenfor boksen og hjelpen omvisningen selv har åpnet
  // (steg 3). Siden kan da rulles, også tabellen sidelengs på smal skjerm,
  // og musa når grafen. Et trykk på siden gir boksen fokus. Som med laget
  // stoppes bare det brukeren gjør (isTrusted), og omvisningens egne trykk
  // (trykkSelv) går gjennom. Nettleseren uten hode i testene kan ikke lage
  // ekte trykk, så window.omvisningSomBrukeren lar testene prøve det.
  const STOPPES = ["pointerdown", "mousedown", "click", "auxclick", "submit", "keydown"];
  let selv = false;
  function trykkSelv(el) {
    selv = true;
    try {
      el.click();
    } finally {
      selv = false;
    }
  }
  function iOmvisningen(el) {
    if (!(el instanceof Node)) return false;
    return boksen.contains(el) || (hjelpen !== null && hjelpen.felt.contains(el));
  }
  // Musa på rullefeltet til en boks som ruller, skal kunne dra i det.
  function paaRullefeltet(e) {
    const el = e.target;
    if (!(el instanceof Element) || el.clientWidth === 0) return false;
    const ruller = el.scrollWidth > el.clientWidth || el.scrollHeight > el.clientHeight;
    return ruller && (e.offsetX >= el.clientWidth || e.offsetY >= el.clientHeight);
  }
  function stoppUtenfor(e) {
    if (!boksen || selv || (!e.isTrusted && !window.omvisningSomBrukeren)) return;
    if (iOmvisningen(e.target)) return;
    if (e.type === "keydown") {
      // Bare tastene som trykker eller sender. Tab, Esc og piltastene virker,
      // og mellomrom på selve siden ruller den.
      if (e.key !== "Enter" && e.key !== " ") return;
      if (e.target === document.body || e.target === document.documentElement) return;
    }
    if (e.type === "mousedown" && paaRullefeltet(e)) return;
    e.stopImmediatePropagation();
    // pointerdown hindres ikke, så fingeren fortsatt kan rulle.
    if (e.type !== "pointerdown") e.preventDefault();
    if (e.type === "click") boksen.focus({ preventScroll: true });
  }
  // Gjennomgangen av 8.48 (L1): fokus som går ut av boksen, kommer tilbake
  // på den første knappen etter Tab og på den siste etter Shift+Tab, så
  // knappene kan nås begge veier.
  let bakover = false;
  function retningen(e) {
    if (e.key === "Tab") bakover = e.shiftKey;
  }
  function fang(e) {
    if (!boksen || boksen.contains(e.target)) return;
    if (hjelpen && hjelpen.felt.contains(e.target)) return;
    const knappene = [...boksen.querySelectorAll("button")].filter((b) => !b.disabled && !b.hidden);
    const maal = knappene.length ? knappene[bakover ? knappene.length - 1 : 0] : boksen;
    bakover = false;
    maal.focus({ preventScroll: true });
  }

  function lagBoksen() {
    fokusFoer = document.activeElement;
    boksen = document.createElement("div");
    boksen.className = "omvisning";
    boksen.setAttribute("role", "dialog");
    boksen.setAttribute("aria-modal", "true");
    boksen.setAttribute("aria-labelledby", "omvisning-tittel");
    boksen.tabIndex = -1;
    document.body.appendChild(boksen);
    document.addEventListener("focusin", fang);
    window.addEventListener("keydown", retningen, true);
    for (const type of STOPPES) window.addEventListener(type, stoppUtenfor, true);
    document.body.classList.add("omvisning-aapen");
    document.addEventListener("keydown", tast);
    window.addEventListener("keydown", foerTasten, true);
    document.addEventListener("scroll", rullet, true);
    window.addEventListener("resize", paaNytt);
    document.addEventListener("click", etterKlikk, true);
    document.addEventListener("toggle", etterKlikk, true);
    if (typeof ResizeObserver === "function") {
      // Ringene er en del av siden; de endrer ikke høyden, så ingen løkke.
      let venter = false;
      observatoeren = new ResizeObserver(() => {
        if (venter) return;
        venter = true;
        requestAnimationFrame(() => {
          venter = false;
          paaNytt();
        });
      });
      observatoeren.observe(document.body);
    }
  }

  function vis(j) {
    const s = steg[j];
    forlatSteget();
    merkMangler();
    const h = [...hopp(), ...manglet(), ...forDelen()];
    naa = j;
    skriv("sessionStorage", O.STEGET, O.tilstand(j, 1, her(), s.nr));
    if (!boksen) lagBoksen();
    boksen.replaceChildren();
    // Gjennomgangen av 8.48 (L4): i steg 3 åpner omvisningen hjelpen utenfor
    // boksen, så boksen er ikke modal for skjermleseren der.
    boksen.setAttribute("aria-modal", s.handling === "hjelpen" ? "false" : "true");
    // Story 8.42 (spørsmål 27): en smalere boks i steget (omvisning.py, boks).
    boksen.classList.toggle("omvisning-smal", s.boks === "smal");
    boksen.classList.toggle("oeverst", s.boks === "oeverst");
    boksen.classList.toggle("bred", s.boks === "bred");
    const teller = document.createElement("p");
    teller.className = "omvisning-teller";
    teller.textContent = O.teller(steg, j, h);
    const tittel = document.createElement("h2");
    tittel.id = "omvisning-tittel";
    tittel.textContent = s.tittel;
    // Panelet og tabellen åpnes før teksten fylles inn, så «Flytt til høyre»
    // står med teksten knappen har.
    if (s.handling === "panelet") aapnePanelet();
    if (s.handling === "tabellen") aapneTabellen();
    const innhold = document.createElement("div");
    innhold.className = "omvisning-innhold";
    // Teksten er laget av appen (omvisning.py), med verdiene escapet der.
    // DOMParser kjører ingen skript, og skriptet henter ingenting.
    const tolket = new DOMParser().parseFromString(s.html || "", "text/html");
    innhold.append(...tolket.body.childNodes);
    fyllInn(innhold);
    const lov = O.knappene(steg, j, SIDE, her(), sjekk, h);
    const knappene = document.createElement("div");
    knappene.className = "omvisning-knapper";
    const tilbake = knapp("Tilbake", "omvisning-tilbake", () => gaaTil(j - 1, -1));
    tilbake.disabled = !lov.tilbake;
    // Story 8.48 (instruksjonen, steg 2): «Tilbake» og «Neste» står på samme
    // sted i alle steg, også i valgsteget og det siste. Knappen som avslutter,
    // har sin egen plass: «Lukk», «Utforsk selv» i valgsteget og «Ferdig» i
    // det siste steget. I valgsteget står «Fortsett til del 2» der «Neste» står.
    const neste = s.valg
      ? knapp("Fortsett til del 2", "omvisning-neste omvisning-fortsett", () => {
          del1Ferdig();
          gaaTil(j + 1, 1);
        })
      : knapp("Neste", "omvisning-neste", () => gaaTil(j + 1, 1));
    neste.disabled = lov.ferdig && !s.valg;
    let lukk;
    if (s.valg) {
      lukk = knapp("Utforsk selv", "omvisning-lukk omvisning-utforsk", () => {
        del1Ferdig();
        avslutt();
      });
    } else if (lov.ferdig) lukk = knapp("Ferdig", "omvisning-lukk omvisning-ferdig", avslutt);
    else lukk = knapp("Lukk", "omvisning-lukk", avslutt);
    knappene.append(lukk, tilbake, neste);
    boksen.append(teller, tittel, innhold, knappene);
    document.body.style.paddingBottom = boksen.offsetHeight + 32 + "px";
    if (s.handling === "hjelpen") aapneHjelpen();
    rull(s);
    tegnRingene(s);
    boksen.focus({ preventScroll: true });
  }

  // Story 8.48: omvisningen i to deler. Uten deler (den gamle rekkefølgen)
  // er alt som før 8.48.
  const toDeler = steg.some((s) => s.del > 0);

  // delen: "1", "2" eller "hele" (story 8.48), eller ingen uten deler.
  function start(delen) {
    if (boksen) avslutt();
    if (!toDeler) skriv("localStorage", vist, "ja");
    skriv("sessionStorage", iFanenNoekkel, "1");
    skriv("sessionStorage", O.DELEN, toDeler && typeof delen === "string" ? delen : null);
    skriv("sessionStorage", O.AKSJEN, null);
    skriv("sessionStorage", O.HOPP, null);
    skriv("sessionStorage", O.MANGLER, null);
    const foerste = O.ADRESSE.oversikt;
    if (!O.startHer(SIDE, her())) {
      skriv("sessionStorage", O.STEGET, O.tilstand(0, 1, foerste));
      gaa(foerste);
      return;
    }
    lesOversikten();
    gaaTil(0, 1);
  }

  // Story 8.48 (instruksjonen, steg 2): «Omvisning» øverst åpner et lite
  // valg mellom del 1, del 2 og hele omvisningen, i boksen der omvisningen
  // står.
  const VALGENE = [
    ["Del 1: Hvilke aksjer skilte seg ut – og hvorfor?", "1"],
    ["Del 2: Slik bruker du resten av appen", "2"],
    ["Hele omvisningen", "hele"],
  ];
  function visValget() {
    if (!toDeler) return start();
    if (boksen) avslutt();
    lagBoksen();
    boksen.classList.remove("omvisning-smal", "oeverst", "bred");
    const tittel = document.createElement("h2");
    tittel.id = "omvisning-tittel";
    tittel.textContent = "Omvisning";
    const valget = document.createElement("div");
    valget.className = "omvisning-valget";
    for (const [tekst, delen] of VALGENE) valget.append(knapp(tekst, "omvisning-del", () => start(delen)));
    const knappene = document.createElement("div");
    knappene.className = "omvisning-knapper";
    knappene.append(knapp("Lukk", "omvisning-lukk", avslutt));
    boksen.append(tittel, valget, knappene);
    document.body.style.paddingBottom = boksen.offsetHeight + 32 + "px";
    boksen.focus({ preventScroll: true });
  }

  for (const b of document.querySelectorAll("button.omvisning-start[hidden]")) {
    b.hidden = false;
    b.addEventListener("click", () => visValget());
  }

  function oppstart() {
    const lagret = les("sessionStorage", O.STEGET);
    const videre = lagret === null ? null : O.fortsett(lagret, her(), steg.length, steg);
    if (videre && O.paaSiden(steg, videre.i, SIDE)) {
      if (SIDE === "oversikt") lesOversikten();
      gaaTil(videre.i, videre.retning);
      return;
    }
    // En annen side enn den omvisningen gikk til: den lukkes stille.
    if (lagret !== null) skriv("sessionStorage", O.STEGET, null);
    if (boksen) rydd();
    // Story 8.48: én gang hver gang appen åpnes, altså én gang i fanen, og
    // på del 1. Gangene telles i localStorage.
    const gangene = les("localStorage", vist);
    const iFanen = les("sessionStorage", iFanenNoekkel) !== null;
    if (O.skalAapneSelv(SIDE, gangene, iFanen) && her() === O.ADRESSE.oversikt) {
      if (toDeler) skriv("localStorage", vist, O.etterAapning(gangene));
      start("1");
    }
  }

  // Skriftene kan flytte siden når de er lastet: ringene tegnes på nytt.
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(paaNytt);
  // Etter resten av fila, så panelet for «Mine notater» har knappen sin
  // når steg 27 åpner det rett etter at siden er lastet.
  setTimeout(oppstart, 0);
  // En side fra hurtigbufferen ved «Tilbake» leser tilstanden på nytt.
  window.addEventListener("pageshow", (e) => {
    if (e.persisted) oppstart();
  });
})();

// Story 8.22 (spørsmål 8): søket i «Følg en aksje» mens man skriver. Alle
// radene står i siden; skriptet skjuler dem som ikke passer (som
// ferdige_lister.filtrer, gjennomgangen BH5) og sier hvor mange som vises.
// Story 8.26 (tillegg 17): også bransjene, omsetningen og sorteringen virker
// med en gang, med klikk og med tastaturet, uten å laste siden, og adressen
// følger valget. «Vis» står bare uten skriptet. Står her fordi sidene bare
// har ett skript (8.0f), og gjelder bare siden med lista.
(function () {
  // Flettingen av 8.22 inn i 8.25: testene laster skriptet i Node, uten side.
  if (typeof document === "undefined") return;
  const felt = document.querySelector("input[data-folgsok]");
  const lista = document.getElementById("foelgbare");
  if (!felt || !lista) return;
  const skjema = felt.form;
  const rader = Array.from(lista.querySelectorAll("tr[data-kode]"));
  const antall = document.getElementById("antall-vist");
  const filtrert = document.getElementById("antall-filtrert");
  const ingen = document.getElementById("ingen-treff");
  const tittel = document.getElementById("alle-tittel");
  const ordnet = document.getElementById("ordnet-etter");
  const alle = skjema.querySelector("a.valgbrikke");
  for (const knapp of skjema.querySelectorAll("button[type=submit]")) knapp.hidden = true;
  function valgte() {
    return Array.from(skjema.querySelectorAll("input[name=bransje]:checked")).map((i) => i.value);
  }
  function verdi(navn) {
    const i = skjema.querySelector(`input[name=${navn}]:checked`);
    return i ? i.value : "";
  }
  function oppdater() {
    const bransjer = valgte();
    const omsetning = verdi("omsetning");
    const sortering = verdi("sorter") || "omsatt";
    // Story 8.46 (AK7): treffene fra starten først, så sorteringen.
    rader.sort((a, b) => FOLGLISTA.foran(a.dataset, b.dataset, felt.value) || FOLGLISTA.sammenlign(a.dataset, b.dataset, sortering));
    lista.append(...rader);
    let vist = 0;
    let iFilteret = 0;
    for (const rad of rader) {
      const filter = FOLGLISTA.passer(rad.dataset, "", bransjer, omsetning);
      const med = filter && FOLGLISTA.passer(rad.dataset, felt.value, bransjer, omsetning);
      rad.hidden = !med;
      if (filter) iFilteret += 1;
      if (med) vist += 1;
    }
    if (antall) antall.textContent = String(vist);
    if (filtrert) filtrert.textContent = String(iFilteret);
    if (ingen) ingen.hidden = vist > 0;
    // Story 8.38 (AK10): grunnen til at lista er tom. En knapp under «Målt
    // omsetning» med 0 har sin egen grunn, ellers står teksten fra før.
    const grunn = ingen ? ingen.querySelector(".grunn") : null;
    if (grunn) {
      const valgtOmsetning = skjema.querySelector("input[name=omsetning]:checked");
      const merke = valgtOmsetning ? valgtOmsetning.closest("label") : null;
      const tom = omsetning && merke && merke.dataset.antall === "0";
      const noekkel = "grunn" + omsetning.charAt(0).toUpperCase() + omsetning.slice(1);
      grunn.textContent = (tom && ingen.dataset[noekkel]) || ingen.dataset.ingen;
    }
    if (ordnet) ordnet.hidden = sortering !== "omsatt";
    if (tittel) {
      const liste = bransjer.length > 1 ? bransjer.slice(0, -1).join(", ") + " og " + bransjer[bransjer.length - 1] : bransjer[0];
      tittel.textContent = "Alle som kan følges" + (liste ? " i " + liste : "");
    }
    if (alle) {
      alle.classList.toggle("valgt", bransjer.length === 0);
      if (bransjer.length === 0) alle.setAttribute("aria-current", "true");
      else alle.removeAttribute("aria-current");
    }
    const ledd = new URLSearchParams(new FormData(skjema));
    try {
      window.history.replaceState(null, "", "/folg?" + ledd.toString() + "#filteret");
    } catch {
      // Uten historikken virker lista likevel.
    }
  }
  felt.addEventListener("input", oppdater);
  skjema.addEventListener("change", oppdater);
  skjema.addEventListener("submit", (e) => {
    e.preventDefault();
    oppdater();
  });
  if (alle) {
    alle.addEventListener("click", (e) => {
      e.preventDefault();
      for (const i of skjema.querySelectorAll("input[name=bransje]:checked")) i.checked = false;
      oppdater();
    });
  }
})();


// Story 8.27 (gruppens svar 11.11 kl. 21:09–21:20): «Mine notater» i et
// panel fra knappen øverst. Fra 1056 px åpner knappen panelet fast i kanten,
// som hjelpefeltet (8.0f), og siden gir plass. Smalere, og uten skriptet, er
// knappen en lenke til notatene i Min liste. Om panelet er åpent, og hvilken
// side det står på, står i localStorage, så det huskes fra side til side og
// fra gang til gang. Avgjørelsene står i NOTATPANEL over.
// Story 8.37b (akseptkriterium 5): kvitteringen etter lagring står på siden
// som er hentet. Adressen ryddes, så den ikke kommer igjen når siden lastes
// på nytt. Uten skript står den til brukeren går videre.
(function () {
  if (typeof document === "undefined" || !/[?&]lagret=/.test(location.search)) return;
  const adresse = new URL(location.href);
  adresse.searchParams.delete("lagret");
  history.replaceState(history.state, "", adresse.pathname + adresse.search + adresse.hash);
})();

(function () {
  if (typeof document === "undefined") return;
  const panel = document.getElementById("notatpanel");
  const knapp = document.querySelector("a.notatknapp");
  if (!panel || !knapp) return;
  const P = NOTATPANEL;
  const BRED = window.matchMedia("(min-width: 1056px)");
  const rot = document.documentElement;
  const innhold = panel.querySelector(".notatpanel-innhold");
  const flytt = panel.querySelector("button.panelflytt");
  const mal = document.getElementById("notatpanel-mal");
  let hentet = false;

  // Er lagringen slått av, kaster localStorage, og panelet virker likevel.
  // Gjennomgangen (BH11): valgene står også her, så panelet holder seg
  // når lagringen er slått av og bredden endres.
  const minne = {};
  function les(noekkel) {
    try {
      return localStorage.getItem(noekkel);
    } catch {
      return noekkel in minne ? minne[noekkel] : null;
    }
  }
  function skriv(noekkel, verdi) {
    minne[noekkel] = verdi;
    try {
      if (verdi === null) localStorage.removeItem(noekkel);
      else localStorage.setItem(noekkel, verdi);
    } catch {
      // Lagringen er slått av.
    }
  }

  // Innholdet står i en <template> fra appen, så skriptet henter ingenting.
  // Det settes inn første gang panelet åpnes på siden.
  function hent() {
    if (hentet || !mal) return;
    hentet = true;
    innhold.replaceChildren(mal.content.cloneNode(true));
  }

  // Panelet står bare fra 1056 px. Smalere er knappen en lenke igjen.
  function vis(aapen, fokus) {
    const synlig = P.synlig(aapen, BRED.matches);
    // Gjennomgangen (ECH9): fokus i panelet som skjules, går til knappen.
    const fokusInne = panel.contains(document.activeElement);
    panel.hidden = !synlig;
    rot.classList.toggle("notatpanel-aapent", synlig);
    if (BRED.matches) {
      knapp.setAttribute("aria-controls", panel.id);
      knapp.setAttribute("aria-expanded", synlig ? "true" : "false");
      knapp.setAttribute("role", "button");
    } else {
      knapp.removeAttribute("aria-controls");
      knapp.removeAttribute("aria-expanded");
      knapp.removeAttribute("role");
    }
    if (synlig) {
      hent();
      if (fokus) panel.focus({ preventScroll: true });
    } else if (fokusInne) {
      knapp.focus({ preventScroll: true });
    }
  }

  function side(venstre) {
    rot.classList.toggle("panel-venstre", venstre);
    flytt.textContent = P.flyttTekst(venstre);
  }

  knapp.addEventListener("click", (e) => {
    if (!BRED.matches) return;
    e.preventDefault();
    const verdi = P.etterKnappen(panel.hidden);
    skriv(P.AAPENT, verdi);
    vis(verdi === "ja", verdi === "ja");
  });
  // Mellomrom åpner også, som en knapp, når lenken er en knapp.
  // Gjennomgangen (BH9): ikke på nytt mens tasten holdes inne.
  knapp.addEventListener("keydown", (e) => {
    if (e.key === " " && BRED.matches && !e.repeat) {
      e.preventDefault();
      knapp.click();
    }
  });

  function lukk() {
    skriv(P.AAPENT, null);
    vis(false);
    knapp.focus();
  }
  panel.querySelector("button.panellukk").addEventListener("click", lukk);

  flytt.addEventListener("click", () => {
    const verdi = P.flytt(rot.classList.contains("panel-venstre"));
    side(P.venstre(verdi));
    skriv(P.SIDEN, verdi);
  });

  // Gjennomgangen (BH8): uten popover i nettleseren kaster velgeren.
  function annenAapen() {
    if (document.querySelector(".omvisning")) return true;
    try {
      return Boolean(document.querySelector(".hjelpevindu:popover-open"));
    } catch {
      return false;
    }
  }
  // Gjennomgangen (ECH4): på vei ned, før hjelpen og omvisningen lukker seg
  // på Esc, så ett trykk bare lukker den øverste.
  document.addEventListener(
    "keydown",
    (e) => {
      if (P.escLukker(e.key, e.defaultPrevented, panel.hidden, panel.contains(document.activeElement), annenAapen())) {
        lukk();
      }
    },
    true,
  );

  BRED.addEventListener("change", () => vis(les(P.AAPENT) === "ja", false));

  function start() {
    side(P.venstre(les(P.SIDEN)));
    // Etter lagring sender appen tilbake med #notatpanel, så panelet står
    // åpent også når lagringen er slått av.
    const fraSkjema = P.fraSkjema(location.hash);
    const kort = P.kortet(location.hash);
    if (fraSkjema) {
      skriv(P.AAPENT, "ja");
      // Gjennomgangen (BH1): ankeret tas bort, så «Lukk» varer også når
      // siden lastes på nytt.
      history.replaceState(history.state, "", location.pathname + location.search);
    }
    vis(P.aapentVedStart(les(P.AAPENT), fraSkjema ? P.ANKER : ""), fraSkjema);
    // Story 8.37b: etter «Legg til» og «Slett» står kortet øverst i panelet.
    if (kort && !panel.hidden) {
      const el = Array.from(panel.querySelectorAll("[data-notatkort]")).find((k) => k.dataset.notatkort === kort);
      if (el) el.scrollIntoView({ block: "start" });
    }
  }
  start();
  // Gjennomgangen (ECH5): en side fra hurtigbufferen ved «Tilbake» har
  // gamle notater og kanskje en tekst som alt er lagret, så den lastes på
  // nytt når panelet var satt inn.
  window.addEventListener("pageshow", (e) => {
    if (!e.persisted) return;
    if (hentet) location.reload();
    else start();
  });
})();

// Story 8.42 (AK6, spørsmål 8, gruppens svar 10.12 kl. 20:05): en dag valgt i
// kalenderen i datofeltet vises med en gang, på alle fire sidene. Nettleseren
// sier ikke om datoen kom fra kalenderen eller fra tastaturet, så skjemaet
// sendes ved change bare når ingen tast er trykket i feltet siden siden ble
// vist, eller siden feltet sist ble trykket på med musa eller fingeren. Har
// man trykket en tast, sender Enter eller «Vis dagen». Datoen må være hel og
// mellom min og max. Uten skriptet virker «Vis dagen» som før.
(function () {
  if (typeof document === "undefined") return;
  const felt = document.getElementById("velg-dag");
  if (!felt || !felt.form) return;
  let tastet = false;
  felt.addEventListener("keydown", (e) => {
    if (e.key !== "Enter" && e.key !== "Tab") tastet = true;
  });
  felt.addEventListener("pointerdown", () => {
    tastet = false;
  });
  felt.addEventListener("change", () => {
    const verdi = felt.value;
    if (tastet || !/^[0-9]{4}-[0-9]{2}-[0-9]{2}$/.test(verdi)) return;
    if ((felt.min && verdi < felt.min) || (felt.max && verdi > felt.max)) return;
    if (typeof felt.form.requestSubmit === "function") felt.form.requestSubmit();
    else felt.form.submit();
  });
})();

// Story 8.44 (AK35, beskjeden 11.12 kl. 21:16, spørsmål 24 og 25): et trykk
// på stjernen, inn i eller ut av Min liste, lar siden stå der den sto. Før
// skjemaet sendes, husker skriptet hvor raden og raden over sto i vinduet, og
// etter svaret ruller det så raden, eller raden over når raden er borte, står
// på samme sted. Er raden øverst, brukes raden under i stedet for raden over.
// Uten skriptet lander siden som før, ved raden eller ved «Aksjene»
// (#aksjetoppen). Bare stjernene; «Lagre og følg med» lander som før.
// Story 8.45 (analysen 13.12 kl. 11:42): plassen leses og slettes med en gang
// skriptet kjører, ikke i et skjermbilde etter «load», så siden der stjernen
// ble trykket, ikke kan ta plassen som er ment for neste side. Med plassen
// lagret legger skriptet plass=lagret i skjemaet, og svaret kommer uten
// ankeret. Plassen rettes når skriptet kjører, når skriftene er lastet og ved
// «load», uten ventetider.
(function () {
  if (typeof document === "undefined") return;
  const NOEKKEL = "ose-stjernen";
  const raden = (id) => {
    const el = id && document.getElementById(id);
    const tr = el && el.closest("tr");
    return tr && tr.getClientRects().length ? tr : null;
  };
  const radene = () => Array.from(document.querySelectorAll('tr [id^="rad-"]')).map((el) => el.closest("tr"));
  document.addEventListener("submit", (e) => {
    const skjema = e.target;
    if (!(skjema instanceof HTMLFormElement) || !skjema.classList.contains("stjerne")) return;
    const tr = skjema.closest("tr");
    if (!tr) return;
    const alle = radene();
    const i = alle.indexOf(tr);
    const over = alle[i - 1] || alle[i + 1];
    // Gjennomgangen 14.12 (ECH1): uten en rad over eller under, når den siste
    // raden i Min liste tas ut, lagres ingen plass. Da sender appen tilbake
    // med ankeret som før (#rad-… eller #aksjetoppen).
    if (!over) return;
    const overId = over.querySelector('[id^="rad-"]').id;
    try {
      sessionStorage.setItem(
        NOEKKEL,
        JSON.stringify({
          id: skjema.id,
          topp: tr.getBoundingClientRect().top,
          over: overId,
          overTopp: over.getBoundingClientRect().top,
          tid: Date.now(),
          // Når siden der stjernen ble trykket, ble åpnet. Neste side ble
          // åpnet senere, målt med samme klokke.
          aapnet: performance.timeOrigin,
          // Gjennomgangen 14.12 (BL4): appen sender tilbake til samme sti,
          // så plassen brukes bare der.
          sti: location.pathname,
        }),
      );
      // Med plassen lagret sender appen tilbake uten ankeret, så nettleseren
      // ikke ruller dit.
      if (!skjema.querySelector('input[name="plass"]')) {
        const felt = document.createElement("input");
        felt.type = "hidden";
        felt.name = "plass";
        felt.value = "lagret";
        skjema.append(felt);
      }
    } catch (_feil) {
      // Uten sessionStorage lander siden som før.
    }
  });
  let lagret = null;
  try {
    lagret = JSON.parse(sessionStorage.getItem(NOEKKEL) || "null");
    // En plass som er lagret etter at denne siden ble åpnet, er lagret av
    // siden selv og ment for neste side, så den blir liggende.
    if (lagret && !(lagret.aapnet < performance.timeOrigin)) lagret = null;
    else sessionStorage.removeItem(NOEKKEL);
  } catch (_feil) {
    lagret = null;
  }
  if (!lagret || Date.now() - lagret.tid > 30000) return;
  // Gjennomgangen 14.12 (BL4, ECH3): en plass for en annen side, eller en
  // side som er åpnet med et anker, brukes ikke. Den er slettet over.
  if (lagret.sti !== location.pathname || location.hash) return;
  let tr = raden(lagret.id);
  let topp = lagret.topp;
  if (!tr && lagret.over) {
    tr = raden(lagret.over);
    topp = lagret.overTopp;
  }
  if (!tr || topp === null) return;
  let selv = false;
  const stopp = () => {
    selv = true;
  };
  for (const hendelse of ["wheel", "touchstart", "keydown", "mousedown"]) {
    window.addEventListener(hendelse, stopp, { once: true, passive: true });
  }
  const juster = () => {
    if (selv || !tr.isConnected) return;
    const avvik = tr.getBoundingClientRect().top - topp;
    if (Math.abs(avvik) > 0.5) window.scrollBy(0, avvik);
  };
  juster();
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(juster);
  if (document.readyState === "complete") juster();
  else window.addEventListener("load", juster);
})();
