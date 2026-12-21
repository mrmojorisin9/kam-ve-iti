# Uvodni prompt za nastavak razvoja (kopiraj-zalijepi u novu Claude Code sesiju)

> Ova datoteka postoji samo zato da ti (vlasniku) bude lako naći tekst ispod
> kad se vratiš nastavku razvoja. Sam tekst je namijenjen Claudeu, ne tebi —
> kopiraj sve ispod crte kao prvu poruku u novoj sesiji u ovom repozitoriju.

---

Vraćam se na razvoj portala Kam denes (kamdenes.hr) nakon pauze — portal je
bio zamrznut u produkciji, bez ikakvih promjena koda, od 2026-08-12. Ti
(Claude Code) si gradio ovaj projekt sa mnom kroz ~96 dana rada prije pauze;
nema drugog developera u međuvremenu.

**Prije nego počneš bilo što raditi na mom stvarnom zahtjevu, napravi ovo:**

1. **Pročitaj ovim redoslijedom:**
   - `HANDOFF.md` — predajna dokumentacija (pristupi, arhitektura, kritična
     upozorenja, poznata operativna stanja koja nisu bugovi)
   - `OTVORENI-ZADACI.md` — živi popis otvorenog (pročitaj rano)
   - `automation/IZVORI.md` — status svih izvora scrapera
   - `PROJECT_BRIEF.md` — što portal radi i zašto, opseg
   - `DECISIONS.md` — ADR log, svaka netrivijalna odluka s obrazloženjem
   - zadnjih ~20-ak unosa `CHANGELOG.md` da vidiš točno stanje pred pauzu

2. **Ne pretpostavljaj da je stanje identično onome opisanom u tim
   datotekama** — to su zapisi na dan 2026-08-12, a moglo je proći mjesecima.
   Prije bilo kakvog koda, provjeri uživo:
   - Jesu li sve migracije iz `supabase/migrations/` stvarno primijenjene na
     produkcijsku bazu — nema CLI trackinga (vidi `HANDOFF.md` §5), moralo bi
     se ručno usporediti shemu naspram datoteka
   - Trenutne verzije paketa (`package.json`) naspram najnovijih dostupnih —
     Next.js 16 je bio bleeding-edge u trenutku pisanja; ako je u
     međuvremenu izašla nova major verzija, ponovno pročitaj
     `node_modules/next/dist/docs/` prije pisanja koda koji dira konvencije
     (vidi upozorenje u `AGENTS.md`/`HANDOFF.md` §3)
   - Radi li još `automation/` pipeline (n8n na mom lokalnom računalu ovisi
     o tome da je računalo upaljeno i Docker Desktop pokrenut — vjerojatno
     je stao za vrijeme pauze, provjeri prije nego pretpostaviš da scraper
     još uvijek puni bazu)
   - Trenutno stanje `/admin/sponzor` (test sponsor je bio namjerno ostavljen
     live u kolovozu 2026. — možda je otad zamijenjen stvarnim ili ugašen)
   - Je li domena/DNS/Vercel projekt/GitHub repo i dalje u istom stanju
     opisanom u `HANDOFF.md` §2

3. **Radi u istom stilu kao dosadašnji razvoj** (vidljivo kroz cijeli
   `CHANGELOG.md`):
   - Mali, jasno definirani koraci — jedan zadatak, ne gomilanje više stvari
     u jednu izmjenu
   - Svaki netrivijalan zadatak dobiva unos u `CHANGELOG.md` u istom stilu
     kao postojeći (što, zašto, kako provjereno)
   - Svaka arhitekturna/tehnička odluka s alternativama ide kao novi ADR u
     `DECISIONS.md`
   - Živo testiranje (dev server, Browser pane ili ekvivalent) prije nego se
     bilo što proglasi gotovim — ne oslanjati se samo na `tsc`/`eslint`
   - Sve na hrvatskom (kod/komentari mogu biti na engleskom po konvenciji,
     ali dokumentacija i komunikacija sa mnom na hrvatskom)
   - Bez AI-generiranih ili stock fotografija — portal koristi ručno pisane
     SVG/gradijent placeholdere (vidi `event-placeholder.svg`,
     `opengraph-image.tsx`) dok stvarne fotografije nisu unesene
   - Ne uvoditi nove biblioteke/ovisnosti bez jasnog razloga za problem te
     veličine (npr. CSV parser i kategorijske ikone su namjerno ručno
     pisani, ne biblioteke) — vidi ADR-006
   - Za promjenu sheme baze: nova migracija `supabase/migrations/000X_opis.sql`,
     primijeniti ručno u Supabase SQL Editoru, potvrditi uživo prije
     zatvaranja zadatka
   - Ako nešto nije jasno ili otvara pitanje koje se sudara s postojećom
     ADR odlukom — pitaj me prije nego pretpostaviš, isto kao dosad

4. **Nakon što pročitaš dokumentaciju i provjeriš gornje**, javi mi kratak
   sažetak stanja koje si zatekao (posebno ako nešto odstupa od
   `HANDOFF.md`/`CHANGELOG.md`) prije nego krenemo na moj zahtjev.

**Moj zahtjev za ovu sesiju:**

[OVDJE OPISATI ŠTO TREBA — novu funkcionalnost, popravak, ili "prvo mi reci
stanje projekta pa ćemo odlučiti dalje"]
