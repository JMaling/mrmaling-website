-- Classes and the Word Bank. Every row belongs to one teacher.

create table public.courses (
  teacher_id uuid not null default auth.uid() references public.teachers (id) on delete cascade,
  grade smallint not null check (grade between 0 and 12),
  name text not null check (name <> ''),
  primary key (teacher_id, grade)
);

create table public.words (
  teacher_id uuid not null default auth.uid() references public.teachers (id) on delete cascade,
  slug text not null check (slug ~ '^[a-z0-9]+(-[a-z0-9]+)*$'),
  word text not null check (word <> ''),
  pos text not null default '',
  mine text not null default '',        -- the teacher's own definition, used first
  mw text not null default '',          -- Merriam-Webster Intermediate
  mw_sense text not null default '',
  units text[] not null default '{}',
  grades smallint[] not null default '{}',
  taught jsonb not null default '{}',   -- {"7": "2026-11-16"}: Monday of the week taught, by grade
  added_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  primary key (teacher_id, slug)
);

create table public.weekly_sets (
  teacher_id uuid not null default auth.uid() references public.teachers (id) on delete cascade,
  grade smallint not null,
  week_of date not null check (extract(isodow from week_of) = 1),
  unit text not null default '',
  -- Copies, so a saved set keeps the wording students saw.
  words jsonb not null default '[]',
  questions jsonb not null default '[]',
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  primary key (teacher_id, grade, week_of)
);

create table public.challenges (
  teacher_id uuid not null default auth.uid() references public.teachers (id) on delete cascade,
  id text not null default gen_random_uuid()::text,
  type text not null default 'imagine' check (type in ('imagine', 'fits', 'name', 'synant', 'odd')),
  frame text not null default '' check (frame in ('', 'life', 'fiction')),
  grade smallint,
  unit text not null default '',
  words text[] not null default '{}',   -- word slugs
  prompt text not null default '',
  choices text[] not null default '{}',
  answer text not null default '',
  explanation text not null default '',
  model text not null default '',
  include text not null default '',
  note text not null default '',
  status text not null default 'draft' check (status in ('draft', 'vetted', 'rejected')),
  last_used date,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  primary key (teacher_id, id)
);

create function private.touch() returns trigger language plpgsql set search_path = '' as $$
begin new.updated_at := now(); return new; end $$;
create trigger touch before update on public.words for each row execute function private.touch();
create trigger touch before update on public.weekly_sets for each row execute function private.touch();
create trigger touch before update on public.challenges for each row execute function private.touch();

do $$
declare t text;
begin
  foreach t in array array['courses', 'words', 'weekly_sets', 'challenges'] loop
    execute format('alter table public.%I enable row level security', t);
    execute format('revoke all on public.%I from anon, authenticated', t);
    execute format('grant select, insert, update, delete on public.%I to authenticated', t);
    execute format('create policy "read own and colleagues" on public.%I for select to authenticated
                    using (teacher_id in (select private.visible_teachers()))', t);
    execute format('create policy "add own" on public.%I for insert to authenticated
                    with check (teacher_id = (select private.approved_id()))', t);
    execute format('create policy "change own" on public.%I for update to authenticated
                    using (teacher_id = (select private.approved_id()))
                    with check (teacher_id = (select private.approved_id()))', t);
    execute format('create policy "delete own" on public.%I for delete to authenticated
                    using (teacher_id = (select private.approved_id()))', t);
  end loop;
end $$;
