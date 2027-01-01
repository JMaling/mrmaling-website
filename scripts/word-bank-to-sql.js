#!/usr/bin/env node
// Turns an export of the old Word Bank artifact into one SQL file that adds it
// to the admin's account. Run the result once, in the Supabase SQL editor.
//
//   node scripts/word-bank-to-sql.js words.txt weeklySets.txt challenges.txt > import.sql
//
// Each input has one record per line: {"id": "...", "data": {...}}.
// Do not commit the export or the SQL file.

const fs = require("fs");

const read = (file) => fs.readFileSync(file, "utf8").split("\n").filter((l) => l.trim()).map((l) => JSON.parse(l)).filter((r) => r.data);
/** The fields that have no column of their own. */
const split = (data, known) => Object.fromEntries(Object.entries(data).filter(([k]) => !known.includes(k)));
const [words, sets, challenges] = process.argv.slice(2, 5).map(read);

const rows = {
  words: words.map(({ id, data: d }) => ({
    slug: id, word: d.word, pos: d.pos || "", mine: d.mine || "", mw: d.mw || "", mw_sense: d.mwSense || "",
    units: d.units || [], grades: (d.grades || []).map(Number).sort((a, b) => a - b), taught: d.taught || {}, added_at: d.addedAt,
    updated_at: d.updatedAt || d.addedAt,
    extra: split(d, ["word", "pos", "mine", "mw", "mwSense", "units", "grades", "taught", "addedAt", "updatedAt"])
  })),
  weekly_sets: sets.map(({ data: d }) => ({
    grade: d.grade, week_of: d.weekOf, unit: d.unit || "", words: d.words, questions: d.questions || [],
    created_at: d.createdAt, updated_at: d.updatedAt,
    extra: split(d, ["grade", "weekOf", "unit", "words", "questions", "createdAt", "updatedAt"])
  })),
  challenges: challenges.map(({ id, data: d }) => ({
    id, type: d.type, frame: d.frame || "", grade: d.grade ?? null, unit: d.unit || "", words: d.words || [], prompt: d.prompt || "",
    choices: d.choices || [], answer: d.answer || "", explanation: d.explanation || "", model: d.model || "", include: d.include || "",
    note: d.note || "", status: d.status || "draft", last_used: d.lastUsed ? d.lastUsed.slice(0, 10) : null,
    created_at: d.createdAt, updated_at: d.updatedAt || d.createdAt,
    extra: split(d, ["type", "frame", "grade", "unit", "words", "prompt", "choices", "answer", "explanation", "model", "include", "note", "status", "lastUsed", "createdAt", "updatedAt"])
  }))
};

const quote = (s) => "'" + s.replace(/'/g, "''") + "'";
const out = [`-- ${words.length} words, ${sets.length} weekly sets, ${challenges.length} Challenge questions.
do $import$
declare me uuid;
begin
  if (select count(*) from public.teachers where is_admin and status = 'approved') <> 1 then
    raise exception 'Expected exactly one approved admin. Nothing was added.';
  end if;
  select id into me from public.teachers where is_admin and status = 'approved';
  if exists (select 1 from public.words where teacher_id = me) then
    raise exception 'This account already has words. Nothing was added.';
  end if;`];
for (const [table, list] of Object.entries(rows)) {
  if (!list.length) continue;
  const cols = Object.keys(list[0]).map((c) => `"${c}"`).join(", ");
  out.push(`  insert into public.${table} (teacher_id, ${cols})
  select me, ${cols} from jsonb_populate_recordset(null::public.${table}, E${quote(JSON.stringify(list).replace(/\\/g, "\\\\").replace(/\$/g, "\\u0024"))});`);
}
out.push("end $import$;\n");
process.stdout.write(out.join("\n"));
