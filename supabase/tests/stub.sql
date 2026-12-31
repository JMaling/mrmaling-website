-- Stands in for the parts of Supabase the migrations use, so the access
-- rules can be tested on plain Postgres. Never run this on Supabase.
create role anon nologin; create role authenticated nologin; create role supabase_auth_admin nologin;
create schema auth;
grant usage on schema auth to authenticated, anon;
create table auth.users (id uuid primary key default gen_random_uuid(), email text,
  raw_app_meta_data jsonb, raw_user_meta_data jsonb);
create function auth.uid() returns uuid language sql stable as
  $$ select (nullif(current_setting('request.jwt.claims', true), '')::jsonb ->> 'sub')::uuid $$;
