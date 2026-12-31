-- Teacher accounts for the teacher site.
--
-- Who gets in: a Google account whose school domain is in private.schools,
-- and then only after an admin approves the teacher.
-- Who sees what: approved teachers can read the data of approved teachers at
-- the same school. Only the owner can change it.

create schema if not exists private;
revoke all on schema private from public, anon;
grant usage on schema private to authenticated, supabase_auth_admin;

create table private.schools (
  id uuid primary key default gen_random_uuid(),
  name text not null,
  google_domain text not null unique check (google_domain = lower(google_domain))
);

create type public.teacher_status as enum ('pending', 'approved', 'removed');

create table public.teachers (
  id uuid primary key references auth.users (id) on delete cascade,
  school_id uuid not null references private.schools (id),
  email text not null,
  display_name text not null,
  status public.teacher_status not null default 'pending',
  is_admin boolean not null default false,
  created_at timestamptz not null default now(),
  approved_at timestamptz
);
create index teachers_school on public.teachers (school_id);

-- The school for a new Google account, or null when it is not allowed.
-- Google says to check its "hd" value, not the ending of the email address.
-- Only trust this at account creation: people can edit their own user_metadata
-- later, so nothing else may read "hd" from it.
create function private.school_for_signup(app_meta jsonb, user_meta jsonb)
returns uuid language sql stable security definer set search_path = '' as $$
  select s.id from private.schools s
  where app_meta ->> 'provider' = 'google'
    and s.google_domain = lower(user_meta -> 'custom_claims' ->> 'hd')
$$;
revoke all on function private.school_for_signup(jsonb, jsonb) from public;

-- Supabase Auth calls this before it creates an account (Auth > Hooks).
create function public.before_teacher_created(event jsonb)
returns jsonb language plpgsql stable security definer set search_path = '' as $$
begin
  if private.school_for_signup(event -> 'user' -> 'app_metadata', event -> 'user' -> 'user_metadata') is null then
    return jsonb_build_object('error', jsonb_build_object(
      'http_code', 403,
      'message', 'Use your school Google account. This school is not on the list yet.'));
  end if;
  return '{}'::jsonb;
end $$;
revoke all on function public.before_teacher_created(jsonb) from public, anon, authenticated;
grant execute on function public.before_teacher_created(jsonb) to supabase_auth_admin;

-- Second lock: even with the hook turned off, an account from outside a
-- listed school cannot be created.
create function private.add_teacher()
returns trigger language plpgsql security definer set search_path = '' as $$
declare school uuid := private.school_for_signup(new.raw_app_meta_data, new.raw_user_meta_data);
begin
  if school is null then
    raise exception 'This account is not from a listed school';
  end if;
  insert into public.teachers (id, school_id, email, display_name)
  values (new.id, school, lower(new.email),
          coalesce(nullif(new.raw_user_meta_data ->> 'full_name', ''), split_part(new.email, '@', 1)));
  return new;
end $$;
revoke all on function private.add_teacher() from public;
create trigger add_teacher after insert on auth.users
  for each row execute function private.add_teacher();

-- The signed-in teacher's id, only when approved.
create function private.approved_id()
returns uuid language sql stable security definer set search_path = '' as $$
  select id from public.teachers where id = auth.uid() and status = 'approved'
$$;

create function private.is_admin()
returns boolean language sql stable security definer set search_path = '' as $$
  select exists (select 1 from public.teachers
                 where id = auth.uid() and status = 'approved' and is_admin)
$$;

-- Teachers whose data the signed-in teacher may read, themselves included.
create function private.visible_teachers()
returns setof uuid language sql stable security definer set search_path = '' as $$
  select other.id
  from public.teachers me
  join public.teachers other on other.school_id = me.school_id
  where me.id = auth.uid() and me.status = 'approved' and other.status = 'approved'
$$;
revoke all on function private.approved_id(), private.is_admin(), private.visible_teachers() from public;
grant execute on function private.approved_id(), private.is_admin(), private.visible_teachers() to authenticated;

alter table public.teachers enable row level security;
revoke all on public.teachers from anon, authenticated;
grant select on public.teachers to authenticated;
create policy "read own row, colleagues, or all as admin" on public.teachers
  for select to authenticated
  using (id = (select auth.uid())
         or id in (select private.visible_teachers())
         or (select private.is_admin()));

-- Approving and removing goes through this function, so no one can edit
-- their own status or admin flag.
create function public.set_teacher_status(teacher uuid, new_status public.teacher_status)
returns void language plpgsql security definer set search_path = '' as $$
begin
  if not private.is_admin() then
    raise exception 'Only an admin can do this' using errcode = '42501';
  end if;
  if teacher = auth.uid() then
    raise exception 'You cannot change your own access' using errcode = '42501';
  end if;
  update public.teachers
     set status = new_status,
         approved_at = case when new_status = 'approved' then now() else approved_at end
   where id = teacher;
  if not found then raise exception 'No such teacher'; end if;
end $$;
revoke all on function public.set_teacher_status(uuid, public.teacher_status) from public, anon;
grant execute on function public.set_teacher_status(uuid, public.teacher_status) to authenticated;
