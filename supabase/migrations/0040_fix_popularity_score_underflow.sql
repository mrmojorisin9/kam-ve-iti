-- Kam denes — popravak "value out of range: underflow" u event_popularity_score.
--
-- Uzrok (pg_cron job_run_details, 2026-12-21): pg_cron posao
-- "archive-expired-events" pada svake noći od 2026-10-11 jer
-- event_popularity_score() računa power(0.5, <dana od početka događaja>), a
-- za događaje s jako starim start_at (3 događaja iz 2016., ~3700 dana)
-- rezultat je manji od najmanjeg float8 (~1e-308 → 0) pa PostgreSQL baca
-- underflow grešku. Jedan takav redak ruši cijeli UPDATE u
-- archive_expired_events() (jedna transakcija), pa nijedan istekli događaj
-- nije arhiviran. Isto vrijedi za refresh_event_stats() (pg_cron svakih 15
-- min), koji također poziva ovu funkciju nad svim ne-arhiviranim događajima.
--
-- Popravak: eksponent se ograničava na 1000 (0.5^1000 ≈ 9e-302, još unutar
-- raspona float8, a praktički nula). Rezultat za sve realne događaje je
-- nepromijenjen. Isto ograničenje i za faktor pregleda (starost pregleda).
--
-- CREATE OR REPLACE (potpis i return type isti, privilegije ostaju);
-- ostatak tijela identičan 0017 (provjera status = 'published').

create or replace function event_popularity_score(p_event_id uuid, p_start_at timestamptz)
returns double precision
language sql
stable
security definer
set search_path = public
as $$
  select
    case
      when exists (
        select 1 from events e where e.id = p_event_id and e.status = 'published'
      )
      then
        coalesce(
          (
            select sum(
              power(
                0.5::float8,
                least(extract(epoch from (now() - ei.created_at)) / 86400.0 / 7.0, 1000.0)
              )
            )
            from event_interactions ei
            where ei.event_id = p_event_id
              and ei.interaction_type = 'view'
          ),
          0
        )
        *
        power(
          0.5::float8,
          least(
            abs(extract(epoch from (p_start_at - now())) / 86400.0)
              / (case when p_start_at >= now() then 3.0 else 1.0 end),
            1000.0
          )
        )
      else 0
    end;
$$;
