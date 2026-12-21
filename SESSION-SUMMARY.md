# Sažetak sesije — 2026-10-12 do 2026-12-21 (uvod za tekuće održavanje)

> Ova datoteka je namijenjena tebi (vlasniku) kao podsjetnik, i Claudeu kao
> brz uvod u novu sesiju. Kopiraj tekst ispod crte kao prvu poruku u novoj
> sesiji. `RESUME-PROMPT.md` je za scenarij "nitko nije dirao kod
> mjesecima"; ovo je kraći uvod za aktivno održavanje.

---

Nastavljam tekuće održavanje portala Kam denes (kamdenes.hr). Sve je
commitano i pushano na `main`. **Prvo pročitaj `OTVORENI-ZADACI.md`** (živi
popis), zatim `automation/IZVORI.md` (status svih izvora scrapera); detalji
što/zašto su u `CHANGELOG.md` (unosi 2026-10-12 do 2026-12-21) i
`DECISIONS.md` (ADR-020 dopune), infrastruktura i pristupi u `HANDOFF.md`.
Dokumentacija je 2026-12-21 usklađena sa stanjem.

## Što je napravljeno u zadnjoj sesiji
1. **`/pdf`** — zamijenjena nova verzija PDF uređivača (SEO meta i
   `pdf-addons.js` zadržani; pri svakoj zamjeni ih treba ubaciti iz stare
   verzije). Prvi deploy pao zbog Vercelove greške, riješeno praznim commitom.
2. **`izmjera.kamdenes.hr`** — zasebna statična stranica "Digitalna izmjera"
   (mapa `F:\PYTHON\kam_ve_iti\izmjera`, NIJE u repou) kao Vercel projekt
   `izmjera`; deploy ručno: `npx vercel deploy --prod --yes --scope kamveiti`.
   `vercel.json` nosi sigurnosna zaglavlja; `robots.txt` je namjerno
   `Disallow: /` do tvog odobrenja za indeksiranje.
3. **Scraper:** mnovine.hr preskače SVE filmske projekcije (URL `film-…`);
   dodan novi izvor **medjimurski.hr** (adapter + n8n čvor, prvi run 5 novih /
   5 duplikata / 3 neizvjesno — provjeri datume u `pending_review`);
   analizirani i odbačeni sjever.hr i regionalni.com; medjimurjepress.net
   blokiran/preskočen. Sve u `automation/IZVORI.md`.
4. **Dokumentacija** usklađena (HANDOFF, OTVORENI-ZADACI, automation/README,
   DECISIONS ADR-020 dopuna, CHANGELOG, n8n workflow predložak).

## Stanje na koje pripaziti
- **Oracle Cloud:** Free Trial istekao 2026-11-05 bez dovršene nadogradnje na
  Pay As You Go; resursi izvan Always Free brišu se do **2026-12-04**
  (provjeri je li taj rok već prošao!); 2026-12-21 se nisi mogao prijaviti.
  VM "kamdenes n8n" (A1, Ubuntu 24.04 Minimal) je kreiran 2026-10-29, stanje
  nepoznato. Otvorena i odluka: Oracle vs. GitHub Actions vs. mali VPS.
  Docker/Caddy postavke za server Claude piše tek uz tvoje izričito odobrenje.
- **mnovine.hr** i dalje blokira scraper (403) — čeka tvoja odluka (isključiti
  izvor ili zamoliti da propuste `KamDenesBot`). Medjimurjepress se ne dira.
- **Docker Desktop mora biti pokrenut** da dnevni n8n cron radi; nakon izmjene
  `automation/*.py` treba `cd automation/deploy` → `docker compose up -d --build automation`;
  izmjena `n8n/scraper-workflow.json` ne mijenja uvezeni workflow.
- **GSC:** novi izvoz je zakasnio (planiran oko 2026-11-06); WebSite JSON-LD
  (commit `bda7f88`) provjeri na produkciji i zatraži indeksiranje naslovnice.
  Otvorene sitnice u `OTVORENI-ZADACI.md` (4 događaja s krivom godinom,
  interni linkovi, 404 za nepostojeći slug).
- **Supabase** mail o Pro planu (2026-11) bio je marketinški, ne obaveza;
  stvarnu potrošnju vidi Settings → Usage.
- **GitHub:** uključi Dependabot alerts i security updates (Claude to ne može).

**Moj zadatak za ovu sesiju:**

[OVDJE OPISATI NOVI ZADATAK]
