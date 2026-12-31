-- Access rule tests. Run with: scripts/test-database.sh
\set ON_ERROR_STOP on
set client_min_messages = warning;

create schema t;
create function t.ok(pass boolean, label text) returns void language plpgsql as $$
begin
  if pass is not true then raise exception 'FAILED: %', label; end if;
  raise notice 'ok: %', label;
end $$;
create function t.fails(stmt text, label text) returns void language plpgsql as $$
begin
  begin execute stmt; exception when others then raise notice 'ok: % (%)', label, sqlerrm; return; end;
  raise exception 'FAILED, was allowed: %', label;
end $$;
create function t.act_as(who text) returns void language sql as $$
  select set_config('request.jwt.claims', json_build_object('sub',
    '00000000-0000-0000-0000-00000000000' || who)::text, false) $$;
create function t.signup(n text, provider text, hd text) returns void language sql as $$
  insert into auth.users values (('00000000-0000-0000-0000-00000000000' || n)::uuid, 't' || n || '@' || coalesce(hd, 'gmail.com'),
    jsonb_build_object('provider', provider),
    jsonb_build_object('full_name', 'Teacher ' || n, 'custom_claims', jsonb_build_object('hd', hd))) $$;
grant usage on schema t to authenticated, anon;
set client_min_messages = notice;

insert into private.schools (name, google_domain) values ('School A', 'a.example'), ('School B', 'b.example');

-- Sign-up
select t.fails($$select t.signup('9', 'google', null)$$, 'personal Google account is refused');
select t.fails($$select t.signup('9', 'google', 'students.example')$$, 'unlisted domain is refused');
select t.fails($$select t.signup('9', 'email', 'a.example')$$, 'email sign-up claiming a school is refused');
select t.ok(public.before_teacher_created('{"user":{"app_metadata":{"provider":"google"},"user_metadata":{"custom_claims":{"hd":"A.example"}}}}') = '{}', 'hook allows a listed school');
select t.ok(public.before_teacher_created('{"user":{"email":"x@a.example","app_metadata":{"provider":"google"},"user_metadata":{}}}') -> 'error' ->> 'http_code' = '403', 'hook ignores the email ending');

-- 1 admin at A, 2 approved at A, 3 pending at A, 4 approved at B
select t.signup('1', 'google', 'a.example'), t.signup('2', 'google', 'a.example'),
       t.signup('3', 'google', 'a.example'), t.signup('4', 'google', 'b.example');
select t.ok((select bool_and(status = 'pending' and not is_admin) from public.teachers), 'everyone starts pending');
update public.teachers set status = 'approved', is_admin = true where email = 't1@a.example';

set role authenticated;
select t.act_as('3');
select t.fails($$insert into public.words (slug, word) values ('x', 'x')$$, 'pending teacher cannot add');
select t.ok((select count(*) from public.teachers) = 1, 'pending teacher sees only their own row');
select t.fails($$select public.set_teacher_status('00000000-0000-0000-0000-000000000003', 'approved')$$, 'pending teacher cannot approve themselves');
select t.fails($$update public.teachers set status = 'approved'$$, 'no direct edits to teachers');

select t.act_as('1');
select public.set_teacher_status('00000000-0000-0000-0000-000000000002', 'approved'),
       public.set_teacher_status('00000000-0000-0000-0000-000000000004', 'approved');
select t.fails($$select public.set_teacher_status('00000000-0000-0000-0000-000000000001', 'removed')$$, 'admin cannot lock themselves out');
insert into public.words (slug, word, grades) values ('tribute', 'tribute', '{6}');
insert into public.courses (grade, name) values (6, 'Ancient Civilizations');
insert into public.weekly_sets (grade, week_of) values (6, '2026-11-16');
insert into public.challenges (prompt) values ('q');
select t.fails($$insert into public.weekly_sets (grade, week_of) values (6, '2026-11-17')$$, 'a week starts on Monday');

select t.act_as('2');
select t.ok((select count(*) from public.words) = 1 and (select count(*) from public.courses) = 1
  and (select count(*) from public.weekly_sets) = 1 and (select count(*) from public.challenges) = 1, 'colleague can read everything');
with u as (update public.words set mine = 'changed' returning 1) select t.ok((select count(*) from u) = 0, 'colleague cannot edit');
with d as (delete from public.challenges returning 1) select t.ok((select count(*) from d) = 0, 'colleague cannot delete');
select t.fails($$insert into public.words (teacher_id, slug, word) values ('00000000-0000-0000-0000-000000000001', 'x', 'x')$$, 'cannot add to a colleague');
insert into public.words (slug, word) values ('tribute', 'tribute');
select t.fails($$update public.words set teacher_id = '00000000-0000-0000-0000-000000000001' where teacher_id = auth.uid()$$, 'cannot hand a word to a colleague');
select t.fails($$select public.set_teacher_status('00000000-0000-0000-0000-000000000003', 'approved')$$, 'non-admin cannot approve');
select t.fails($$select * from private.schools$$, 'school list is private');

select t.act_as('4');
select t.ok((select count(*) from public.words) = 0 and (select count(*) from public.teachers) = 1, 'another school sees nothing');

select t.act_as('1');
select public.set_teacher_status('00000000-0000-0000-0000-000000000002', 'removed');
select t.ok((select count(*) from public.words) = 1, 'a removed teacher''s data is hidden');
select t.act_as('2');
select t.ok((select count(*) from public.words) = 0, 'a removed teacher sees nothing');

reset role; set role anon;
select set_config('request.jwt.claims', '', false);
select t.fails($$select * from public.words$$, 'signed-out visitors are refused');
select t.fails($$select public.before_teacher_created('{}')$$, 'visitors cannot call the hook');
