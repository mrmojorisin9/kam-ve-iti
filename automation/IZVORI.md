# Izvori događaja — status

Živa bilješka o svim izvorima koje smo razmatrali za scraper (uspješno i
neuspješno). Ažurirati kad se status nekog izvora promijeni ili kad se
analizira novi. Tehnički detalji pojedinih adaptera su u njihovim docstringovima
(`automation/adapters/`), odluke u `DECISIONS.md` (ADR-020), a postupak
procjene novog izvora u `README.md` ("Razmotreni i odbačeni izvori").

_Zadnje ažuriranje: 2026-12-21_

## Sažetak

| Izvor | Tip | Status | Adapter / n8n |
|---|---|---|---|
| emedjimurje.net.hr | tribe-events (WordPress) | ✅ radi | `emedjimurje` |
| mnovine.hr | tribe-events (WordPress) | ⚠️ blokira scraper (403) | `mnovine` |
| prelog.hr | vlastiti CMS (HTML) | ✅ radi | `prelog` |
| evento.sh | javni REST API | ✅ radi | `evento` |
| eventinfo.com.hr | javni JSON endpoint | ✅ radi | `eventinfo` |
| medjimurski.hr | vlastiti HTML (`mn-card`) | ✅ radi (od 2026-12-21) | `medjimurski` |
| Lokalni `.jsonl` (FB scraper) | ručni uvoz | ✅ radi | `uvoz` |
| visitmedimurje.com | — | ❌ odbačen | — |
| msm.hr | — | ❌ odbačen | — |
| medjimurjepress.net | WordPress, vijesti | ⛔ odbačen 2026-08-07; 2026-12-21 i ne odgovara, ne dirati | — |
| sjever.hr | EasyDNN (HTML) | ❌ odbačen | — |
| regionalni.com | WordPress, vijesti | ❌ odbačen | — |

## Aktivni izvori

### emedjimurje.net.hr/dogadjaji/lista/ — pilot
Plugin "The Events Calendar", zajednička klasa `TribeEventsListAdapter`.
Prozor 30 dana. Dolaze i vijesti iz drugih izvora o istim događajima,
dedup ih hvata. **Nema filtra za filmove** (odluka vlasnika 2026-11-17: filter
samo na mnovine).

### mnovine.hr/dogadjanja/ — ⚠️
Isti plugin kao emedjimurje, ali lista ne prikazuje mjesto/opis. **Od
2026-10-12 Cloudflare vraća 403 na naš scraper** (i za `robots.txt`). Ne
zaobilazi se lažiranjem preglednika. **Čeka odluku vlasnika:** isključiti
izvor ili zamoliti mnovine.hr da propuste `KamDenesBot`.
Filter: adapter preskače sve zapise čiji URL počinje s `film-` (kino
projekcije, CZK i Dom kulture Prelog; 2026-11-17 CZK, 2026-12-21 sve). Provjereno
samo na izvozu iz kolovoza (35/35 filmova, 0 lažnih pogodaka).

### prelog.hr/dogadanja-u-gradu/najave/g50
Abacus CMS, poseban parser. Status "Završeno" označava početak arhive pa se
paginacija tamo prekida. Lista nije strogo kronološka.

### evento.sh (`api.evento.sh/api/events`)
Javni REST API koji u jednom pozivu vraća ~900 događaja iz cijele Hrvatske;
filtrira se lokalno na `countyCode == "ck"`. Najčišći izvor.

### eventinfo.com.hr (`framework/getListOfResults.php?s=dogadajiSvi`)
Kalendar samo za Međimurje, JSON bez paginacije (~20 događaja). Vrijeme
"01:23" znači "nije navedeno". HTML entiteti se čiste. Preklapa se s evento.sh.

### medjimurski.hr/najave-dogadanja/ — dodan 2026-12-21
Kartice `article.mn-card`, datum samo kao tekst (često bez godine), 15 kartica
bez paginacije (`/page/2/` vraća isti sadržaj). Zapisi su članci o programima
(većinom Advent), pa Claude za oko 3 od 13 ne može odrediti jedan datum
početka. Status "U tijeku" ostaje u prozoru (za razliku od tribe-events
adaptera). Izvor ima tipfelere godine (2028., 2206.) koje datumski filter odbaci.
Prvi dry-run: 5 novih, 5 duplikata, 3 neizvjesno; stvarni test u n8n-u isto.

### Lokalni `.jsonl` uvoz (`automation/uvoz/`, čvor "Pokreni scraper (uvoz)")
Ručno ubacivanje datoteka (npr. izvoz iz Facebook scrapera). Obradi se jednom
i premjesti u `uvoz\obradjeno\`.

## Odbačeni izvori (ne ponavljati istraživanje)

- **visitmedimurje.com/en/events/** (2026-08-03) — nije kalendar, jedan
  marketinški odlomak bez pojedinačnih zapisa.
- **msm.hr** (2026-08-03) — sportski news portal, od 55 naslova samo 1 nalik
  najavi. Nizak prinos.
- **sjever.hr/vijesti/dogadanja** (2026-12-21) — dohvatljivo (robots dopušta,
  20 kartica `edn_simpleArticle`), ali su zapisi **izvještaji o održanim
  događajima**, datum je datum objave članka, a pokriva i Varaždinsku regiju i
  Zagorje. Ponovno razmotriti samo ako se nađe stvarni kalendar.
- **regionalni.com/kategorija/medimurje/** (2026-12-21) — dohvatljivo
  (WordPress, robots dopušta), ali opća kategorija vijesti (crna kronika,
  poticaji…), relativni datumi ("prije 4 dana"), tek manji dio su najave.
  Previše šuma za trošak ekstrakcije. Ponovno razmotriti ako postoji zasebna
  stranica najava.

## Blokirani / ne dirati

- **medjimurjepress.net** — već 2026-08-07 odbačen kao opći news portal
  (`/vijesti/najave/`, 0/17 stvarnih najava). **/tag/najave/** (2026-12-21) — stranice, feed i REST API
  istječu bez odgovora (samo `robots.txt` odgovara); `robots.txt` izričito
  zabranjuje AI crawlere (GPTBot, ClaudeBot, CCBot…), ostalima traži
  `Crawl-delay: 10`. Vlasnik odlučio **preskočiti** (2026-12-21). Ponovno samo
  uz dopuštenje urednika.

## Kako dodati novi izvor
Vidi `README.md`, "Razmotreni i odbačeni izvori" (postupak procjene) i
`adapters/` za obrazac. Za svaki izvor: provjeriti `robots.txt` i ponašanje
servera, strukturu liste (datumi, paginacija), šum i preklapanje s postojećim
izvorima, pa dry-run prije dodavanja čvora u n8n workflow.
