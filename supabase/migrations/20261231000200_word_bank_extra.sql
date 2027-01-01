-- Details the pages do not show, such as notes, word roots and sources.
-- Kept so that nothing from the old Word Bank is lost.
alter table public.words add column extra jsonb not null default '{}';
alter table public.weekly_sets add column extra jsonb not null default '{}';
alter table public.challenges add column extra jsonb not null default '{}';
