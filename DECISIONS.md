# Odluke o arhitekturi i tehnologiji (Decision Log)

Svaka veća tehnička ili arhitekturna odluka bilježi se ovdje u ADR (Architecture Decision Record) formatu: kontekst → odluka → alternative → posljedice.

---

## ADR-001: Odabir tehnološkog stacka
**Datum:** 2026-07-14
**Status:** Prihvaćeno

**Kontekst:**
Potreban je moderan, skalabilan, SEO-optimiziran, mobile-first web portal koji jedan developer može samostalno održavati, uz mogućnost lakog dodavanja AI funkcionalnosti u kasnijim fazama.

**Odluka:**
Next.js + TypeScript (frontend, SSR, SEO) · Supabase / PostgreSQL (baza podataka i autentifikacija) · Vercel (hosting) · n8n (automatizacija i orkestracija) · Python (AI/data-processing skripte) · Claude API (AI funkcionalnosti).

**Razmotrene alternative:**
- WordPress + custom plugin — brže za MVP, ali teže skalabilno i teže za čistu AI integraciju.
- Firebase umjesto Supabase — slabija podrška za relacijske upite, bitne za filtriranje događaja po datumu/kategoriji/lokaciji.
- Django + PostgreSQL — solidna alternativa, ali dvostruki stack (poseban backend i frontend) povećava kompleksnost za samostalnog developera.

**Posljedice:**
Cijeli razvoj odvija se u TypeScript/Python okruženju; Supabase pokriva i bazu i autentifikaciju, čime se smanjuje broj pokretnih dijelova sustava.

---

## ADR-002: Ljudska provjera prije objave (human-in-the-loop)
**Datum:** 2026-07-14
**Status:** Prihvaćeno

**Kontekst:**
Projekt planira AI automatizaciju za pronalaženje, ekstrakciju i kategorizaciju događaja iz raspršenih izvora.

**Odluka:**
U prvoj verziji nijedan događaj ne ide automatski u javnu objavu — svaki prolazi kroz administratorsku provjeru prije nego postane vidljiv na portalu.

**Razmotrene alternative:**
- Potpuno automatska objava — brže, ali visok rizik od netočnih ili dupliciranih podataka i gubitka povjerenja korisnika.

**Posljedice:**
Administratorski sustav (Faza 5) mora imati review/queue sučelje prije nego AI modul (Faza 6) postane koristan u produkciji.

---

## ADR-003: Iterativni razvoj kroz faze — "jedan dan = jedan mali zadatak"
**Datum:** 2026-07-14
**Status:** Prihvaćeno

**Kontekst:**
Projekt razvija jedan developer uz AI asistenta, bez fiksnog roka i bez tima.

**Odluka:**
Razvoj se odvija kroz 8 jasno odvojenih faza (definicija → infrastruktura → baza → javni portal → admin → AI moduli → automatizacija → lansiranje); svaka faza završava prije početka sljedeće, a svaki radni dan pokriva jedan mali, jasno definiran zadatak.

**Posljedice:**
Sporiji ukupni tempo, ali manji rizik od nedovršenih ili neodrživih dijelova koda i lakše praćenje napretka kroz `CHANGELOG.md`.

---

## ADR-004: MVP opseg (v1) — što ulazi, a što ne
**Datum:** 2026-07-14
**Status:** Prihvaćeno (finalno)

**Kontekst:**
Potrebno je jasno razgraničiti što portal mora raditi u prvoj verziji da bi se izbjeglo "scope creep" prije nego infrastruktura i baza uopće postoje (Faze 2–3).

**Odluka:**
V1 = javni pregled događanja (danas/sutra/vikend/tjedan), filtriranje po kategoriji (ADR-005) i lokaciji, stranica događaja, admin unos putem **ručne forme i CSV uvoza** (oboje bez AI). Geografski opseg: **cijela Međimurska županija odmah od starta**, bez postupnog širenja. AI pronalaženje/ekstrakcija/dedup/sažeci/objave, korisnički računi i višejezičnost izlaze iz opsega v1.

**Razmotrene alternative:**
- Uključiti barem jednostavnu AI ekstrakciju već u v1 — odbačeno jer bi Faza 6 preduhitrila Faze 2–5 i narušila redoslijed faza definiran u master promptu.
- Postupno širenje po gradovima/općinama (npr. početi s Čakovcem) — odbačeno; korisnik je odlučio ići odmah na cijelu županiju jer je izvor podataka (admin unos) isti bez obzira na broj lokacija u v1.

**Posljedice:**
Admin sustav (Faza 5) mora podržati i ručni unos i CSV uvoz bez oslanjanja na AI. Podatkovni model (Faza 3) mora od početka sadržavati sve gradove/općine Međimurske županije, ne samo podskup.

---

## ADR-005: Kategorije događanja
**Datum:** 2026-07-14
**Status:** Zamijenjeno ADR-013

**Kontekst:**
Filtriranje po kategoriji je jedan od temeljnih zahtjeva portala. Korisnik je zatražio 5–8 kategorija uz procjenu optimalnog broja.

**Odluka:**
8 kategorija: Kultura · Glazba i koncerti · Sport i rekreacija · Manifestacije i fešte · Obitelj i djeca · Edukacija i radionice · Gastronomija i vino · Ostalo.

**Obrazloženje:**
- Gornja granica raspona (8) opravdana je time što Međimurje ima izraženu gastro/vinsku ponudu (vinske ceste, tematske fešte) koja zaslužuje vlastitu kategoriju, a ne da se gubi pod "Ostalo".
- "Ostalo" je namjerno uključen kao ventil za admina — bez njega bi se rubni slučajevi silom gurali u pogrešnu kategoriju, što narušava kvalitetu podataka i kasnije AI kategorizaciju (Faza 6).
- Broj 8 ostaje unutar preporučenog raspona za filter UI (5–9) prije nego korisničko iskustvo postane nepregledno na mobitelu (mobile-first zahtjev).

**Razmotrene alternative:**
- 5 širih kategorija (npr. spajanje Glazbe i Manifestacija) — jednostavnije, ali previše generično za portal fokusiran na jednu županiju gdje su gastro/vinski događaji prepoznatljivi dio identiteta.
- 10+ užih kategorija (razdvajanje npr. Kazalište/Izložbe/Film unutar Kulture) — odbačeno, prerano za v1 bez stvarnih podataka o distribuciji događaja po tipu.

**Posljedice:**
Podatkovni model (Faza 3) definira `category` kao enum/tablicu s ovih 8 vrijednosti. Popis se može revidirati nakon prikupljanja stvarnih podataka (novi ADR ako se promijeni).

---

## ADR-006: Tailwind CSS kao pristup stiliziranju
**Datum:** 2026-07-14
**Status:** Prihvaćeno

**Kontekst:**
Master prompt ne definira CSS pristup. Next.js projekt (Faza 2) treba odluku prije pisanja prve komponente, a portal ima izričit mobile-first zahtjev.

**Odluka:**
Tailwind CSS 4 (uz standardnu `create-next-app` integraciju).

**Razmotrene alternative:**
- CSS Modules (ugrađeno u Next.js, bez dodatne ovisnosti) — solidno, ali sporije za dosljedan mobile-first responsive rad bez utility klasa; više boilerplate koda po komponenti.
- Plain CSS / SCSS — najviše kontrole, ali najviše ručnog posla oko konzistentnosti (spacing, breakpoints) na projektu koji jedan developer održava.
- CSS-in-JS (npr. styled-components) — dodaje runtime trošak i slabije se slaže sa Server Componentsima u App Routeru.

**Obrazloženje:**
Tailwind je danas de facto standard uz Next.js App Router, ima nultu runtime cijenu (kompajlira se u build-u), ubrzava mobile-first rad kroz breakpoint-prefikse (`sm:`, `md:`...), i ne uvodi arhitekturnu ovisnost izvan CSS sloja — nisko rizična odluka koja se uklapa u "ne uvoditi tehnologiju bez razloga".

**Posljedice:**
Sve buduće komponente (Faza 4+) pišu se Tailwind utility klasama. Dodan `prettier-plugin-tailwindcss` za automatsko sortiranje klasa i konzistentnost koda.

---

## ADR-007: Podatkovni model — Faza 3
**Datum:** 2026-07-14
**Status:** Prihvaćeno

**Kontekst:**
Potrebna je shema baze za `events`, `categories`, `locations` prije bilo kakvog razvoja javnog portala ili admin sučelja.

**Odluka:**
- **Kategorije → tablica**, ne enum. Enum u Postgresu se ne može mijenjati bez migracije (nema DROP VALUE); tablica dopušta buduće dodavanje ikone/boje/redoslijeda bez diranja sheme.
- **Status događaja → enum** (`draft`, `pending_review`, `published`, `rejected`). Fiksan, rijetko promjenjiv skup — enum daje striktnu validaciju na razini baze.
- **Lokacije → samo grad/općina** (25 fiksnih zapisa, cijela županija odmah — ADR-004). Konkretna adresa/dvorana ide u `events.venue_name` kao slobodan tekst; koordinate/karta nisu u MVP opsegu.
- **Admin autorizacija (RLS) → svaki autentificirani Supabase Auth korisnik = admin**, bez posebne role tablice.

**Razmotrene alternative:**
- Kategorije kao enum — odbačeno zbog rigidnosti pri budućim izmjenama.
- Puna adresa s geokodiranjem po događaju — odbačeno, karta nije u opsegu v1 (PROJECT_BRIEF §5).
- Posebna `profiles`/`roles` tablica za admin provjeru — odbačeno za v1 kao prerana kompleksnost dok postoji samo jedan/nekoliko povjerenih kuratora bez javne registracije.

**Posljedice / rizik:**
Pojednostavljena admin-provjera (authenticated = admin) je sigurna **samo dok Supabase Auth signup ostaje isključen za javnost**. Ako se ikad doda registracija za organizatore ili krajnje korisnike, ovo mora prijeći na pravu role-provjeru prije lansiranja te funkcionalnosti — inače bi svaki registrirani korisnik mogao uređivati sve događaje. TypeScript tipovi (`src/types/database.ts`) generiraju se iz sheme (`supabase gen types typescript`), ne pišu se ručno.

---
## ADR-008: Filtriranje događaja po kategoriji/lokaciji — aplikacijski sloj (v1)
**Datum:** 2026-07-15
**Status:** Prihvaćeno

**Kontekst:**
Potrebno filtriranje po kategoriji i lokaciji (PROJECT_BRIEF §4), primjenjivo na sve poglede (danas/sutra/vikend/tjedan).

**Odluka:**
Filtriranje se radi u aplikacijskom sloju (TypeScript, nakon dohvata iz `events_on_date`/`events_in_range`), ne dodavanjem WHERE uvjeta u SQL funkcije.

**Razmotrene alternative:**
- SQL-level filtriranje (dodatni parametri u RPC funkcijama) — ispravnije dugoročno, ali odbačeno za sada jer bi zahtijevalo izmjenu već deployane `events_on_date` funkcije bez uvida u njen točan trenutni izvor u tom trenutku razvoja.

**Posljedice:**
Prihvatljivo dok je broj događaja malen (kuriran ručni/CSV unos, jedna županija). Ako baza naraste, filtriranje treba prebaciti u SQL (WHERE + indeksi na category_id/location_id, već postoje iz ADR-007).

---

## ADR-009: Isključivanje streaming metadata (Next.js 16 `htmlLimitedBots`)
**Datum:** 2026-07-16
**Status:** Prihvaćeno

**Kontekst:**
Lighthouse audit (Faza 8, Dan 5) na `/dogadjaji/[slug]` prijavio je SEO 91/100 — "Document does not have a meta description". Istraga (`curl` na sirov HTML) pokazala je da `<meta name="description">`, OG i Twitter tagovi fizički završe *iza* `</head>`, u `<body>`. Uzrok: Next.js 16 po defaultu stream-a `generateMetadata` rezultat i ubrizgava ga u `<body>` za sve klijente osim interne liste botova koji izvršavaju JS ili su verificirani (Googlebot, Bingbot, Twitterbot, Slackbot) — vidi `node_modules/next/dist/docs/.../htmlLimitedBots.md`. Google/Bing/Twitter/Slack rade ispravno u oba slučaja, ali alati koji ne izvršavaju JS i nisu na toj listi (npr. LinkedIn, Discord, WhatsApp preview scraperi, mnogi SEO checkeri) ne bi vidjeli title/description/OG tagove na stranici pojedinog događaja — upravo ondje gdje su najvažniji (ADR iz Faze 8, Dan 1).

**Odluka:**
`htmlLimitedBots: /.*/` u `next.config.ts` — tretira sve klijente kao "HTML-limited", vraćajući pre-16 ponašanje (blokirajuće renderiranje metapodataka, uvijek u `<head>`).

**Razmotrene alternative:**
- Zadržati default (streaming) — odbačeno; korist (brži TTFB) je zanemariva jer je Supabase upit za `getEventBySlug` već brz (~20ms, izmjereno istim Lighthouse audit-om), dok je cijena (nepouzdan social-sharing preview i SEO alati izvan Google/Bing/Twitter/Slack) neprihvatljiva za portal kojem je SEO temeljni zahtjev (PROJECT_BRIEF §6).
- Suziti `htmlLimitedBots` na specifičan popis dodatnih botova umjesto `/.*/ ` — odbačeno, previše krhko (nova lista za održavati, propušta buduće/nepoznate crawlere).

**Posljedice:**
Lighthouse SEO 100/100 na `/dogadjaji/[slug]` (bilo 91/100), bez mjerljive štete na performance (LCP čak neznatno bolji u testu: 2.7s naspram 2.9s prije). Svaka buduća stranica koja koristi async `generateMetadata` automatski dobiva ovo ponašanje, nema dodatnog rada po ruti.

---

## ADR-010: Rekonstrukcija nedostajuće migracije `events_on_date`
**Datum:** 2026-07-16
**Status:** Prihvaćeno

**Kontekst:**
Priprema za Vercel/produkcijski deploy (Faza 8) otkrila je da `supabase/migrations/` sadrži `0001_init_schema.sql` i `0003_events_in_range.sql`, ali ne i `0002` — iako `src/lib/events.ts` (`getEventsForDate`) i sam komentar u `0003_events_in_range.sql` referenciraju `events_on_date (0002)`. Funkcija je u Fazi 4, Dan 1 očito primijenjena izravno kroz Supabase SQL Editor, a migracija nikad nije spremljena u repozitorij. Da je repo migracije primijenjen na svježu bazu (npr. da je odabrana strategija "novi produkcijski Supabase projekt"), `/` i `/sutra` bili bi potpuno slomljeni (RPC funkcija ne postoji).

**Odluka:**
Umjesto nagađanja, zatražena je stvarna definicija iz Supabase baze (`select pg_get_functiondef('events_on_date'::regproc)`) i spremljena bez izmjena kao `supabase/migrations/0002_events_on_date.sql`. Otkriveno je da `events_on_date` NE castа `start_at` na datum (kako je pogrešno tvrdio komentar u `0003`), nego uspoređuje `start_at >= /< ` s Europe/Zagreb ponoćnim granicama dana — ispravljen i taj komentar u `0003`.

**Razmotrene alternative:**
- Rekonstrukcija po analogiji s `0003` (cast na datum) — odbačeno nakon što je stvarna definicija pokazala drugačiji (ispravan) pristup; nagađanje bi ovdje uvelo suptilnu razliku u ponašanju oko granica dana koja ne bi bila odmah uočena testiranjem.

**Posljedice:**
Migracije u repozitoriju sada su potpune i primjenjive na svježu bazu (bitno ako se ikad odluči za odvojeni prod Supabase projekt umjesto dev=prod pristupa — vidi CHANGELOG Faza 8, Dan 6). Ubuduće: svaka SQL izmjena kroz Supabase dashboard mora odmah dobiti pripadajuću migraciju u repu, ne naknadno.

---

## ADR-011: Ažuriranje prema master promptu v2 — naziv, search, javna prijava
**Datum:** 2026-07-16
**Status:** Prihvaćeno (stavka #2, search, djelomično zamijenjena ADR-019, 2026-07-22)

**Kontekst:**
Korisnik je dostavio ažuriranu verziju master prompta (v2, izvorno pod radnim nazivom "KAM DENES"), s razlikama u odnosu na v1 iz kojeg su nastali `PROJECT_BRIEF.md`/`DECISIONS.md`. Tri stavke izravno diraju već donesene odluke ili identitet projekta i traže eksplicitnu potvrdu prije unosa u dokumentaciju.

**Odluka:**
1. **Naziv:** Radni naziv mijenja se drugi put — "Kam ve iti" → "Kam denes" (stil: velika prva riječ, kao i prije). Ažurirano posvuda u kodu (metadata, UI tekst, `package.json`), `README.md`, `PROJECT_BRIEF.md`. Domena `kamdenes.hr` iz v2 još nije kupljena — ostaje plan, ne mijenjamo `NEXT_PUBLIC_SITE_URL`/Vercel domain postavke dok stvarno ne postoji. GitHub repo i Vercel projekt (trenutno `kam-ve-iti`) namjerno NISU preimenovani u ovom koraku — to je infrastrukturna promjena s vlastitim rizicima (rewrite URL-ova, mogući downtime) koju korisnik provodi zasebno kad odluči.
2. **Pretraživanje (search):** Eksplicitno izbačeno, ne ide čak ni u backlog — korisnik je to zatražio nakon što je ADR-008 filter po kategoriji/lokaciji ocijenjen dovoljnim za trenutnu veličinu baze.
3. **Javni obrazac "Prijavi događaj":** Ide u backlog (`PROJECT_BRIEF.md` §11), ADR-004 (unos isključivo putem admina) ostaje na snazi bez izmjena. Prije ikakve implementacije treba nov ADR jer zahtijeva stvarnu role-provjeru (trenutni RLS iz ADR-007 tretira svakog autenticiranog korisnika kao admina — javni obrazac bi to učinio nesigurnim).

Ostale v2 stavke bez sukoba (dugoročna vizija — "najveći lokalni vodič za slobodno vrijeme", backlog ideja poput karte/oznaka/countdowna) dodane su izravno u `PROJECT_BRIEF.md` §10–11 kao referenca za buduće planiranje, bez rasprave jer ne mijenjaju ništa već odlučeno.

**Razmotrene alternative:**
- Čuvati poseban `master-prompt.md` u repu kao treći izvor istine — odbačeno; `PROJECT_BRIEF.md` + `DECISIONS.md` + `CHANGELOG.md` već služe toj svrsi od Faze 1, dodatna datoteka bi značila dvostruko održavanje istog sadržaja.
- Preimenovati i GitHub repo/Vercel projekt odmah — odbačeno za sada; nema kupljene domene na koju bi se prešlo, pa bi preimenovanje samo promijenilo jedan `.vercel.app` URL u drugi bez stvarne koristi, uz rizik (postojeći linkovi/bookmarci na `kam-ve-iti.vercel.app`).

**Posljedice:**
Kod i dokumentacija dosljedno koriste "Kam denes". README napominje da infrastruktura (repo/Vercel/domena) čeka preimenovanje. Kad domena `kamdenes.hr` bude kupljena, treba: preimenovati Vercel projekt, dodati custom domenu, ažurirati `NEXT_PUBLIC_SITE_URL`, po želji preimenovati GitHub repo (mijenja git remote URL za sve lokalne kopije).

---

## ADR-012: OG slika po file-konvenciji ne stiže do stranica koje override-aju `openGraph`
**Datum:** 2026-07-16
**Status:** Prihvaćeno

**Kontekst:**
Dodana `src/app/opengraph-image.tsx` (Next.js file-based OG image konvencija, `next/og` `ImageResponse`) trebala je automatski ubrizgati `<meta property="og:image">` na svim javnim stranicama. Ruta `/opengraph-image` je ispravno generirala sliku (potvrđeno direktnim pozivom i vizualnim pregledom), ali `og:image` tag se nije pojavljivao ni na jednoj stvarnoj stranici (provjereno `curl` na `<head>`). Uzrok: sve četiri javne rute i stranica događaja već definiraju vlastiti `openGraph: { title, description, url }` metadata objekt (Faza 8, Dan 1). Next.js metadata "Merging" pravilo (`node_modules/next/dist/docs/01-app/03-api-reference/04-functions/generate-metadata.md`) kaže da su ugniježđena polja poput `openGraph` **shallow merge-ana po segmentu, ne duboko** — segment koji definira `openGraph` u potpunosti zamjenjuje roditeljski `openGraph` objekt, uključujući automatski ubrizganu `images` vrijednost iz file-konvencije korijenskog layouta.

**Odluka:**
Svaka stranica koja definira vlastiti `openGraph` objekt mora eksplicitno navesti `images` polje: `images: ["/opengraph-image"]` za generičke stranice (`/`, `/sutra`, `/vikend`, `/tjedan`), `images: [event.image_url ?? "/opengraph-image"]` za stranicu događaja (prioritet vlastitoj slici događaja, fallback na site-wide sliku kad `image_url` nije postavljen).

**Razmotrene alternative:**
- Ukloniti page-level `openGraph` override i osloniti se isključivo na root layout — odbačeno; gubi se per-stranica `og:title`/`og:description` (bitno za SEO/social-sharing svake pojedine rute), bez sigurnosti da bi Next.js auto-derivirao te vrijednosti iz top-level `title`/`description` bez eksplicitnog `openGraph` objekta.

**Posljedice:**
Svaka buduća nova javna ruta koja definira vlastiti `openGraph` objekt mora ručno dodati `images` polje — file-konvencija (`opengraph-image.tsx`) sama po sebi to više ne pokriva čim stranica ima svoj `openGraph` override. Vrijedi i za buduću dinamičku po-događaju OG sliku ako se ikad implementira (PROJECT_BRIEF backlog).

---

## ADR-013: Kategorije v2 — 6 kategorija za trorazinski filter sustav
**Datum:** 2026-07-20
**Status:** Prihvaćeno

**Kontekst:**
Uvodi se napredni trorazinski filter sustav (tematska kategorija + mikro-lokacija + pametni filtri raspoloženja/logistike). Korisnik je za Razinu 1 (kategorija) dostavio novi popis od 6 stavki koji se ne poklapa s ADR-005 (8 kategorija): "Obitelj i djeca" izlazi kao zaseban filtar (postaje pametni tag `is_family_friendly` u budućoj shemi), "Ostalo" ventil se uklanja, "Manifestacije i fešte" postaje "Velike Manifestacije", a preostale četiri dobivaju nove dvočlane nazive (npr. "Kultura & Kazalište").

**Odluka:**
6 kategorija, redom (`sort_order`): Glazba & Party · Kultura & Kazalište · Sport & Rekreacija · Gastro & Wine · Edukacija & Radionice · Velike Manifestacije. Provedeno kao `UPDATE` (preimenovanje) na 6 postojećih redaka + `DELETE` na "obitelj-i-djeca"/"ostalo" (`supabase/migrations/0006_kategorije_v2.sql`), ne kao drop-and-recreate — prije brisanja potvrđeno upitom da 0 događaja u produkciji koristi ta dva sluga, pa nije bilo potrebe za re-tagiranjem postojećih podataka. Slugovi ostalih 6 kategorija namjerno nisu mijenjani (samo `name`/`sort_order`) da postojeći `?kategorija=` linkovi ne puknu.

**Razmotrene alternative:**
- Zadržati 8 kategorija i samo vizualno skratiti prikaz (kao `CARD_LABELS` iz Faze 8 Dan 19) — odbačeno; korisnik eksplicitno traži da "Obitelj i djeca" postane pametni filtar (multiselect tag), ne kategorija, što je stvarna promjena taksonomije, ne samo prikaza.
- Zadržati "Manifestacije i fešte" kao naziv — odbačeno; "Velike Manifestacije" nosi drugačiju semantiku (razmjer/poznatost događaja, izravno suprotstavljeno "Skrivenim draguljima" iz Razine 3 pametnih filtara), korisnikov izbor naziva to odražava.

**Posljedice:**
Broj kategorija (6) ostaje unutar preporučenog raspona iz ADR-005 (5–9) pa se UI logika za prikaz (grid/pill red) ne mijenja zbog broja stavki. `src/components/CategoryIcon.tsx` gubi `IconObitelj` funkciju i `obitelj-i-djeca`/`ostalo` unose u mapi ikona (mrtav kod nakon brisanja kategorija). "Obitelj i djeca" i "Ostalo" kao koncepti ne nestaju iz produkta — prvo postaje pametni filtar (Razina 3, buduća shema), drugo se namjerno gasi bez zamjene (ventil se pokazao nepotrebnim, 0 iskorištenih događaja u praksi).

---

## ADR-014: Popularity score — anonimno praćenje interakcija i automatske oznake
**Datum:** 2026-07-20
**Status:** Prihvaćeno

**Kontekst:**
Korisnik želi da portal automatski prepoznaje i ističe popularne/aktualne događaje (bez ručne kuracije, bez registracije korisnika) — oznake 🎉/🔥/⭐/📈, sortiranje unutar novog panela na naslovnici, temeljeno na stvarnoj interakciji posjetitelja.

**Odluka:**
- **Praćenje:** `event_interactions` tablica (append-only, `event_id`, `interaction_type` text s CHECK-om, `created_at`) bez ikakve identifikacije posjetitelja — nema kolačića/sesije/IP-a. RLS dopušta javni INSERT, ne i SELECT (agregacija ide preko `security definer` SQL funkcije, ne izravnim čitanjem). v1 prati samo `'view'` (otvaranje stranice događaja); `interaction_type` kao text (ne enum) čini dodavanje "share"/"calendar_add" jednolinijskom migracijom kasnije.
- **Formula:** `score = (Σ raspadnutih pregleda, poluživot 7 dana) × faktor_aktualnosti(start_at, poluživot 3 dana za nadolazeće)`. Izračun u SQL-u (ne aplikacijskom sloju) jer je agregacija nad potencijalno velikim brojem redaka prirodno zadatak baze, ne JS-a — iznimka od uobičajenog ADR-008 pristupa (filtriranje u app sloju), ali ADR-008 govori o filtriranju po kategoriji/regiji/tagovima nad već dohvaćenim retcima, ne o agregatnom izračunu preko log tablice.
- **Oznake (percentil trenutno prikazanih događaja, ne fiksni apsolutni pragovi):** 🎉 najviši rezultat idućih 7 dana, 🔥 top 10%, ⭐ top 25% (ispod 🔥 praga), 📈 stvarni trend (pregledi zadnja 3 dana > prethodna 3 dana), ne samo visok rezultat.
- **Kronološke liste (danas/sutra/vikend/tjedan) ostaju sortirane po `start_at`** — popularity score se koristi samo za oznake na karticama i za novi zaseban panel na naslovnici, ne mijenja temeljni redoslijed "što je danas na rasporedu".
- **Zaštita od zloupotrebe:** namjerno izostavljena u v1 (mali lokalni portal, nizak stvarni rizik) — ako se pokaže problem, dodaje se rate-limiting naknadno.

**Razmotrene alternative:**
- Deduplikacija posjetitelja (kolačić/sesija) — odbačeno, korisnik eksplicitno traži rješenje bez registracije/identifikacije, a session-tracking infrastruktura ne postoji nigdje drugdje u portalu.
- Fiksni apsolutni pragovi za oznake (npr. "score > 50 = 🔥") — odbačeno, zahtijeva stalno ručno podešavanje kako baza raste; percentilni pristup se sam prilagođava.
- Popularity score mijenja redoslijed glavnih kronoloških lista — odbačeno, portal je fundamentalno "što je danas na rasporedu" alat (Faza 4, Dan 1), miješanje s popularnošću bi zbunilo osnovnu svrhu.

**Posljedice:**
Prvi javni (neautenticirani) upisni put u portalu — RLS mora eksplicitno dopustiti anon INSERT na `event_interactions`, po prvi put izvan dosadašnjeg "javnost samo čita" obrasca. Buduće proširenje (share/calendar tracking, drugi kriteriji) zahtijeva samo novi `interaction_type` red u CHECK-u i eventualno novu težinu u formuli, ne novu shemu.

---

## ADR-015: Ručni admin odabir "TOP događaja" u panelu "U trendu"
**Datum:** 2026-07-20
**Status:** Prihvaćeno

**Kontekst:**
Korisnik želi da administrator, uz automatski popularity score (ADR-014), može ručno istaknuti jedan događaj po vlastitom izboru u panelu "U trendu" na naslovnoj — konzistentno s ADR-002 (ljudska provjera prije objave, human-in-the-loop) proširenim i na isticanje, ne samo objavu.

**Odluka:**
- `events.is_admin_featured` boolean stupac (`0012_admin_featured_event.sql`), zadano `false`.
- **Samo jedan događaj smije biti istaknut u isto vrijeme** — provodi se u aplikacijskom sloju (`clearOtherAdminFeatured()` u `src/lib/admin-events.ts`, poziva se prije svakog upisa/izmjene koja postavlja `is_admin_featured: true`), ne DB constraintom (partial unique index) — jednostavnije, dovoljno za jednog kuratora bez konkurentnih pisanja u isto vrijeme (isti duh kao ADR-006).
- Admin-istaknut događaj **uvijek zauzima prvo mjesto** u panelu "U trendu" (`getTrendingPanelEvents()`), bez obzira na vlastiti popularity_score — ostatak popunjava algoritam (`getTopPopularEvents()`), bez dupliciranja.
- Dobiva zasebnu, transparentnu oznaku **📌 Urednički izbor** (peti `PopularityBadge`), vizualno odvojenu od 4 algoritamske oznake (ADR-014) — korisnici portala trebaju moći razlikovati "ovo je algoritam izračunao" od "ovo je uredništvo odabralo".
- Istaknuti događaj mora biti nadolazeći (`start_at >= now()`) i objavljen da bi se prikazao — prošao/neobjavljen admin izbor jednostavno nestaje iz panela bez potrebe za pozadinskim zadatkom koji bi to čistio.

**Razmotrene alternative:**
- DB partial unique index za "samo jedan featured" — odbačeno kao prerana kompleksnost za jednog administratora; app-layer provjera je dovoljna i lakše razumljiva.
- Admin odabir bez posebne oznake (samo prvo mjesto, bez 📌) — odbačeno, netransparentno bi izgledalo kao da je događaj "najpopularniji" kad je zapravo ručni izbor.

**Posljedice:**
`src/components/admin/EventForm.tsx` dobiva treće fieldset polje (uz pametne filtre i status) za ovu opciju; `novi/actions.ts` i `uredi/actions.ts` pozivaju `clearOtherAdminFeatured()` prije upisa. Ako se u budućnosti doda drugi kurator (ADR-007 rizik — svaki autenticirani korisnik je admin), "posljednji pobjeđuje" ponašanje ovog jednostavnog pristupa ostaje prihvatljivo dok postoji samo jedan stvarni administrator.

---

## ADR-016: Javni obrazac "Prijavi događaj" — anon INSERT s pooštrenim RLS i column-level zaštitom kontakta
**Datum:** 2026-07-21
**Status:** Prihvaćeno

**Kontekst:**
PROJECT_BRIEF §5/§11 i ADR-011 stavljali su javni obrazac "Prijavi događaj" u backlog dok se ne donese novi ADR — sudarao se s ADR-004 (unos isključivo putem admina) i ADR-007 (RLS pretpostavlja "svaki autenticirani korisnik = admin", nema role-provjere). Korisnik sad traži da bilo koji posjetitelj bez registracije može predložiti događaj, uz zadržan human-in-the-loop princip (ADR-002): prijedlog ostaje `pending_review` dok ga admin ručno ne odobri/odbije kroz postojeći edit flow (`/admin/dogadjaji/[id]/uredi`, već ima status dropdown — ne treba nova admin queue stranica, samo lakše filtriranje).

**Odluka:**
- Prijedlozi idu izravno u `events` s `status='pending_review'` (postojeći `event_status` enum, ADR-007), ne u zasebnu staging tablicu — iskorištava infrastrukturu koja već postoji upravo za ovaj scenarij.
- Dva nova nullable stupca: `submitter_email` (obavezan na razini forme/Server Actiona, ne DB constrainta — isti obrazac kao `image_url` obaveznost, ADR iz Faze 8 Dan 13), `submitter_phone` (opcionalan). Null za sve postojeće admin-unesene događaje.
- **RLS `WITH CHECK` je stvarna granica sigurnosti, ne Next.js forma** — Supabase REST API je izravno dostupan bilo kome s anon (publishable) ključem, forma i Server Action se mogu zaobići izravnim POST-om. Nova politika `events_public_submit` (`for insert to anon`) provjerava `status = 'pending_review' and is_admin_featured = false and created_by is null` — bez obzira što klijent pošalje, red koji ne zadovoljava ta tri uvjeta se odbija. Sprječava anonimnog pošiljatelja da izravno objavi (`status='published'`), samoistakne (`is_admin_featured=true`, zaobilazeći ADR-015 "samo jedan admin izbor") ili se lažno predstavi kao admin-unos (`created_by` postavljen).
- **Column-level `REVOKE SELECT (submitter_email, submitter_phone) FROM anon`** — nezavisno od RLS-a. Postojeća `events_public_read_published` politika je row-level ("javnost vidi objavljene retke"), ne column-level ("javnost vidi ova polja") — bez eksplicitnog REVOKE-a, čim admin odobri prijedlog (status → published), bilo tko bi preko API-ja mogao upitati baš te dvije kolone i dobiti kontakt podatke prijavitelja koji su bili namijenjeni isključivo adminu.
- Captcha: jednostavno računsko pitanje generirano server-side (dva broja kao skriveni inputi + vidljivo polje za odgovor), obična usporedba na serveru — namjerno bez kriptografskog potpisa/HMAC-a i bez vanjskog servisa (reCAPTCHA i sl.), u duhu ADR-006 ("ne uvoditi tehnologiju/ovisnost bez razloga za problem ove veličine" — mali lokalni portal, cilj je generički bot promet, ne ciljani napad).
- Fotografija u javnoj formi: samo `image_url` polje, opcionalno (za razliku od admin forme gdje je obavezno, Dan 13/22) — bez uploada datoteke, postojeći `event-images` Storage bucket namjerno se ne dira (zahtijeva `authenticated`, otvaranje anon uploada je zaseban, veći sigurnosni rizik izvan opsega ovog zadatka).
- Javna forma je uža od admin forme: naslov, kategorija, lokacija, početak, kraj (opcionalno), opis, mjesto održavanja, URL fotografije (opcionalno), e-mail*, telefon (opcionalno). Bez `organizer_contact`/`source_url`/status polja — to admin po potrebi dopunjuje pri odobravanju.

**Razmotrene alternative:**
- Zasebna staging tablica za prijedloge, kopiranje u `events` tek pri odobrenju — odbačeno; `event_status` enum je od ADR-007 nadalje eksplicitno predviđen za točno ovaj scenarij, staging tablica bi duplicirala shemu i zahtijevala dodatan korak kopiranja bez stvarne koristi za portal ove veličine.
- Prava role-provjera (posebna `profiles`/`roles` tablica) prije javnog upisa — odbačeno, isto obrazloženje kao ADR-007: prerana kompleksnost dok postoji samo jedan/nekoliko povjerenih admina; anonimni upis se ovdje ionako ne oslanja na role-razlikovanje nego na RLS `WITH CHECK` koji ne ovisi o identitetu pošiljatelja.
- reCAPTCHA ili slična vanjska captcha usluga — odbačeno, dodaje vanjsku ovisnost i trošak za razinu zaštite koja ovdje nije potrebna (ADR-006 duh); jednostavno računsko pitanje dovoljno je protiv generičkih botova.
- Oslanjanje isključivo na RLS row-level politiku bez column-level REVOKE-a — odbačeno nakon što je analiza pokazala konkretan scenarij curenja podataka (kontakt prijavitelja čitljiv nakon objave) koji row-level RLS sam po sebi ne pokriva.

**Posljedice:**
Prvi anonimni upisni put u `events` tablicu (dosad su anon INSERT-i postojali samo na `event_interactions`, ADR-014 — bez osjetljivih podataka). Admin edit forma (`EventForm.tsx`) treba prikazati `submitter_email`/`submitter_phone` (samo autenticirano, Dan 3) i trenutno joj nedostaje "Odbijeno" (`rejected`) opcija u statusnom dropdownu (`STATUS_OPTIONS`) — uočeno pri reviewu postojećeg admin flowa, popravlja se u Danu 3 uz ostatak admin strane. Buduće izmjene RLS politika na `events` moraju uzeti u obzir da sad postoje dvije INSERT politike (`events_admin_full_access` za authenticated, `events_public_submit` za anon) s različitim `WITH CHECK` uvjetima — ne smiju se stopiti bez pažljive provjere da admin i dalje može postavljati `status='published'`/`is_admin_featured=true` slobodno.

**Ispravak (isti dan, otkriven uživo testiranjem):** `revoke select (submitter_email, submitter_phone) on events from anon;` iz `0014` pokazao se **neučinkovitim** — service-role/anon test skripta potvrdila je da je anon i dalje mogao pročitati obje kolone na objavljenom događaju. Uzrok je dokumentirana Postgres zamka: anon je SELECT na `events` imao dodijeljen na razini cijele tablice (Supabase to radi automatski pri kreiranju tablice), a column-level REVOKE ne oduzima pristup koji dolazi kroz taj širi table-level grant — mora se prvo ukloniti table-level SELECT pa eksplicitno dodijeliti SELECT na dopuštene kolone. Ispravljeno u `0015_fix_events_column_privileges.sql` (`revoke select on events from anon` + `grant select (...)` s eksplicitnim popisom svih kolona osim `submitter_email`/`submitter_phone`). Posljedica za buduće migracije: otkad je ovo primijenjeno, **svaki novi stupac na `events` mora biti eksplicitno dodan na `grant select (...)` popis** da bude javno čitljiv — automatsko nasljeđivanje preko table-level granta više ne vrijedi za anon rolu na ovoj tablici.

---

## ADR-017: Nova kategorija "Društvo" — 7. kategorija, dopunjuje ADR-013
**Datum:** 2026-07-21
**Status:** Prihvaćeno

**Kontekst:**
Korisnik je uočio da trenutnih 6 kategorija (ADR-013) nema mjesto za politička, vjerska i slična događanja (npr. sjednice, prosvjedi, hodočašća, crkveni blagdani, predstavljanja knjiga s društvenom tematikom) — ne uklapaju se prirodno ni u jednu postojeću kategoriju, a "Ostalo" je namjerno uklonjen kao ventil (ADR-013).

**Odluka:**
Dodaje se 7. kategorija: `slug='drustvo'`, `name='Društvo'`, `sort_order=7` (na kraju popisa). Provedeno kao čist `INSERT` (`0016_kategorija_drustvo.sql`), ne kao izmjena postojećih redaka — za razliku od ADR-013 gdje su se mijenjali/brisali postojeći redci, ovdje se ništa ne dira, pa nema rizika za postojeće `?kategorija=` linkove ili podatke. Nova ručno pisana SVG linijska ikona (`IconDrustvo` u `CategoryIcon.tsx`, dvije stilizirane osobe) u istom stilu kao ostalih 6 (ADR-006 — bez ikonografske biblioteke). Sva ostala mjesta (`FilterBar`, `CategoryStrip`, admin `EventForm`, javna `/prijavi-dogadaj` forma) dohvaćaju kategorije dinamički iz baze pa ne trebaju izmjenu koda — nova kategorija se pojavljuje automatski svugdje čim je red u bazi.

**Razmotrene alternative:**
- Uklopiti politička/vjerska događanja u "Velike Manifestacije" ili "Kultura & Kazalište" — odbačeno, korisnik eksplicitno traži zasebnu kategoriju jer se ne uklapaju semantički (velika manifestacija implicira razmjer/poznatost, kultura&kazalište implicira umjetnički sadržaj).
- Širi naziv poput "Društvo & Politika" — odbačeno, korisnik je izričito zatražio kratki naziv "Društvo" koji već prirodno pokriva i vjerski segment bez potrebe za dužim nazivom.

**Posljedice:**
Broj kategorija raste s 6 na 7, i dalje unutar preporučenog raspona za filter UI (5-9, ADR-005). `CategoryStrip` pill red (Dan 29) automatski dobiva 8. pilulu (7 kategorija + "Sve") — horizontalni scroll red već je dizajniran za promjenjiv broj stavki, nema potrebe za dodatnom prilagodbom layouta.

---

## ADR-018: Sigurnosni audit (2026-07-21) — headeri, image upload allowlist, SECURITY DEFINER status-check, rate limit na event_interactions
**Datum:** 2026-07-21
**Status:** Prihvaćeno

**Kontekst:**
Korisnik je zatražio potpuni enterprise-stil sigurnosni audit (OWASP ASVS Level 2 okvir, 20 sekcija: secrets/dependency/Next.js/auth/authz/input-validation/API/HTTP headers/frontend/Vercel/GitHub/DAST/risk-assessment). Statička analiza cijelog `src/`, `supabase/migrations/`, konfiguracije, `npm audit`, `git log` za povijest tajni, i pasivna provjera produkcije (`curl` na headere/robots/sourcemape, bez aktivnog fuzzinga). Puni izvještaj (`SECURITY_AUDIT_2026-07-21.md`, poslan korisniku, nije committan u repo) dao je ocjenu 67/100 bez ijednog Critical/High nalaza — očekivano za mali solo-developer portal bez korisničkih računa, plaćanja ili PII na velikoj skali. Četiri nalaza odabrana za popravak u istoj sesiji, redoslijedom po omjeru učinak/trud:

**Odluka:**

1. **HTTP security headeri** (`next.config.ts`) — dodan `headers()` i `poweredByHeader: false`. Namjerno BEZ `script-src`/`default-src` restrikcije u ovoj iteraciji: Next.js App Router ubrizgava inline hydration `<script>` tagove, a stranica događaja ima vlastiti inline JSON-LD `<script>` (`structured-data.ts`) — stroga CSP bez nonce-a bi ih blokirala bez prethodnog uvida u razmjer promjene. Dodano: `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, `Referrer-Policy: strict-origin-when-cross-origin`, `Permissions-Policy`, i CSP ograničen na `frame-ancestors 'none'; base-uri 'self'; form-action 'self'` (ne dira script loading). Uživo provjereno: dev server je hot-reloadao config, `curl` potvrđuje sve headere prisutne i `X-Powered-By` uklonjen, naslovna i stranica događaja (`/dogadjaji/belot`) rendaju bez console grešaka, JSON-LD `<script>` i dalje parsira ispravno.
2. **Image upload allowlist** (`src/lib/admin-events.ts`, `uploadEventImage`) — ekstenzija se prije izvodila iz klijentski poslanog `file.name`, `contentType` iz klijentski poslanog `file.type`, bez provjere; bucket je javan pa bi npr. `.svg` s ugrađenim `<script>`om bio uploadan i javno dostupan na svom URL-u. Popravak: `ALLOWED_IMAGE_TYPES` mapa (`image/jpeg`/`image/png`/`image/webp`) određuje i dopušten tip i ekstenziju — bilo što drugo se odbija prije poziva Storage-u. Rizik je bio nizak već i prije popravka (zahtijeva autenticiranu admin sesiju, ADR-007), ali bi eskalirao da ADR-007 pretpostavka ikad pukne. Uživo provjereno service-role skriptom na stvarnom `event-images` bucketu: legitiman PNG upload i dalje uspijeva i javno je dostupan s ispravnim `content-type`, testna datoteka obrisana nakon provjere.
3. **SECURITY DEFINER status-check** (`event_popularity_score`/`event_is_trending`/`event_view_count`, migracija `0017`) — **CONFIRMED live testom, ne samo čitanjem koda**: service-role je napravio skriven `pending_review` event s 3 lažna pregleda; anon `SELECT` na `events` ispravno vratio prazan niz (RLS radi), ali `anon.rpc('event_view_count', {p_event_id: <taj id>})` vratio **3**, `event_is_trending` **true**, `event_popularity_score` stvaran broj — sve dok je pozivatelj znao/pogodio UUID skrivenog reda. Uzrok: te tri funkcije su SECURITY DEFINER namjerno (bypass RLS na `event_interactions` radi javne agregacije unutar `events_on_date`/`events_in_range`/`top_popular_events`, ADR-014), ali nikad nisu same provjeravale je li `p_event_id` uopće `status='published'` — pozivateljske funkcije to filtriraju PRIJE poziva za interni put, ali izravan RPC poziv (anon.rpc(...) izravno na REST API, mimo liste) tu provjeru nije imao. Popravak: `exists (select 1 from events e where e.id = p_event_id and e.status = 'published')` provjera dodana unutar sve tri funkcije (`CREATE OR REPLACE`, potpis nepromijenjen). Uživo re-testirano nakon primjene: identičan scenarij sad vraća `0`/`false`/`0`, kontrola na `published` eventu i dalje vraća stvaran broj (2).
4. **Rate limit na `event_interactions` insert** (migracija `0018`, ispravljena u `0019`) — anon INSERT je bio potpuno otvoren (`with check (true)`, 0009), bez ikakvog ograničenja; skripta koja ponavlja insert na isti `event_id` može umjetno naduvati popularity_score i 🔥/📈 oznake (ADR-014) i poziciju u "U trendu" panelu. Korisnikova odluka o pragu: **20 upisa / 60 sekundi po jednom `event_id`** (ne po posjetitelju — nema identifikacije, namjerno, ADR-014; ne sprječava distribuirani spam preko više eventa, ali brani naduvavanje jednog konkretnog eventa preko realnog broja pregleda malog regionalnog portala). Implementirano kao `BEFORE INSERT` trigger + kompozitni indeks (`event_id, created_at`).

**Ispravak (isti dan, otkriven uživo testiranjem — isti obrazac kao ADR-016/0014→0015):** prva verzija triggera (`0018`) bila je obična (SECURITY INVOKER) plpgsql funkcija. Live test je pokazao: pozvana kao service-role, ispravno blokira nakon 20 insertova; pozvana kao anon, **svih 25 test-insertova prošlo bez greške**. Uzrok: trigger-ova vlastita `select count(*) from event_interactions ...` izvršava se s privilegijama pozivatelja (anon), a anon nema NIKAKVU SELECT politiku na `event_interactions` (samo INSERT, namjerno, ADR-014/0009) — RLS je triggeru vraćao 0 redaka bez obzira koliko ih stvarno postoji, limit se nikad nije mogao dosegnuti. Popravljeno u `0019`: funkcija postaje `SECURITY DEFINER` (isti obrazac kao #3 gore), broji retke s privilegijama vlasnika funkcije bez izlaganja redaka pozivatelju. Uživo re-testirano: točno 20 anon insertova uspijeva, 21. odbijen s očekivanom porukom, stvaran broj redaka u bazi = 20, normalno praćenje jednog pregleda (`ViewTracker` scenarij) i dalje radi bez greške.

**Razmotrene alternative:**
- Stroža CSP (`script-src 'self'` bez `unsafe-inline`) odmah u prvoj iteraciji — odbačeno, prevelik rizik slomiti JSON-LD/hydration bez nonce-infrastrukture i opsežnog testiranja svih ruta; ostavljeno kao poznat sljedeći korak.
- Rate limit po IP-u/posjetitelju umjesto po eventu — odbačeno, zahtijevao bi identifikaciju posjetitelja koju ADR-014 eksplicitno izbjegava, ili vanjsku infrastrukturu (npr. Upstash Redis za Vercel serverless shared state) — nova ovisnost protiv ADR-006 duha dok postojeći per-event pristup dovoljno brani stvarno napadnutu površinu.
- reCAPTCHA ili slična vanjska captcha usluga za `/prijavi-dogadaj` (spomenuto u audit izvještaju kao mogući popravak za trivijalno zaobilazivu captchu) — nije primijenjeno u ovoj sesiji, ostaje otvorena stavka niskog prioriteta.

**Posljedice:**
Tri migracije u repozitoriju (`0017`, `0018`, `0019`), sve primijenjene ručno u Supabase SQL Editoru. `next.config.ts` i `src/lib/admin-events.ts` izmijenjeni. Preostale stavke iz punog audit izvještaja (potpisana/HMAC captcha na `/prijavi-dogadaj`, ujednačen error-handling u admin Server Actions, `poweredByHeader`/CSP daljnje pooštravanje sa nonce-ovima, Dependabot, ručna provjera Vercel Preview/Production env razdvojenosti i Supabase Auth rate-limit postavki) ostaju u backlogu, nisu dio ove ADR odluke. **Metodološka pouka potvrđena drugi put u ovom projektu**: SECURITY DEFINER/RLS interakcije (i sad: trigger-privilege/RLS interakcije) se moraju live testirati service-role+anon skriptom prije nego se bilo koji nalaz proglasi zatvorenim — statička analiza koda nije dovoljna niti za pronalaženje niti za potvrdu popravka takvih problema.

**Dopuna (2026-07-21, ručno potvrđeno u Supabase Dashboardu od strane korisnika):** Authentication → Providers/Settings — javna registracija (email signup) je **isključena**. Ovim je potvrđeno da ADR-007 pretpostavka ("svaki autenticirani Supabase Auth korisnik = admin") trenutno vrijedi bez rizika neovlaštene registracije — poznat rizik iz ADR-007 od 2026-07-14 prvi put stvarno provjeren, ne samo pretpostavljen. Rate limit na sign in/sign up pokušajima: **30 pokušaja / 5 minuta (do 360/sat)** — Supabase GoTrue default, dovoljna osnovna brute-force zaštita za jedan admin račun s jakom lozinkom (nije mijenjano, procijenjeno kao razumno za trenutni opseg). Ovim je zatvorena posljednja "Nije potvrđeno" stavka iz sigurnosnog audita (§16 nalaz #8 / §20 akcijski plan, izvještaj 2026-07-21) — nema koda za promijeniti, samo verifikacija postojeće postavke.

**Dopuna (2026-07-22) — globalni rate limit na javne prijave događaja (`/prijavi-dogadaj`):** posljednja preostala stavka iz audit nalaza #2/#3 (captcha na javnoj formi je trivijalno zaobrediva — brojevi u hidden inputima, vidljivi u HTML izvoru — i sam insert nije imao ikakav rate limit). Za razliku od `event_interactions` (0018/0019), svaka javna prijava stvara NOVI red u `events` — nema zajedničkog `event_id` na koji bi se vezao per-row trigger — pa je ovo **globalni** prag preko svih anon prijava zajedno, ne po posjetitelju (nema identifikacije, isti duh kao ADR-014). Korisnikova odluka o pragu: **5 prijava / 10 minuta, globalno**. Trigger (`0020_public_submission_rate_limit.sql`) prepoznaje "javnu prijavu" po istom obrascu koji već zahtijeva RLS `WITH CHECK` politika `events_public_submit` (0014): `status = 'pending_review' AND created_by IS NULL` — admin ručno postavljen "Na čekanju" status uvijek ima `created_by` postavljen, pa se ne računa u prag. Funkcija je postavljena **`SECURITY DEFINER` od početka** (naučeno iz 0018→0019 iste-dan greške): anon nema nikakvu SELECT politiku na `events` za status različit od `published`, pa bi obična (SECURITY INVOKER) trigger funkcija bila RLS-blind na isti način kao prošli put — ovaj put je to ugrađeno u prvu verziju migracije, ne otkriveno naknadno live testom.

Uživo provjereno service-role+anon skriptom: 7 uzastopnih anon prijava — točno 5 uspješnih, 6. odbijena s očekivanom porukom ("public event submission rate limit exceeded"), 7. također odbijena. Nakon service-role čišćenja test-redaka, jedna nova anon prijava opet prolazi bez greške (limit je dinamičan, ne trajno zaključan). Test-skripta prvotno je pogrešno prijavila RLS grešku na SVIH 7 pokušaja zbog vlastite greške (`.select()` nakon anon inserta pokušava pročitati natrag `pending_review` red, što RLS SELECT politika ne pokriva — identična zamka kao ona dokumentirana u CHANGELOG-u za `submitEvent` samu, Dan 45) — ispravljeno uklanjanjem `.select()` iz test-skripte (ne iz aplikacijskog koda, koji to već ispravno izbjegava), nakon čega je test ispravno pokazao 5/6/7 ponašanje. Nema izmjene u `src/app/prijavi-dogadaj/actions.ts` — postojeće rukovanje greškama (generička poruka za bilo koju grešku osim 23505 sudara sluga) već ispravno pokriva i ovaj novi slučaj.

**Dopuna (2026-10-12) — zatvorene preostale stavke audita: stroga CSP s nonceom, HMAC captcha, Dependabot.** **CSP:** `src/proxy.ts` za svaki zahtjev stranice generira jednokratni nonce i postavlja `script-src 'self' 'nonce-…' 'strict-dynamic'; object-src 'none'; base-uri 'self'; form-action 'self'; frame-ancestors 'none'` (u devu + `'unsafe-eval'`, Next.js docs); Next.js nonce sam dodaje svojim skriptama. **Opseg namjerno samo skripte** — `img-src`/`style-src`/`connect-src` nisu ograničeni (slike sponzora/Supabase Storage, inline stilovi, fetch prema Supabaseu): manji sigurnosni dobitak, znatno veći rizik loma. **Iznimke** (zadržavaju blaži CSP iz `next.config.ts`): `/pdf` (samostalni uređivač s inline skriptama i pdf.js `eval`/`new Function` — nonce nije primjenjiv na tuđi statički HTML), `/api/*` i statične datoteke. Nonce zahtijeva dinamičko renderiranje — sve stranice portala već su bile dinamičke (ƒ), pa nema promjene performansi. Razmotreno: SRI/hash pristup (experimental u Next 16) — odbačen kao eksperimentalan. **Captcha** i **Dependabot** — vidi CHANGELOG 2026-10-12. Uživo provjereno na produkcijskom buildu: svih 160 skripti naslovne s nonceom, hidracija/klijentska navigacija/server akcija rade bez CSP grešaka, a injektiran `<img onerror>` (tipičan XSS) **blokiran** s CSP porukom na stranicama portala.

## ADR-019: Globalna pretraga (search) — zamjenjuje search stavku ADR-011
**Datum:** 2026-07-22
**Status:** Prihvaćeno

**Kontekst:**
ADR-011 (2026-07-16) eksplicitno je izbacio search "ne ide čak ni u backlog", uz obrazloženje da ADR-008 filter po kategoriji/lokaciji dovoljno pokriva potrebe pri tadašnjoj veličini baze. U sklopu šire UX nadogradnje portala (2026-07-22) korisnik je izravno zatražio globalnu search traku (po nazivu, lokaciji, ključnim riječima) kao Prioritet 2/10, uz obrazloženje da korisnici žele brzo naći što ih zanima bez scrollanja/klikanja kroz filtere. Upitan izravno je li ovo svjesno preokretanje ADR-011 (a ne tiho zaobilaženje), korisnik je potvrdio: da, uvesti search uz novi ADR.

**Odluka:**
- Nova globalna search traka pretražuje `title`, `description`, `venue_name`, `location_name` i `organizer_name` — svi tekstualni podaci korisni posjetitelju koji zna dio naziva/mjesta/organizatora, ali ne zna u koju kategoriju/regiju spada.
- **Implementacija: `ilike` (case-insensitive substring) preko Supabase upita, ne Postgres full-text search (tsvector/GIN indeks).** U duhu ADR-006/ADR-008 ("ne uvoditi kompleksnost bez razloga za problem ove veličine") — baza ima red veličine desetaka događaja, `ilike` je dovoljan i lako se kasnije zamijeni bez promjene UI-a ako korpus naraste.
- **Search obuhvaća SVE nadolazeće objavljene događaje, ne samo trenutni 10-dnevni prozor** (Faza 8 Dan 35) — korisnik koji traži poznati naziv očekuje da ga nađe bez obzira pada li unutar trenutno prikazanog raspona. Prošli događaji ostaju isključeni (dosljedno ostatku portala, koji je unaprijed usmjeren).
- Nova ruta `/pretraga` (SSR, GET query parametar `q`), obična `<form method="get">` bez JS-a (dosljedno ADR-008 no-JS filtrima), rezultati grupirani/sortirani po `start_at` (bliži događaj prvi), reciklira `EventRow` za prikaz.
- `/pretraga` se **ne dodaje u `sitemap.ts`** — isti obrazac kao filtrirani prikazi (Faza 8 Dan 1): dinamični/upitno-ovisni sadržaj namjerno ne dobiva zaseban kanonski URL, izbjegava tanko/duplicirano indeksiranje.

**Razmotrene alternative:**
- Postgres full-text search (`tsvector` + GIN indeks) — odbačeno za sada, prerana kompleksnost za trenutnu veličinu baze; `ilike` dovoljan, nadogradnja ostaje moguća bez promjene UI-a.
- Client-side instant search (dohvat svih događaja u JS, filtriranje u pregledniku) — odbačeno, gubi SSR/SEO prednosti (ADR-001/ADR-009 duh) i loše skalira kad baza naraste.
- Ograničiti search na trenutno prikazani raspon (10 dana) — odbačeno, protivno samoj svrsi search-a (korisnik ne bi trebao unaprijed znati je li događaj "u prozoru").

**Posljedice:**
`src/lib/events.ts` dobiva `searchEvents(query)`. Ovaj ADR formalno preokreće search-related zaključak ADR-011 (stavka #2) — ostatak ADR-011 (naziv projekta, javni obrazac ide u backlog) ostaje na snazi bez izmjena.

## ADR-020: Automatizacija prikupljanja događaja — arhitektura pilota (emedjimurje.net.hr)

**Datum:** 2026-08-03
**Status:** Prihvaćeno

**Kontekst:**
PROJECT_BRIEF §8 planira Fazu 6 (AI moduli) i Fazu 7 (automatizacija
prikupljanja) kao svjesno izvan opsega v1 (§5). ADR-001 je već odabrao
stack (n8n orkestracija, Python skripte, Claude API), ali nijedna
konkretna arhitektonska odluka (hosting, repo lokacija, dedup strategija,
opseg admin queuea) nije donesena prije ove sesije. Cilj: prvi radni krak
— scraping pilot izvora (emedjimurje.net.hr/dogadjaji/lista/), AI
ekstrakcija/kategorizacija/dedup, upis u `events` na `pending_review`, uz
admin queue dovoljno dorađen da review bude praktičan (PROJECT_BRIEF §5
eksplicitan preduvjet).

**Odluka:**
- **n8n hosting:** self-hosted (besplatna opcija), Docker Compose na VM po
  korisnikovom izboru — postavljeno da bude održivo samostalno uz Claude
  Code asistenciju (dokumentirano korak-po-korak u `automation/README.md`,
  Korak 5, odgođeno na sljedeću sesiju jer zahtijeva stvarnu VM odluku).
- **Repo lokacija:** isti git repo, novi folder `automation/` — jedan
  izvor istine, ista git povijest/dokumentacija kao ostatak projekta.
  Adapter sučelje (`adapters/base.py`) namjerno minimalno (jedna metoda,
  `RawEvent` dataclass) da svaki budući izvor (RSS, JSON export, drugi
  HTML layout) implementira isti protokol bez diranja `pipeline.py`.
- **Ekstrakcija/kategorizacija:** Claude API (tool-use s prisilnom
  `extract_event` shemom) prima STVARAN popis kategorija/lokacija iz baze
  u promptu (ne smije halucinirati nepostojeće slugove) i eksplicitno
  vraća `confident: false` kad datum/kategorija/lokacija nisu jasni iz
  izvornog teksta — takav zapis se preskače, ne upisuje se nagađanje.
- **Deduplikacija — dva sloja:** (1) `source_url` unique constraint na
  razini baze (`events_source_url_unique` partial index,
  `supabase/migrations/0024`) — re-scrape iste stranice postaje update
  postojećeg retka, ne novi insert; (2) fuzzy match naslova (rapidfuzz,
  prag 85%) među kandidatima iste lokacije unutar ±1 dan — hvata isti
  događaj unesen ručno ili s drugog izvora, što `source_url` sam po sebi
  ne može pokriti.
- **Kritično rješenje — kolizija s rate-limit trigerom (ADR-016):**
  `enforce_public_submission_rate_limit` triger (`0020`) je `BEFORE
  INSERT ON events` (ne ograničen na `anon` rolu) i broji SVAKI insert
  gdje je `status='pending_review' AND created_by IS NULL`, prag 5/10min
  globalno, namijenjen javnoj prijavi. Scraper insert preko
  `service_role` bi upao u ISTI limit da `created_by` ostane `NULL`.
  Rješenje: dedicated "scraper" Supabase Auth service-account, čiji se
  UUID postavlja kao `created_by` za svaki automatizirani insert — uvjet
  trigera (`created_by IS NULL`) više ne vrijedi, bez ikakve izmjene
  postojeće migracije/trigera. Isti UUID ujedno omogućuje razlikovanje
  "scraped" od "ručno/CSV/javno unesenih" događaja neovisno o
  `source_name` polju.
- **Admin queue dorada (odmah, ne odgođeno):** `/admin/dogadjaji` dobiva
  🔗 source badge (naziv izvora, link na `source_url`) po retku i bulk
  odobri/odbaci akciju (checkbox po retku, vidljivo samo kad je
  `status=pending_review` filter aktivan) — bez toga bi review desetaka
  scraped događaja odjednom bio nepraktičan kroz postojeći pojedinačni
  uredi/obriši flow (ADR-016 presedan).
- **Novi `source_name` stupac** (uz postojeći `source_url` iz
  `0001_init_schema.sql`) — eksplicitno dodan u anon column grant popis
  (`0024`, prati ADR-016 "Ispravak" zamku: table-level SELECT je uklonjen
  otkad je `0015` primijenjen, svaki novi stupac mora biti eksplicitno
  dodan da bude javno čitljiv).

**Razmotrene alternative:**
- n8n Cloud (managed) — odbačeno za sada, korisnik eksplicitno traži
  besplatnu opciju; self-hosted Docker ostaje dovoljno jednostavan uz
  dokumentaciju + Claude Code asistenciju za buduće održavanje.
- Presko čiti n8n i koristiti samo Vercel Cron + skriptu — odbačeno,
  ADR-001 već odlučio n8n za orkestraciju, a `pipeline.py` je svejedno
  napisan kao samostalan CLI neovisan o n8n-u pa se ta opcija ne gubi ako
  se ikad pokaže boljom.
- Zasebna staging tablica za scraped prijedloge — odbačeno, isti razlog
  kao ADR-016: `event_status` enum je od ADR-007 nadalje predviđen točno
  za ovaj scenarij, staging tablica bi duplicirala shemu.
- Samo `source_url` unique bez fuzzy sloja — odbačeno, ne hvata isti
  događaj unesen ručno ili s drugog izvora pod drugim URL-om, čest slučaj
  za regionalne portale koji prenose iste vijesti.
- DB-level (SQL trigger) rate limit specifično za scraper insertove —
  odbačeno, `pipeline.py` je jedini pouzdani klijent (service_role, ne
  adversarial anon promet), app-layer safety cap (max broj insertova po
  pokretanju) dovoljan je ako ikad zatreba, u duhu ADR-006.

**Dopuna (2026-08-03, isti dan) — Korak 5 proveden, konkretan hosting:**
Migracija 0024 primijenjena uživo (korisnik, Supabase SQL Editor), dedicated
scraper Auth korisnik kreiran, `automation/.env` popunjen — potvrđeno
service-role skriptom (unique constraint odbija duplikat, `created_by`
scraper insert zaobilazi rate-limit trigger, anon vidi `source_name` ali ne
`submitter_*`, sve test-retke obrisane nakon provjere). Nakon toga proveden
**pun end-to-end dry-run** protiv stvarnog izvora (24 dohvaćena, 23 uspješno
ekstrahirana, 1 ispravno preskočen kao "nesiguran" — Claude nije nagađao) i
potom **stvaran upis** (23 nova reda, `status='pending_review'`, provjereno
upitom: 0 duplikata slugova, svi `created_by` = scraper UUID).

Hosting izbor za n8n (Korak 5): **Oracle Cloud Free Tier** (Always Free ARM
VM, `VM.Standard.A1.Flex`) — trajno besplatno unutar limita, always-on
(za razliku od lokalnog računala koje se gasi). `automation/deploy/`
(`Dockerfile`, `docker-compose.yml`, README) — n8n i `automation/` u
**istom** Docker kontejneru (n8n-ova službena slika je Node/alpine bez
Pythona; dodavanje `python3`/`pip` u isti image jednostavnije je od
zasebnog servisa + HTTP mosta među njima za jedan cron-pokrenut CLI,
ADR-006 duh). **Pristup n8n sučelju isključivo preko SSH tunela**
(`ssh -L 5678:localhost:5678 ...`), VM nema ništa javno izloženo osim
SSH-a — izbjegava potrebu za domenom/HTTPS certifikatom za jedan admin
alat kojem pristupa samo jedan korisnik povremeno (domena `kamdenes.hr`
ostaje zasebna, odgođena tema, PROJECT_BRIEF). Razmotrena alternativa:
Caddy reverse proxy s automatskim Let's Encrypt certifikatom — odbačeno,
zahtijeva javnu domenu koja eksplicitno nije u opsegu ove sesije; SSH
tunel je funkcionalno dovoljan i sigurniji default (ništa dodatno na
javnom internetu) za ovaj slučaj korištenja.

**Dopuna (2026-08-03, isti dan) — Oracle Cloud registracija blokirana, prelazak na lokalni Docker Desktop:**
Oracle Cloud Free Tier registracija (Dopuna iznad) odbijena je njihovim
sustavom za sprječavanje prijevara ("Ne možemo dovršiti vašu prijavu"),
bez konkretnog razloga i bez jasnog puta do brzog rješenja (support je
spor, ponovni pokušaj nema garanciju uspjeha). Umjesto čekanja,
korisnikova odluka: n8n se pokreće **lokalno preko Docker Desktopa** na
vlastitom Windows računalu — identičan `Dockerfile`/`docker-compose.yml`
iz prve verzije ovog Koraka, bez VM-a i bez SSH tunela (n8n dostupan
izravno na `localhost:5678`, već po defaultu bind-an samo na `127.0.0.1`).
Prihvaćen svjestan kompromis: cron unutar n8n-a okida samo dok je
računalo upaljeno i Docker Desktop aktivan — nema always-on garancije
kakvu bi dao cloud VM. Ne smatra se trajnim rješenjem nego pragmatičnim
korakom da automatizacija stvarno proradi umjesto da čeka na treću
stranu; prelazak na VM (Oracle ili drugi provider) ostaje moguć bez
izmjene koda, samo promjena hosta (`automation/deploy/README.md`
dokumentira oba puta).

**Dopuna (2026-08-03, isti dan) — WSL2 + Docker Desktop instaliran, arhitektura Koraka 5 promijenjena zbog n8n "Docker Hardened Image":**
Docker Desktop je zahtijevao WSL2 (nije bio uključen) — korisnik pokrenuo
`wsl --install` u administratorskoj PowerShell sesiji, uz poznati
"Catastrophic failure" na prvom pokušaju (rijesen restartom prije drugog
pokušaja) i restart Docker Desktopa da prihvati novi WSL2 backend.

**Otkriven pravi arhitekturni problem tek pri prvom pokušaju builda:**
prvotni plan (n8n + `automation/` u ISTOM kontejneru, `apk add python3`
preko Alpine package managera) nije proveden — n8n-ov službeni Docker
image je **"Docker Hardened Image"**, sigurnosna varijanta kojoj je
`apk` namjerno uklonjen iz finalne slike. Provjereno uživo na DVA taga
(`:latest` i `:1`) — oba potvrđeno hardened, nema poznatog "običnog" taga
za zaobilazak. Rješenje: **arhitektura promijenjena na dva kontejnera** —
`n8n` (nepromijenjen službeni image) i novi `automation` servis
(standardni `python:3.12-slim`, mali Flask HTTP wrapper `automation/
server.py` s `/health` i `POST /run?source=...` endpointima oko
postojećeg `pipeline.py`). n8n workflow (`n8n/scraper-workflow.json`)
promijenjen s "Execute Command" čvora na "HTTP Request" čvor koji poziva
`http://automation:8000/run` unutar iste Docker Compose mreže — standardan
n8n integracijski obrazac, ne manje robustan od izvornog plana. `pipeline.
run()` promijenjen da vraća `dict` sa statistikom (ranije samo printao)
da HTTP endpoint ima što vratiti kao JSON.

**Drugo otkriće (isti build ciklus):** stare `N8N_BASIC_AUTH_*` varijable
su no-op u modernoj n8n verziji (2.32.7) — potvrđeno uživo (`curl` bez
ikakvih credentiala vraća 200 na `/`, env varijable su ispravno postavljene
u kontejneru ali n8n ih ignorira). Moderni n8n ima vlastiti ugrađeni
sustav prijave (owner račun kreiran u sučelju kod prvog otvaranja) koji je
potpuno zamijenio stari Basic Auth mehanizam. Mrtve varijable uklonjene iz
`docker-compose.yml`/`.env.example` da ne zavaravaju buduće čitatelje.

**Dopuna (2026-08-03, isti dan) — drugi izvor (mnovine.hr), zajednicka adapter klasa, poboljsan dedup:**
Korisnik predlozio dva nova izvora (`visitmedimurje.com/en/events/`,
`msm.hr`) — oba istrazena uzivo i **odbacena** prije pisanja koda: prvi
nije kalendar (marketinski tekst bez strukture), drugi je sportski news
portal (transferi/izvjestaji, ne najave dogadaja; uzorak od 55 naslova dao
samo 1 nalik najavi, vjerojatno vec dupliciran). Dokumentirano u
`automation/README.md`, "Razmotreni i odbaceni izvori", da buduce sesije
ne ponavljaju isto istrazivanje.

Treci predlozeni izvor, `mnovine.hr/dogadjanja/`, prihvacen — potvrdeno
uzivo da koristi **identican WordPress "The Events Calendar" plugin** kao
pilot (emedjimurje.net.hr), cak i djelomicno isti sadrzaj (dijele
regionalnu bazu dogadaja). Parsing logika izdvojena u zajednicku
`adapters/tribe_events.py` (`TribeEventsListAdapter`) — `emedjimurje.py`/
`mnovine.py` sad su tanki subclassevi (`source_name`/`start_url`), buduci
izvori s istim pluginom (cesto kod HR lokalnih portala) rade isto bez
duplikacije koda.

Dva nalaza otkrivena uzivim testiranjem, oba popravljena prije stvarnog
upisa:
- **Bot-zastita na mnovine.hr** — brze uzastopne paginacijske zahtjeve
  (5 u <1s) vraca 403; isti zahtjev nakon par sekundi pauze radi.
  `PAGE_FETCH_DELAY_SECONDS = 2` dodano izmedu stranica u
  `TribeEventsListAdapter.fetch_raw_events()`.
- **Neograničen vremenski opseg** — mnovine.hr lista moze sadrzavati
  dogadaje/ponude s rasponom od godina (npr. start 2026-07-26, end
  2028-07-26), nekorisno za portal fokusiran na "sto se danas/ovaj tjedan
  dogadja" i skupo (Claude API po dogadaju, dulje paginacija). Korisnikova
  odluka: `max_days_ahead = 30` na `TribeEventsListAdapter` — samo
  dogadaji ciji pocetak pada unutar sljedecih 30 dana, s ranim prekidom
  paginacije cim se prijede granica (lista je sortirana po datumu pocetka
  rastuce).

**Poboljsan dedup (dedup.py):** uzivi test (emedjimurje + mnovine
zajedno) otkrio je pravi propusteni duplikat — "Notorious Festival 2026."
(mnovine) vs. "NOTORIOUS FESTIVAL - Dvodnevni spektakl elektronicke
glazbe" (emedjimurje), identican `start_at`/`location_id`, ali fuzzy
title score (`token_sort_ratio` ~22%, provjereno i `token_set_ratio`/
`partial_ratio`/`WRatio` — svi ispod 35%) daleko ispod
`FUZZY_TITLE_THRESHOLD` (85%) zbog vrlo razlicite duljine/formulacije
naslova. Dodan treci, neovisan sloj: **exact match na `start_at`**
(timezone-aware `datetime` usporedba, ne string jednakost — baza vraca
UTC, Claude Europe/Zagreb offset, ista instanca vremena drugaciji zapis)
medu kandidatima iste lokacije — dva razlicita stvarna dogadaja na ISTOJ
lokaciji u ISTOJ minuti je prakticki nemoguce, siguran signal neovisno o
naslovu. `db.find_fuzzy_candidates` sad vraca i `start_at` po kandidatu.

**Poznato preostalo ogranicenje (namjerno nezatvoreno ovom izmjenom):**
isti "Notorious Festival" par i dalje NIJE uhvacen kad se datumi
razlikuju za tocno 1 dan (dvodnevni festival, izvori razlicito biljeze
koji je "pocetak") ZAJEDNO s vrlo razlicitim naslovima — ni exact-start_at
(razlicit dan) ni fuzzy title (script ~22-33%) ne pogadaju taj specificni
spoj uvjeta. Rjesavanje bi zahtijevalo semanticku (LLM) usporedbu naslova
umjesto string-sličnosti, sto je veci zahvat izvan opsega ove sesije —
ADR-002 human-in-the-loop (admin queue review) ostaje sigurnosna mreza za
ovaj rijedak rubni slucaj, isti duh kao ostatak dedup dizajna.

**Dopuna (2026-10-12) — zatvoreno: Claude kao sudac za sumnjive parove.**
Evaluacija na svih 341 dogadaja u bazi (parovi ista lokacija, ±1 dan)
pokazala je tri stvari: (a) `token_sort_ratio` je bio osjetljiv na velika/
mala slova ("NOTORIOUS" vs "Notorious") — sad `utils.default_process`;
(b) sloj "ista minuta = duplikat" daje lazne pozitive jer je lokacija cijeli
grad/opcina ("Kazaliste, Poco Loco" vs "Moto susret", "Dani svetog
Jeronima" vs predavanje iz programa — svi u istoj minuti, razliciti zapisi);
(c) tekstualna pravila (token_set, zajednicke rijeci, prag) ne mogu
razluciti stvarne duplikate s pomakom dana od razlicitih dogadaja slicnog
naslova (od 4 kandidata 2 duplikata, 2 razlicita — "Ljetna radionica …
Moj vitraj/Origami", "susret zurnih sluzbi"/"Pesjanek run"). **Odluka:**
`extract.is_same_event` (Haiku, tool-use s boolean odgovorom, "kad nisi
siguran — false") odlucuje za (1) svaki par s istom minutom pocetka cije
naslovi nisu gotovo isti i (2) parove ±1 dan s RAZLICITIH izvora koji
dijele specificnu rijec naslova (opce rijeci vrste dogadaja/mjesta
iskljucene). Parovi s ISTOG izvora (razlicit `source_url`) nikad nisu
duplikati — izvor ih sam vodi zasebno (dvije projekcije filma "Grad osvete"
uzastopnim danima). Claude je na svih 6 stvarnih spornih parova odlucio
tocno. Trosak: na cijeloj bazi ~17 parova; u dnevnom radu samo novi zapisi
→ nekoliko poziva. Greska API-ja = "nije duplikat" (radije propustiti
duplikat koji admin vidi u "Mogući duplikati" nego tiho odbaciti pravi
dogadaj). Razmotreno i odbaceno: samo strozi tekstualni prag (ne razlikuje
gornje slucajeve u oba smjera); semanticki embeddingi (nova ovisnost/
infrastruktura za nekoliko parova dnevno).

**Posljedice:**
Migracija `0024` dodaje `source_name`, unique index na `source_url`, i
ažurira anon grant popis. `src/lib/admin-events.ts` i `/admin/dogadjaji`
dobivaju bulk akcije. Novi `automation/` folder (Python, izvan Next.js
build-a) sadrži pilot adapter (`adapters/emedjimurje.py`, uživo testiran
protiv stvarnog izvora — 24 zapisa, ispravna paginacija) + ekstrakcija/
dedup/db moduli, samostalno izvršiv (`python -m automation.pipeline
--source emedjimurje --dry-run`) bez n8n ovisnosti. n8n self-hosting i
prvi live run protiv produkcijske baze ostaju sljedeći korak
(`automation/README.md`, "TODO sljedeća sesija") — zahtijeva korisnikovu
VM odluku i unos pravih API ključeva. Svaki budući novi izvor implementira
`SourceAdapter` sučelje i registrira se u `adapters/__init__.py`, bez
izmjene ostatka pipelinea.

**Dopuna (2026-08-07) — sadržajni fingerprint sprječava ponovljenu Claude ekstrakciju nepromijenjenih zapisa:**
Nakon neočekivano visokog Anthropic troška (03.08. sesija, izgradnja prva
dva izvora), korisnik zatražio plan za ograničavanje troška prije
dodavanja novih izvora. Analizom pipelinea (bez izmjene koda) utvrđen
strukturan uzrok, veći od bilo kojeg pojedinog testa: `TribeEventsListAdapter`
dohvaća CIJELI `max_days_ahead` prozor na svakom pokretanju, a n8n cron je
dnevni — `pipeline.py` je slao SVAKI dohvaćeni zapis na Claude ekstrakciju
prije provjere postoji li već u bazi (`existing` se izračunao, ali se
ignorirao). Događaj 25 dana unaprijed je tako dobivao ekstrakciju ~25×
zaredom prije vlastitog datuma početka, iako se sadržaj na izvoru nije
mijenjao — dnevni cron je taj trošak plaćao iznova svaki dan.

**Odluka:** `events.source_content_hash` (sha256 sirovih polja s izvora —
naslov, datum/vrijeme tekst, lokacija tekst, opis, slika — prije Claude
poziva). `pipeline.py` uspoređuje novoizračunati hash s pohranjenim PRIJE
poziva Claude API-ju; poklapanje = potpuno preskačanje ekstrakcije (novi
`stats["skipped_unchanged"]` brojač), bez ikakvog API poziva. Hash se
pohranjuje uz svaki insert/update, isto polje se koristi za sljedeću
usporedbu. Pauza između poziva (`EXTRACT_DELAY_SECONDS`) sad broji samo
stvarno izvedene API pozive, ne i one preskočene hashem, da razmak i dalje
ima smisla kad je većina zapisa u pojedinom runu nepromijenjena.

**Razmotrene alternative:**
- Skratiti `max_days_ahead` prozor — odbačeno, ne rješava temeljni problem
  (i unutar kraćeg prozora bi se isti zapis ponovno ekstrahirao svaki dan
  do svog datuma), samo smanjuje razmjer simptoma.
- Rjeđi cron (npr. tjedni umjesto dnevni) — odbačeno, izravno smanjuje
  koliko brzo se novi događaji pojavljuju u admin queueu, cijena je
  korisničko iskustvo umjesto stvarnog rješenja ponovljene obrade.
- Hash na razini source_url u zasebnoj tablici umjesto stupca na `events`
  — odbačeno za sad, isti ADR-020 duh ("zasebna staging tablica bi
  duplicirala shemu") — `events` red već postoji za svaki uspješno
  ekstrahiran zapis, dovoljno mjesto za fingerprint bez nove tablice.

**Poznato preostalo ograničenje (namjerno nezatvoreno ovom izmjenom):**
zapisi koje `dedup.py` prepozna kao vjerojatan duplikat DRUGOG izvora
(`skipped_duplicate`) nikad ne dobiju vlastiti `events` redak, pa nemaju
gdje pohraniti hash — ostaju bez zaštite, dobivaju Claude ekstrakciju na
svakom pokretanju dok im datum ne istekne iz vremenskog prozora. Rjeđi
slučaj od glavnog problema (zahtijeva da isti događaj postoji na dva
izvora s dovoljno različitim URL-ovima), ostavljen za budući zahvat ako se
pokaže značajnim (npr. zasebna tablica poznatih duplikatnih URL-ova).

**Posljedice:**
`supabase/migrations/0028_scraper_content_hash.sql` (čeka ručnu primjenu u
Supabase SQL Editoru, isti obrazac kao dosad). `automation/db.py` —
`find_by_source_url()` sad vraća i `source_content_hash`. Već postojeći
`try/except` oko Claude poziva (`extract.py`, isti dan, manji zahvat bez
vlastite ADR dopune) osigurava da pojedinačna API greška ne ruši cijeli
run — komplementarno ovoj izmjeni, ne preklapa se s njom.

**Dopuna (2026-08-07, isti dan) — sigurnosni strop na pozive + model
prebačen na Haiku 4.5:** `MAX_EXTRACTIONS_PER_RUN=100` u `pipeline.py` —
ako broj STVARNIH Claude poziva u jednom pokretanju dosegne strop, `run()`
prekida daljnju obradu umjesto da nastavi trošiti (zaštita od tihog
scraping buga, ne strog dnevni budžet — prag namjerno iznad legalnog
slučaja prvog runa posve novog izvora). Razmotren i **odbačen** prompt
caching za popis kategorija/lokacija u promptu — procijenjen na ~350-450
tokena, ispod Anthropicovog minimuma od 1024 tokena za cache breakpoint,
marker bi bio tiho ignoriran bez uštede pri trenutnoj veličini popisa
(ponovno razmotriti ako popis znatno naraste). Umjesto toga, live
usporedni test (10 stvarnih zapisa, `emedjimurje`, identičan prompt/shema
na oba modela) pokazao je Haiku 4.5 kao isplativiju zamjenu za Sonnet:
9/10 identičnih rezultata (datum/lokacija/pouzdanost), jedina razlika
granični slučaj kategorizacije ("Proslava Velike Gospe" — Sonnet
`manifestacije-i-feste`, Haiku `drustvo`, oba valjana sluga, ne
halucinacija), uz ~15% manje input i ~25% manje output tokena po pozivu i
bitno nižu cijenu po tokenu. `automation/extract.py` — `MODEL =
"claude-haiku-4-5-20251001"`. Korisnikova odluka nakon uvida u test.

Ostatak plana iz korisnikova zahtjeva (formalan checklist za analizu
novih izvora, dodavanje novih izvora) ostaje otvoren za sljedeće sesije.

**Dopuna (2026-08-07, isti dan) — treći izvor (prelog.hr) prihvaćen,
dva razmotrena i odbačena/odgođena, checklist prvi put primijenjen u
praksi:** korisnik predložio tri kandidata (`prelog.hr/najave`,
`evento.sh/ck`, `medjimurjepress.net/vijesti/najave/`) — analizirani prema
gore navedenom checklistu prije pisanja koda. `medjimurjepress.net`
odbačen (opći news portal, 0/17 stvarnih najava u uzorku, isti profil kao
msm.hr). `evento.sh/ck` odgođen — potvrđeno da je stvarna Međimurska
županija stranica s bogatim podacima (kategorija/geolokacija/slika već
gotovi), ali podaci se učitavaju kroz modernu React Router SPA; pravi
API (`api.evento.sh/api`) postoji i vraća stvarne zapise, no pogodeni
parametar filtriranja po županiji vratio je nepovezan događaj — stvaran
oblik zahtjeva zahtijeva zaseban zadatak s Browser pane network
inspekcijom, ne samo `curl`. `prelog.hr/najave` prihvaćen — vlastiti
"Abacus Croatia" CMS (NE `TribeEventsListAdapter` obitelj), status bedž
(Traje/Uskoro/Završeno) po zapisu, uzorak 12/12 stvarnih najava.

Novi `automation/adapters/prelog.py` (`PrelogAdapter`) — bespoke parser.
**Otkriven pravi arhitekturni detalj uživim testiranjem:** lista NIJE
kronološki sortirana po datumu događaja (mijesa Traje/Uskoro/Završeno
prema vremenu OBJAVE, ne datumu pocetka), pa se — za razliku od
`TribeEventsListAdapter`, koji se oslanja na kronoloski rastuci poredak —
rano-prekidanje paginacije oslanja na status bedž umjesto datum: prva
"Završeno" stavka označava početak arhive (uživo potvrđeno: druga
stranica sadrži ISKLJUČIVO "Završeno" zapise), dohvat se prekida ondje.
Registriran u `adapters/__init__.py` i `n8n/scraper-workflow.json` (treći
HTTP Request čvor, isti obrazac kao mnovine).

**Nalaz iz dry-run testa, stvaran upis namjerno odgođen:** svih 6
dohvaćenih prelog.hr zapisa u trenutku testa već postoji u bazi kao
ručno uneseni i objavljeni događaji (`status='published'`,
`source_content_hash=NULL` — nikad dosad dirani scraperom). Stvaran upis
bi ih odmah osvježio AI ekstrakcijom (postojeći `update_event_by_
source_url` obrazac namjerno ne mijenja `status`, ADR-020 izvorna
odluka), bez ikakvog ljudskog pregleda tog prepisivanja. Korisnikova
odluka: NE pokretati stvaran upis danas — adapter ostaje spreman,
registriran, čeka sljedeći prirodni cron ciklus kad se pojave stvarno
novi prelog.hr događaji koji nisu već ručno uneseni.

**Dopuna (2026-08-07, isti dan) — ispravak: re-scrape brisao ručne admin
izmjene poljima koje izvor ne pruža:** posljedica gornjeg stvarnog cron
pokretanja (emedjimurje+mnovine+prelog, 58 ažuriranih redaka) — korisnik
prijavio da je ručno dodana slika na jednom događaju nestala. Direktna
DB provjera: `image_url=None`, `updated_at` točno u trenutku današnjeg
mnovine runa. Uzrok: mnovine.hr adapter nikad ne daje sliku u listi
(poznato, dokumentirano od Dan 6), pa je `update_event_by_source_url()`
dobio `image_url=None` iz svježeg scrapea i njime prepisao postojeću
ručno dodanu vrijednost — funkcija je dosad štitila samo `status`/
`created_by` od prepisivanja, ne i "izvor nema ovo polje" slučaj.

**Odluka:** `automation/db.py` — `update_event_by_source_url()` sad
izbacuje SVA polja s vrijednosti `None` iz update payloada (ne samo
`status`/`created_by`) prije upisa u bazu — Postgres update bez tog
ključa jednostavno ne dira postojeću vrijednost stupca. Štiti
`image_url`/`description`/`venue_name`/`end_at` (polja koja pojedini
izvori legitimo ne pružaju) od tihog brisanja ručnog admin unosa pri
sljedećem re-scrapeu.

**Poznato preostalo ograničenje (namjerno nezatvoreno ovom izmjenom):**
zaštita pokriva samo None-vrijednosti. Ako scraper vrati NEKU (ne-None,
ali drugačiju) vrijednost za polje koje je admin ručno ispravio — npr.
pogrešnu kategoriju koju je admin ručno promijenio — re-scrape će je i
dalje prepisati AI ekstrakcijom, jer trenutni model nema način razlikovati
"vrijednost koju je postavio scraper" od "vrijednost koju je ručno
ispravio čovjek". Rješavanje bi zahtijevalo eksplicitno praćenje
"ručno uređeno" stanja (npr. novi stupac ili provjera je li zadnja
izmjena došla iz admin akcije vs. scrapera) — veći zahvat, izvan opsega
ovog hitnog popravka, ostaje otvoreno za buduću sesiju.

**Dopuna (2026-08-08) — zatvoreno: praćenje polja koja je admin ručno
uredio.** Korisnikov eksplicitan zahtjev da se gornje ograničenje riješi
prije kraja sesije, točno smjerom koji je gornji odlomak već predložio
("novi stupac ili provjera je li zadnja izmjena došla iz admin akcije vs.
scrapera").

**Odluka:** novi `events.admin_edited_fields text[]` stupac (0032
migracija) — bilježi TOČNO koja polja je admin ručno promijenio, ne cijeli
redak. `applyEventFormUpdate` (`src/lib/admin-events.ts`, dijele je i
`/uredi` i alat za spajanje duplikata — oba admin write-puta pokrivena
jednim mjestom) prije upisa dohvaća trenutne vrijednosti retka za
scraper-dodirljiv skup polja (`title`, `description`, `category_id`,
`location_id`, `venue_name`, `start_at`, `end_at`, `image_url`),
uspoređuje ih sa submitanim vrijednostima, i uniju stvarno promijenjenih
polja dodaje (nikad ne uklanja) u `admin_edited_fields`. `automation/db.py`
`update_event_by_source_url()` prima taj popis (`find_by_source_url()`
proširen da ga vrati bez dodatnog upita) i preskače upravo ta polja pri
re-scrapeu — bez obzira daje li scraper `None` ili stvarnu, drugačiju
vrijednost. Zaštićen skup polja je namjerno ograničen na ono što scraper
uopće ikad piše (`source_url`/`source_name`/`source_content_hash` su
scraperovo vlastito knjigovodstvo, ne admin-uredljiv sadržaj; `organizer_*`/
pametni filteri/`is_admin_featured`/`sponsored_until`/arhiv-polja scraper
nikad ne dira, pa nemaju smisla u ovom popisu).

**Razmotrene alternative:**
- Redis/eksterni cache za "zadnja poznata scraper vrijednost" po polju,
  usporedba pri svakom re-scrapeu — odbačeno, ista logika kao ADR-022
  (izbjegavanje nove infrastrukture bez dokazane potrebe); obična kolona
  na već postojećem retku je dovoljna i jednostavnija.
- Automatsko "otključavanje" polja ako scraper N puta zaredom vrati istu
  vrijednost kao admin — odbačeno kao prerano/prekompleksno za sad (ADR-006
  duh); jednom zaključano polje ostaje zaključano dok ga admin ručno ne
  promijeni natrag kroz formu (što bi ga zadržalo zaključanim, ne
  otključalo — nema UI-a za eksplicitno otključavanje, poznato ograničenje
  ostavljeno za buduću sesiju ako se pokaže potrebnim).

**Posljedice:** `supabase/migrations/0032_admin_edited_fields_protection.sql`
čeka ručno lijepljenje u Supabase Dashboard SQL Editoru (isti obrazac kao
dosad). Nema RLS/grant izmjena — stupac nije izložen `anon` upitima (samo
service-role Python i authenticated admin TS put ga dotiču, oba već imaju
pun pristup).

**Dva bug-a otkrivena i odmah ispravljena UŽIVO testiranjem** (ne
hipotetski — oba su se stvarno dogodila na prvom testu protiv pravih
podataka, ne samo teorijski rizik):
1. Prvotna usporedba `start_at`/`end_at` bila je doslovna string-jednakost
   ISO vrijednosti — retci upisani izvan ovog TS puta (Python scraper, CSV
   uvoz) zapisuju isti trenutak u drugačijem ISO zapisu (npr. `+00:00`
   umjesto `.000Z`), pa bi svako admin spremanje LAŽNO zaključalo datume
   za gotovo svaki scraped događaj u bazi. Popravljeno usporedbom po
   `Date.getTime()` umjesto po stringu.
2. I nakon toga, isti test je otkrio drugi sloj istog problema: `datetime-
   local` polje ima samo minutnu preciznost, pa bi redak upisan sa
   sekundama (potvrđeno uživo da se stvarno događa, ne samo teoretski)
   nužno "izgubio" te sekunde pri round-tripu kroz formu i lažno se
   prijavio kao promijenjen. Popravljeno zaokruživanjem obje strane
   usporedbe na minutu prije usporedbe.

Oba popravka su u `src/lib/admin-events.ts` (`applyEventFormUpdate`).
Provjereno uživo na tri stvarna događaja (dva netaknuta redom potvrdila
prazan `admin_edited_fields` nakon spremanja bez izmjena, jedan s ručno
izmijenjenim opisom ispravno prijavio samo `["description"]`) — bez ovog
drugog kruga popravaka, zaštita bi u praksi lažno zaključala datume kod
većine postojećih scraped događaja već pri prvom admin spremanju bilo
kojeg polja.

**Dopuna (2026-12-21) — izvor medjimurski.hr prihvaćen; film-filtar na mnovine; ostali kandidati odbačeni:**
- **`medjimurski.hr/najave-dogadanja/` prihvaćen** (vlastita tema, `article.mn-card`; datum samo tekst, 15 zapisa bez paginacije; zapisi su članci o programima). Zaseban adapter (`adapters/medjimurski.py`), ne tribe-events. Alternativa (izvor odbaciti jer 3 od 13 zapisa ima neizvjesnu ekstrakciju) odbačena — 5 novih događaja u prvom runu; prompt `extract.py` namjerno nije mijenjan jer utječe na sve izvore.
- **Status "U tijeku" ostaje u prozoru** (višednevni Advent), za razliku od `TribeEventsListAdapter` koji preskače već započete. Pogrešne godine na izvoru (2028., 2206.) namjerno se ne ispravljaju — izlaze izvan prozora 30 dana.
- **Filmske projekcije na mnovine.hr** (korisnikova odluka, 2026-11-17 CZK, 2026-12-21 sve) preskaču se u adapteru po prefiksu `film-` u slugu URL-a (35/35 na kolovoškom izvozu, bez lažnih pogodaka). Alternative: filtar po ključnim riječima u naslovu (krhko), Claudeova klasifikacija (trošak po zapisu) — odbačeno. Filtar nije na emedjimurje/ostalim izvorima (korisnik izričito).
- **Odbačeni/blokirani kandidati:** `sjever.hr` (izvještaji o održanim događajima, nema datuma događaja), `regionalni.com` (opća kategorija vijesti), `medjimurjepress.net` (ne odgovara, `robots.txt` zabranjuje AI crawlere). Status svih izvora: `automation/IZVORI.md`.

## ADR-021: Automatsko brisanje isteklih događaja — pg_cron u Supabaseu

**Datum:** 2026-08-03
**Status:** Prihvaćeno

**Kontekst:**
S automatiziranim prikupljanjem (Faza 6-7, ADR-020) baza događaja raste
brže nego dosad — istekli/prošli događaji se dosad nisu čistili, ostajali
bi trajno. Korisnik traži automatsko brisanje događaja 3 dana nakon
efektivnog završetka, uz proširenje naslovnice s 10 na 20 dana unaprijed
(potonje samostalna, nearhitekturna izmjena — `weekRangeInZagreb()` u
`src/lib/events.ts`, ne treba zaseban ADR).

**Odluka:**
- **pg_cron u Supabaseu**, ne n8n. Dnevno brisanje treba raditi pouzdano
  bez obzira je li korisnikovo računalo/Docker Desktop upaljeno — n8n
  self-hosted setup (ADR-020 Korak 5) izričito NEMA always-on garanciju
  (dokumentiran kompromis), dok Postgres/Supabase rade 24/7 neovisno.
  Korisnikov izravan izbor kad su mu ponuđene obje opcije.
- `supabase/migrations/0026_delete_expired_events_cron.sql` — `pg_cron`
  extension (`create extension if not exists pg_cron`), SQL funkcija
  `delete_expired_events()` (`delete from events where coalesce(end_at,
  start_at) < now() - interval '3 days'`), zakazana preko
  `cron.schedule('delete-expired-events', '0 3 * * *', ...)` (03:00 UTC
  dnevno, izvan prometnih sati).
- **`coalesce(end_at, start_at)`** kao "efektivni završetak" — `end_at` je
  nullable (nije obavezno polje ni u admin formi ni u CSV uvozu), pa
  jednodnevni događaj bez eksplicitnog kraja mora imati fallback, inače bi
  se nikad ne brisao.
- **Primjenjuje se na SVE statuse** (published/pending_review/draft/
  rejected), ne samo objavljene — korisnikova izričita formulacija ("svi
  događaji koji su istekli, prošli i završili"), čisti i staro
  pending_review/rejected smeće koje bi inače trajno ostajalo u admin
  queueu.
- **Bez SECURITY DEFINER** na `delete_expired_events()` — za razliku od
  triggera koji moraju bypass-ati RLS za manje-privilegiranog pozivatelja
  (anon/authenticated, vidi ADR-018), pg_cron job izvršava se s
  privilegijama role koja ga je zakazala (postgres/service, SQL Editor) —
  već ima pun pristup, nema potrebe za eskalacijom.

**Razmotrene alternative:**
- n8n workflow (isti sustav kao scraper, novi Cron čvor koji poziva
  `automation` servis) — odbačeno, korisnik upravo isključio automatski
  dnevni scraper trigger jer želi manje ovisnosti o računalu biti upaljeno
  za taj zadatak; brisanje isteklih događaja nema tu istu potrebu za
  ručnom kontrolom pa nema razloga vezati ga uz isti manje-pouzdan sustav.
- Next.js API route + Vercel Cron — odbačeno, uvodi treći mehanizam
  zakazivanja (uz pg_cron i n8n) bez konkretne prednosti za ovaj slučaj;
  portal je već hostan na Vercelu ali logika brisanja ne treba
  aplikacijski sloj, čisti SQL je dovoljan i jednostavniji (ADR-006 duh).

**Posljedice:**
Migracija čeka ručno lijepljenje u Supabase Dashboard SQL Editoru (isti
obrazac kao sve dosadašnje DDL migracije, ADR-010 pouka) — ako
`create extension pg_cron` ondje ne uspije, korisnik prvo ručno uključuje
extension (Database → Extensions → pg_cron) pa ponovno pokreće migraciju.
**Poznato ograničenje:** brisanje događaja preko `event_images`
`on delete cascade` (0021) uklanja retke iz baze, ali NE briše pripadajuće
datoteke iz `event-images` Storage bucketa (to radi samo TypeScript
`deleteEventImageIfOrphaned`/`deleteEventGalleryImages`, ne poziva se iz
SQL-a) — Storage datoteke isteklih događaja postaju osirotjele, sporo
gomilanje neiskorištenog prostora, ne funkcionalni bug. Prihvaćeno za
sada (ADR-006 duh — čekati stvaran problem prije rješavanja), moguće
buduće proširenje ako se pokaže potrebnim.

**Dopuna (2026-08-03, isti dan) — jednokratno čišćenje + otkriven dublji bug (višednevni događaji):**
Nakon primjene migracije korisnik je uočio da admin queue i dalje prikazuje
"starije" događaje. Uzivo dijagnosticirano: 6 događaja (svi iz pilot
emedjimurje scrapea, PRIJE 30-dnevnog filtera dodanog kasnije u sesiji)
imalo je `start_at` u prošlosti ali `end_at` daleko u budućnosti (npr.
izložba start 12. lipnja, end 30. kolovoza) — dugotrajni "stalni" unosi,
NE zadovoljavaju kriterij `coalesce(end_at, start_at) < now() - 3 dana` (i
ne bi trebali, `end_at` im je i dalje budući). Korisnikova odluka: pravilo
za automatski cron ostaje nepromijenjeno (temeljeno na `end_at`), tih 6
redaka jednokratno ručno obrisano (service-role skripta, `start_at < now()`
kao kriterij za ONAJ specifičan cleanup — svi imali vanjski `image_url`,
bez Storage orphan rizika).

Pritom je korisnik identificirao **stvaran, dublji propust** koji je i
UZROKOVAO da su ti događaji uopće djelovali "zaglavljeno": `events_on_date`
(0002) i `events_in_range` (0003) su OD POČETKA (Faza 4) filtrirali
isključivo po `start_at` unutar dana/raspona, potpuno ignorirajući `end_at`
— višednevni događaj bi se prikazao SAMO na dan početka, potom "nestao" iz
`/`, `/danas`, `/sutra`, `/vikend` iako je i dalje trajao. Ovo nije bio
scraper-specifičan bug (ručno uneseni višednevni događaj imao bi isti
problem) — samo je scraping (koji redovito unosi festivale/izložbe s
tjednima trajanja) prvi put učinio problem vidljivim u praksi.

**Popravak:** `supabase/migrations/0027_multiday_events_range_overlap.sql`
— obje funkcije promijenjene s "start_at pada u prozor" na "događaj se
PREKLAPA s prozorom" (`start_at <= kraj_prozora AND coalesce(end_at,
start_at) >= početak_prozora`). `src/components/RangeView.tsx` —
`groupByDay()` sad prima `rangeStart`/`rangeEnd` i za višednevni događaj
generira ulaz pod SVAKIM danom unutar [max(start_dan, rangeStart),
min(end_dan, rangeEnd)], ne samo pod danom početka — isti event ID se
ponavlja u više dnevnih sekcija (React key unique po sekciji/`<ul>`, ne
globalno, nema collision). `DayView.tsx` (`/danas`, `/sutra`) ne treba
izmjenu koda — samo flat lista za jedan dan, popravak `events_on_date`
funkcije je dovoljan. Dokazano ispravno matematički (ne samo testirano):
budući da SQL uvijek vraća samo događaje koji se STVARNO preklapaju s
prozorom, `firstDay <= lastDay` je zajamčeno u app-layer petlji (nema
praznog raspona), a Map insertion order ostaje kronološki jer je
`clamp(start_dan, rangeStart)` monotona funkcija sortiranog `start_at`
niza iz SQL-a.

**Posljedice:**
`tsc --noEmit`/`eslint` prolaze čisto. Migracija `0027` čeka ručno
lijepljenje u Supabase SQL Editoru prije nego se popravak stvarno vidi na
javnim stranicama — `events_on_date`/`events_in_range` definicije se
mijenjaju za sve buduće pozive čim se primijeni, bez potrebe za dodatnim
app deployom. Manja poznata UX nijansa (namjerno nezatvorena): `EventRow`
prikazuje ORIGINALNI `start_at` (vrijeme početka) na kartici bez obzira
pod kojim danom je grupirana — višednevni događaj prikazan npr. pod "8.
kolovoza" i dalje ispisuje "26. srpnja, 10:00" kao vrijeme, bez "još
traje"/"nastavlja se" oznake. Prihvatljivo za sada (ADR-006 duh), moguće
buduće poboljšanje ako se pokaže zbunjujućim u praksi.

**Dopuna (2026-08-07) — ispravak: 0027 je DROP+CREATE-om tiho izbrisao
10 nepovezanih stupaca (broj pregleda, "U trendu", pametni filtri):**
korisnik prijavio da su broj klikova i "U trendu"/"Najpopularnije" oznake
nestali s prikaza događaja. Uzrok: 0027 je (ispravno, radi promjene
where-klauzule) morao DROP+CREATE `events_on_date`/`events_in_range`, ali
je pritom PREPISAO cijeli `RETURNS TABLE` popis stupaca umjesto da samo
doda where-izmjenu — izgubljeni su `is_free`/`is_family_friendly`/
`is_dog_friendly`/`is_solo_friendly`/`is_romantic`/`is_hidden_gem`/`pace`/
`popularity_score`/`is_trending`/`view_count` (akumulirani kroz 0007→
0008→0010→0011→0013, zadnja potpuna verzija bila 0017). Posljedica šira
od prijavljenog: `src/lib/events.ts` `computePopularityBadges()` filtrira
sve događaje bez `popularity_score` (tiho prazno), `EventRow.tsx`
prikazuje broj pregleda samo kad je `view_count` broj (tiho skriveno) —
ALI i pametni filtri (Besplatno/Obitelj/itd., `filterEventsBySmartTags`)
su tiho slomljeni na isti način, neprijavljeno (undefined boolean se
tretira kao "ne zadovoljava filtar", filtar bi vratio 0 rezultata).
Isti obrazac buga kao 0025 ("fix_sponsored_until_grant_regression") —
DROP+CREATE na funkciji/gepolitici je rizičan upravo zato što PREPISUJE
cijelu definiciju, ne samo namjeravanu izmjenu; lako je nehotice izostaviti
nešto što je akumulirano kroz više prijašnjih migracija.

**Popravak:** `supabase/migrations/0029_restore_event_functions_missing_
columns.sql` — DROP+CREATE ponovljen s punim popisom stupaca (identičan
0013) UZ zadržanu 0027 where-klauzulu (preklapanje). Nema izmjene TS koda
— `EventListItem` tip i sva mjesta koja čitaju ta polja već su ispravno
postojala, samo je SQL izlaz bio nepotpun. **Poznato preostalo
ograničenje:** ovakva tiha regresija (DROP+CREATE izgubi akumulirane
stupce) ostaje strukturan rizik za svaku BUDUĆU izmjenu ovih funkcija —
razmotriti ubuduće `\d+ events_on_date` (ili ekvivalentnu provjeru
stvarne sheme u produkciji) prije pisanja DROP+CREATE migracije, ne
oslanjati se na repo povijest kao izvor istine (ADR-010 pouka, ista kao
za return-type grešku).

---

## ADR-022: Arhiviranje (ne brisanje) isteklih događaja + pg_cron cache brojača umjesto Redisa

**Datum:** 2026-08-08
**Status:** Prihvaćeno

**Kontekst:**
Korisnikov zahtjev (SEO optimizacija): `delete_expired_events()` (ADR-021,
0026) trajno briše svaki događaj 3 dana nakon efektivnog završetka — svaki
takav URL koji je Google već indeksirao počinje vraćati 404, što s
vremenom šteti SEO autoritetu portala. Paralelno, korisnik je tražio
batch-anje brojača pregleda (Redis ili in-memory cache) jer trenutni
brojač navodno radi izravan `UPDATE` po pregledu.

**Odluka:**
- **Soft delete + data stripping** umjesto trajnog brisanja: novi stupci
  `is_archived`/`archived_at` na `events`. `archive_expired_events()`
  (zamjenjuje `delete_expired_events()`, isti pg_cron raspored 03:00 UTC)
  umjesto `DELETE` radi `UPDATE` koji briše teška/osobna polja
  (`description`, `image_url`, `organizer_*`, `source_url`,
  `submitter_*`, `sponsored_until`) i zadržava `title`/`slug`/`start_at`/
  `end_at`/`category_id`/`location_id`/`venue_name` (minimalni SEO skup +
  potrebni za preporuku sličnih aktivnih događaja). Stranica
  `/dogadjaji/[slug]` vraća 200 OK s fiksnom obavijesti umjesto 404.
- **Bez Event JSON-LD na arhiviranoj stranici** — `eventStatus:
  "EventCompleted"` (korisnikov izvorni prijedlog) ne postoji u Schema.org
  vokabularu (enum ima samo Scheduled/Cancelled/Postponed/Rescheduled/
  MovedOnline, sve za buduće/tekuće događaje); Google-ove smjernice
  preporučuju uklanjanje Event markupa za završene događaje, ne izmišljanje
  statusa. Odlučeno nakon eksplicitnog razjašnjenja s korisnikom
  (AskUserQuestion) — aktivni događaji zadržavaju postojeći JSON-LD
  nepromijenjen.
- **Cache stupci na `events` + pg_cron batch (ne Redis)** za brojač
  pregleda/trending/popularnost: `view_count_cached`/
  `popularity_score_cached`/`is_trending_cached`, osvježavani svakih 15
  min preko nove `refresh_event_stats()` (isti pg_cron obrazac kao
  arhiviranje). `events_on_date`/`events_in_range` sad čitaju te stupce
  umjesto da uživo pozivaju `event_popularity_score`/`event_is_trending`/
  `event_view_count` (0010/0011/0013) po retku na svakom učitavanju liste
  — to je bio stvaran bottleneck, ne sam upis pregleda (koji je već
  jeftin append-only `INSERT` u `event_interactions`, ne `UPDATE` kako je
  korisnik pretpostavio). Arhivirani događaji su isključeni iz batch
  osvježavanja (brojač ostaje zamrznut na zadnjem snimku prije arhiviranja)
  i iz RLS-a za upis (`event_interactions_public_insert` politika sad
  provjerava `not is_archived`).

**Razmotrene alternative:**
- Redis/Upstash za brojač pregleda — odbačeno nakon objašnjenja
  korisniku: projekt je Redis već jednom eksplicitno odbio za vrlo sličan
  problem (ADR-018, rate limiting), a in-memory cache u aplikacijskom
  sloju ne radi pouzdano na Vercel serverless instancama (nema dijeljene
  memorije između instanci/cold startova). pg_cron + cache stupci postižu
  isti "batch update svakih 10-15 min" cilj bez nove infrastrukture,
  ponovnom upotrebom obrasca koji već postoji i radi u ovom repou (0026).
- `eventStatus: "EventCompleted"` doslovno kako je korisnik tražio —
  odbačeno, nevažeći Schema.org zapis (rizik od upozorenja u Google
  Search Consoleu umjesto koristi).
- Zadržati `EventScheduled` na arhiviranoj stranici — odbačeno, tehnički
  netočno (događaj više nije zakazan) i može zavarati Google da i dalje
  tretira stranicu kao nadolazeći događaj.

**Posljedice:**
`supabase/migrations/0030_event_archival_and_stats_cache.sql` — jedna
migracija (arhiviranje i cache brojača su međusobno ovisni: arhiviranje
upisuje zadnji snimak brojača prije zamrzavanja). **Otkriven i odmah
ispravljen propust uživo** (isti obrazac kao ADR-016 "Ispravak"
zamka/0015/0024/0025): `events` tablica nema table-level SELECT za `anon`,
samo column-level — 0030 je dodao 5 novih stupaca bez odgovarajućeg
granta, što je srušilo SVE javne rute ("permission denied for table
events") dok grant nije dodan zasebnom migracijom
(`0031_grant_archival_stats_columns.sql`). **Poznato ograničenje**
(nasljeđeno iz ADR-021): Storage datoteke arhiviranih događaja ostaju
osirotjele (plpgsql ne može pozvati Storage API) — isti prihvaćen
kompromis kao dosad. Baza `events` sad samo raste (arhivirani retci se
nikad ne brišu) — namjeran tradeoff, to je cijela poanta (zadržati
indeksirane URL-ove zauvijek); Postgres podnosi milijune malih redaka bez
problema, nije razlog za brigu na ovoj veličini portala.

## ADR-023: Interni brojač pregleda/posjetitelja bez kolačića — dnevno-rotirajući hash umjesto Google Analytics/consent bannera

**Datum:** 2026-08-10
**Status:** Prihvaćeno

**Kontekst:**
Korisnikov zahtjev: uvid u promet portala (broj pregleda stranica i broj
posjetitelja) uživo u `/admin`, uz izričit zahtjev da se izbjegne cookie
consent popup i da se ne prekrši regulativa (GDPR/ePrivacy). Postojeći
`event_interactions` (ADR-014) već dokazuje da je "bez identifikacije"
pristup dovoljan za brojanje PREGLEDA — problem je kako dodati i broj
JEDINSTVENIH POSJETITELJA (deduplikacija ponovljenih pregleda iste osobe)
a da se ništa ne sprema na klijentu (što bi aktiviralo ePrivacy zahtjev
za pristankom na "pristup terminalnoj opremi korisnika").

**Odluka:**
- Nova, odvojena tablica `page_views` (site-wide, ne po eventu) —
  `path`, `visitor_hash`, `created_at`, isti append-only/RLS-public-insert
  obrazac kao `event_interactions`.
- `visitor_hash` = `sha256(dailySalt:ip:userAgent)`, gdje je `dailySalt =
  sha256(VISITOR_HASH_SECRET:danas-u-Zagrebu)`. Izračun je isključivo
  server-side (Server Action), IP/User-Agent se NIKAD ne spremaju sirovi
  — samo izvedeni hash. Sol se mijenja svaki dan (Europe/Zagreb ponoć),
  pa se isti posjetitelj ne može povezati kroz dane niti unatrag
  identificirati (jednosmjeran hash, tajna sol nikad ne napušta server).
- Ništa se ne sprema na klijentu (nema kolačića/localStoragea za ovu
  svrhu) — ePrivacy okidač ("pristup/spremanje na terminalnoj opremi
  korisnika", čl. 5(3) ePrivacy direktive, razlog zašto GA/Meta Pixel i
  sl. trebaju consent banner) time uopće ne nastupa. Isti princip kao
  cookieless analytics alati (Plausible, Fathom, CNIL-ova iznimka za
  privacy-friendly analitiku) koji zbog toga javno tvrde da im ne treba
  banner.
- Admin panel dobiva auto-osvježavajući prikaz (poll svakih 5s preko
  Server Actiona), NE websocket/Supabase Realtime "trenutno aktivnih"
  brojač — korisnikov odabir (jednostavnije, dosljedno ostatku projekta
  koji nema real-time infrastrukturu, ADR-018/ADR-022 duh "bez nove
  infrastrukture dok stvarno ne zatreba").

**Razmotrene alternative:**
- Google Analytics / bilo koji vanjski analytics skript — odbačeno,
  zahtijeva cookie consent banner (treća strana, cross-site tracking),
  točno ono što korisnik želi izbjeći.
- Kolačić s trajnim anonimnim ID-em (uobičajen "first-party analytics"
  pristup) — odbačeno, i dalje je "pristup terminalnoj opremi korisnika"
  pod ePrivacy direktivom pa bi tehnički trebao consent (iako blaži od
  GA); dnevno-rotirajući server-side hash postiže isti cilj (dedup
  posjetitelja) bez ikakvog klijentskog spremanja.
- IP adresa spremljena sirova radi analize — odbačeno, nepotrebno veći
  privatnosni rizik (IP je osobni podatak pod GDPR-om) za istu funkciju;
  jednosmjeran dnevni hash je dovoljan i sigurniji.
- Supabase Realtime pretplata za "uživo" prikaz — odbačeno za sad
  (korisnikov odabir kroz AskUserQuestion), poll je jednostavniji i
  dovoljan za admin dashboard use-case; ostaje otvorena opcija za budući
  zahtjev.

**Posljedice:**
`supabase/migrations/0035_page_views.sql`. Novi obavezan env secret
`VISITOR_HASH_SECRET` (dodan u `.env.example`, mora se postaviti u
`.env.local` i Vercel Environment Variables — bez njega hash i dalje
radi, ali predvidljivo/nesigurno jer bi `undefined` bio dio inputa).
**Napomena, ne pravni savjet**: ovo je inženjerska procjena po uzoru na
priznatu praksu cookieless analytics alata, ne formalna pravna potvrda
usklađenosti — preporuka za korisnika je kratka provjera sa stvarnim
pravnim savjetnikom ako se ova metrika koristi u ikakvom službenom/
regulatornom kontekstu. "Posjetitelj" je jedinstven UNUTAR jednog dana,
ne stvaran "unique visitor" kroz vrijeme (isti čovjek sutra broji se kao
nova posjeta) — namjeran tradeoff za privatnost, ne bug.

---
_Format za nove zapise:_
```
## ADR-00X: [naslov odluke]
**Datum:**
**Status:** Prihvaćeno / Odbačeno / Zamijenjeno ADR-00Y
**Kontekst:**
**Odluka:**
**Razmotrene alternative:**
**Posljedice:**
```
