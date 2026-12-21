# Otvoreni zadaci

Živi popis onoga što je započeto ili poznato a nije zatvoreno. Detalji
pojedinih stavki su u `CHANGELOG.md`, `DECISIONS.md` i `HANDOFF.md`.
Zatvorene stavke se brišu odavde (trag ostaje u CHANGELOG-u).

_Zadnje ažuriranje: 2026-12-21_

## U tijeku

### ⚠️ PRIORITET: Google indeksiranje — preusmjeravanje, sitemap, brend upit "kamdenes"
GSC izvoz 2026-10-12: indeksirano palo s 92 (11. 8.) na 13, nije
indeksirano 283, pojavljivanja ~0. Uzrok (provjereno uživo): Vercel
preusmjerava `kamdenes.hr` → `www.kamdenes.hr` (308), a sve stranice (i
sitemap, 306 URL-ova) navode canonical `https://kamdenes.hr/…` — Google
dobiva kružne signale. GSC svojstvo je `https://kamdenes.hr` (vidi samo
preusmjeravanja). 23 "noindex" su `/pretraga?q=` — namjerno, u redu.
- [x] Vercel → Settings → Domains: `kamdenes.hr` → Production (bez
  preusmjeravanja); `www.kamdenes.hr` → Redirect na `kamdenes.hr` (308).
  Kod nije trebalo mijenjati (canonical/sitemap/OG već koriste kamdenes.hr).
- [x] Provjera uživo (2026-10-12): `kamdenes.hr` 200, `www` 308 →
  `kamdenes.hr` (isprva 307, ispravljeno na 308), canonical = kamdenes.hr.
- [x] GSC: ponovno poslan sitemap, zatraženo indeksiranje glavnih stranica,
  pokrenuta potvrda popravka za "Stranica s preusmjeravanjem".
- [x] GSC izvoz 2026-10-23 (podaci do 16. 10.): oporavak radi — indeksirano
  13 → 45, pojavljivanja 0–3 → 77/dan. Nije indeksirano 320 = 123
  "Stranica s preusmjeravanjem" (ostatak, validacija pokrenuta, čisti se
  sama) + 24 noindex (`/pretraga`, namjerno) + 3 alternativna s canonicalom
  (filter URL-ovi `/?kategorija=…`, očekivano) + 162 "Otkriveno" + 8
  "Pretraženo" – nije indeksirano.
- [x] Uzrok zaostalih 170: 212 od 360 URL-ova u sitemapu bili su arhivirani
  (završeni) događaji — tanke stranice (~780 znakova, bez opisa/slike/
  JSON-LD-a), nigdje linkane. Maknuti iz sitemapa u kodu (2026-10-23,
  `getPublishedEventsForSitemap` filtrira `is_archived = false`); stranice i
  dalje vraćaju 200 (ADR-022). Lokalno: sitemap 360 → 148 URL-ova, build čist.
- [x] Promjena sitemapa na produkciji (commit `0d193fb`, 2026-10-23):
  `https://kamdenes.hr/sitemap.xml` ima 148 URL-ova, sitemap ponovno poslan
  u GSC-u (Status "Uspješno", 148 otkrivenih stranica).
- [x] pg_cron `archive-expired-events` i `refresh-event-stats` nisu radili od
  2026-10-11 (`underflow` u `event_popularity_score()` za događaje iz 2016.,
  `power(0.5, ~3700)`). Popravak: migracija
  `0040_fix_popularity_score_underflow.sql` (primijenjena 2026-12-21), posao 3
  uspio u 09:15 UTC, ručno `archive_expired_events()` → 537 arhiviranih, 0
  isteklih nearhiviranih; sitemap 382 → 56 URL-ova. Dodatno vremenski filter
  u `getPublishedEventsForSitemap()` (commit `dd4af00`). Provjeriti za par
  dana da jobid 2 prolazi noću (03:00 UTC) —
  `select status, start_time from cron.job_run_details where jobid = 2 order by start_time desc limit 3;`
- [x] GSC izvoz 2026-12-21 (podaci do 18. 12.): Indeksirano 484, nije
  indeksirano 115 (23. 10.: 97 / 304). Preusmjeravanja (55, validacija
  "Nije uspjelo") su očekivana (www, `/tjedan`); noindex 36 = `/pretraga`;
  alternativna canonical 5. **Pažnja:** Google je indeksirao i većinu
  arhiviranih stranica, pa nakon arhiviranja očekivati pad "Indeksirano"
  (tanke stranice → soft 404 / "Pretraženo – nije indeksirano"); to je
  prihvatljivo. Idući izvoz za 2–3 tjedna (oko 2027-01-11) i usporedba.
- [ ] Interni linkovi: samo 43 od 143 aktivna događaja linkana su s naslovne
  (10-dnevni raspon), ostali se otkrivaju samo kroz sitemap. Ideja: stranica
  "Svi nadolazeći događaji" (npr. po mjesecima) linkana s naslovne/podnožja
  — povezano s backlogom "interaktivni kalendar".
- [x] Podaci: 4 događaja s krivom godinom (3× 2016., 1× 2031.) — 2016. su
  arhivirani 2026-12-21, 2031. ispravio vlasnik u adminu (2026-12-21; u bazi
  više nema događaja s početkom nakon 2027-06). Preostaje samo pitanje kako
  scraper parsira godinu (nije istraženo).
- [ ] Nizak prioritet: `/dogadjaji/<nepostojeci-slug>` vraća 200 + noindex
  umjesto 404 (`src/app/dogadjaji/[slug]/loading.tsx` pošalje 200 prije
  `notFound()`). Google to ne kažnjava, ali obrisani/spojeni duplikati ne
  dobivaju pravi 404.

**Brend upit "kamdenes" (dijagnoza 2026-10-23):** stranica NIJE izbačena iz
Googlea — `kamdenes` s `&nfpr=1` (bez automatskog ispravka), `kamdenes.hr`,
`kam denes` i `site:kamdenes.hr` daju kamdenes.hr kao prvi rezultat. Obični
upit `kamdenes` Google ispravlja u "kamdes" (Kamdesh, selo u Afganistanu) i
prikazuje rezultate o toj temi. Uzrok: jednorječni zapis je Googleu još
nepoznata riječ (brend se piše "Kam denes", domena je `kamdenes.hr`), domena
nova i do prije par tjedana zahvaćena kružnim preusmjeravanjem.
- [x] Kod (2026-10-23, lokalno provjereno; `tsc`/`eslint`/`next build`
  čisto): naslovnica ima `WebSite` JSON-LD (`name` "Kam denes",
  `alternateName` "Kamdenes", `url`, `inLanguage` hr) —
  `buildWebSiteJsonLd` u `src/lib/structured-data.ts`, ispis u
  `src/app/(home)/page.tsx`; title "Kam denes (kamdenes.hr) — događanja u
  Međimurskoj županiji"; novi meta description (naslovnica, OG isto).
- [x] Commitano i pushano (`bda7f88`, 2026-10-23). Preostaje provjeriti da je
  deploy prošao i da JSON-LD radi; zatim u GSC
  → Pregled URL-a → `https://kamdenes.hr/` → "Zatraži indeksiranje", i
  provjeriti JSON-LD u Rich Results Testu / validator.schema.org.
- [ ] Ručni koraci (vlasnik): link na `https://kamdenes.hr` u opisu Facebook
  stranice "Kam denes", YouTube kanala i Instagrama; zamoliti partnere
  (organizatori, eMedjimurje, TZ Međimurske županije, lokalni portali) za
  link s tekstom "Kam denes"/"kamdenes.hr"; u objavama/potpisima pisati
  `kamdenes.hr`; GSC → Uspješnost → Upiti: pratiti "kamdenes" i "kam denes".
- [ ] GSC: dodati svojstvo **domene** `kamdenes.hr` (TXT zapis u Vercel DNS-u,
  ne kod registrara) — vidi i `www` i `http`, pa se prati čišćenje starih
  `www.kamdenes.hr` URL-ova koji su još u Googleovim rezultatima.
- [ ] Praćenje: provjeriti `google.com/search?q=kamdenes` (bez `nfpr=1`) za
  2–4 tjedna; realno tjedni do mjeseci. Opcionalno kasnije: `Organization`
  JSON-LD sa `sameAs` (treba točan URL Facebook stranice i ostalih profila).

### Scraper (n8n) na Oracle Cloud — rad 24/7 i pristup od bilo kuda
**⏸ ON HOLD (vlasnik, 2026-12-21):** Oracle se za sada ne rješava; n8n i
dalje radi lokalno (Docker Desktop mora biti pokrenut). Stavke ispod ostaju
kao zapis stanja.

Cilj: n8n + `automation` ne ovise o tome je li vlasnikovo računalo upaljeno,
a n8n sučelje dostupno je s bilo kojeg uređaja.

- [x] Oracle Cloud račun registriran (2026-10-06, drugi pokušaj nakon
  odbijanja u kolovozu, ADR-020). Matična regija: **Italy Northwest
  (Milan), eu-milan-1** — ne može se promijeniti.
- [x] Postavke servera odabrane: Ubuntu 24.04, `VM.Standard.A1.Flex`
  (1 OCPU / 6 GB, Always Free), nova VCN s javnim subnetom, generiran SSH
  par ključeva.
- [x] Izrada servera: 2026-10-29 VM **"kamdenes n8n"** kreiran
  (`VM.Standard.A1.Flex`, 1 OCPU / 6 GB, Ubuntu 24.04 **Minimal**) nakon
  ponovljenih pokušaja i pokrenute nadogradnje na Pay As You Go.
- [ ] ⚠️ **Račun: Free Trial istekao 2026-11-05** (mail Oraclea). Nadogradnja
  na Pay As You Go nije dovršena (račun je samo Always Free; resursi izvan
  Always Free brišu se do **2026-12-04** ako se ne nadogradi). **2026-12-21
  se vlasnik nije mogao prijaviti na račun** (točna greška nije poznata).
  Sljedeće: (1) riješiti prijavu (Cloud Account Name — vjerojatno
  `danijelvinko`, reset lozinke, MFA, Oracle podrška za Free Tier), (2)
  provjeriti je li VM još *Running* i javnu IP, (3) odlučiti: nadograditi na
  Pay As You Go (+ budget alert ~1 €; neaktivne Always Free instance Oracle
  može ugasiti), ostati na Always Free, ili odustati. **Pitanje Oracle vs.
  GitHub Actions (scraper ima CLI `python -m automation.pipeline --source X`,
  workflow je samo cron + HTTP pozivi) ili mali plaćeni VPS ostaje otvoreno** —
  vlasnik je 2026-10-29 Oracle nazvao "overkill".
- [ ] DNS zapis `n8n.kamdenes.hr` → javna IP servera (u **Vercel**
  dashboardu, ne kod registrara).
- [ ] Docker postavke za server: Caddy (HTTPS) ispred n8n-a, portovi 80/443.
  **Prije pisanja tražiti izričito odobrenje vlasnika** (prvi pokušaj
  blokirala je sigurnosna provjera sesije).
- [ ] Vatrozid: Oracle Security List (ingress 80/443) + iptables pravila na
  Ubuntu slici; `automation` (8000) i n8n (5678) ostaju samo na localhostu.
- [ ] Prijenos: `automation/deploy/.env`, uvoz workflowa (uključuje čvor
  „Pokreni scraper (uvoz)”), novi n8n owner račun + 2FA.
- [ ] Mapa `automation/uvoz/` je tada na serveru — odlučiti način ubacivanja
  `.jsonl` datoteka (obrazac u n8n-u ili SFTP).
- [ ] Gašenje lokalnog Docker Desktop setupa tek kad server radi
  (izbjeći dupli cron).
- **Rezervni plan** ako A1 kapacitet ne bude dostupan: mali plaćeni VPS
  (~4–6 €/mj.), iste Docker postavke.

### mnovine.hr blokira scraper (403, Cloudflare)
Od 2026-10-12 mnovine.hr odbija naš scraper (Cloudflare bot zaštita, i za
`robots.txt`). Ne zaobilazi se lažiranjem preglednika. Adapter usput preskače
sve filmske projekcije (URL `film-…`, 2026-11-17 CZK, 2026-12-21 sve) — filtar
nije provjeren na živom izvoru zbog 403. _2026-12-21: s `KamDenesBot`
User-Agentom vraća 200 (bez 403), ali stranica izgleda keširano; vlasnik
odlučio da dry-run filtra **nije potreban**._ **Odluka vlasnika još čeka:**
- [ ] isključiti izvor (dio njihovih događaja ionako dolazi i preko
  emedjimurje.net.hr), ili
- [ ] javiti se mnovine.hr i zamoliti da propuste `KamDenesBot`.

### Scraper — novi izvori
- [x] 2026-12-21: dodan `medjimurski.hr` (adapter, n8n čvor "Pokreni scraper
  (medjimurski)", prvi stvarni run: 5 novih / 5 duplikata / 3 neizvjesno).
  Provjeriti u `/admin/dogadjaji?status=pending_review` jesu li datumi
  višednevnih programa (Advent) ispravni; ako nisu, prilagoditi adapter/prompt.
- Preskočeno/odbačeno 2026-12-21: `medjimurjepress.net` (blokira, zabranjuje
  AI crawlere), `sjever.hr`, `regionalni.com` — razlozi i status svih izvora
  u `automation/IZVORI.md` (ažurirati pri svakoj promjeni).

### izmjera.kamdenes.hr
Zasebna statična stranica "Digitalna izmjera" objavljena 2026-11-06 (Vercel
projekt `izmjera`, mapa `F:\PYTHON\kam_ve_iti\izmjera`, nije u repou).
- [ ] `robots.txt` je namjerno `Disallow: /` ("do odobrenja naručitelja se ne
  indeksira") — kad vlasnik odobri, zamijeniti sadržajem
  `User-agent: *` / `Allow: /` / `Sitemap: https://izmjera.kamdenes.hr/sitemap.xml`
  i ponovno objaviti. Tada u GSC dodati i svojstvo `izmjera.kamdenes.hr`.
- Nova verzija: urediti mapu, pa `npx vercel deploy --prod --yes --scope kamveiti`.
- Opcija: staviti mapu u GitHub repo i povezati s Vercelom (automatski deploy).

## Poznato, nižeg prioriteta

Trenutno ništa — sve stavke iz sigurnosnog audita, GSC upozorenja, dedup i
scraper trošak zatvoreni 2026-10-12 (vidi CHANGELOG).

## Ideje (backlog, bez dogovorenog redoslijeda)

Vidi `PROJECT_BRIEF.md` §11: „Događaj dana”/„Što danas?”, interaktivni
kalendar, karta događaja, tagovi (besplatno, za djecu…), odbrojavanje,
vremenska prognoza; dugoročno vodič za slobodno vrijeme (§10).
