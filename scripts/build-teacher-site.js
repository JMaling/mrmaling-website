#!/usr/bin/env node
// Builds the teacher site from teachers/ into teachers-dist/ (gitignored).
// Fonts, colors and hand-drawn art are copied from public/, so the two sites
// can't drift.
//
//   node scripts/build-teacher-site.js --sample   made-up data, connects to nothing
//   node scripts/build-teacher-site.js            needs SUPABASE_URL, SUPABASE_ANON_KEY and GOOGLE_CLIENT_ID

const fs = require("fs");
const path = require("path");

const root = path.join(__dirname, "..");
const src = path.join(root, "teachers");
const out = path.join(root, "teachers-dist");
const css = path.join(root, "public", "assets", "css");

const sample = process.argv.includes("--sample");
const { SUPABASE_URL: url, SUPABASE_ANON_KEY: key, GOOGLE_CLIENT_ID: googleClientId } = process.env;
if (!sample && (!url || !key || !googleClientId)) {
  console.error("build-teacher-site: set SUPABASE_URL, SUPABASE_ANON_KEY and GOOGLE_CLIENT_ID, or pass --sample.");
  process.exit(1);
}
// This file ships to the browser, so a secret key must never reach it.
const role = () => { try { return JSON.parse(Buffer.from(key.split(".")[1], "base64url")).role; } catch { return ""; } };
if (!sample && (key.startsWith("sb_secret_") || role() === "service_role")) {
  console.error("build-teacher-site: SUPABASE_ANON_KEY is a secret key. Use the anon (publishable) key.");
  process.exit(1);
}
// The client secret looks nothing like this, so it can't be pasted by mistake.
if (!sample && !/^[\w-]+\.apps\.googleusercontent\.com$/.test(googleClientId)) {
  console.error("build-teacher-site: GOOGLE_CLIENT_ID should end in .apps.googleusercontent.com.");
  process.exit(1);
}

fs.rmSync(out, { recursive: true, force: true });
fs.mkdirSync(out);
for (const item of ["index.html", "css", "js", "vendor"]) fs.cpSync(path.join(src, item), path.join(out, item), { recursive: true });
fs.cpSync(path.join(root, "public", "assets", "fonts"), path.join(out, "fonts"), { recursive: true });
fs.mkdirSync(path.join(out, "hand"));
for (const art of fs.readFileSync(path.join(src, "css", "teachers.css"), "utf8").matchAll(/url\(\.\.\/hand\/([\w-]+\.svg)\)/g))
  fs.copyFileSync(path.join(root, "public", "assets", "hand", art[1]), path.join(out, "hand", art[1]));
fs.copyFileSync(path.join(css, "tokens.css"), path.join(out, "css", "tokens.css"));
fs.writeFileSync(path.join(out, "css", "fonts.css"),
  fs.readFileSync(path.join(css, "fonts.css"), "utf8").replaceAll('url("/assets/fonts/', 'url("../fonts/'));

const config = sample ? { mode: "sample" } : { mode: "supabase", url: new URL(url).origin, key, googleClientId };
fs.writeFileSync(path.join(out, "js", "config.js"), `// Written by scripts/build-teacher-site.js\nexport const config = ${JSON.stringify(config)};\n`);
fs.writeFileSync(path.join(out, "_headers"), `/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: no-referrer
  X-Frame-Options: DENY
  X-Robots-Tag: noindex
  Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=(), usb=()
  Content-Security-Policy: default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self' data:; font-src 'self'; connect-src 'self'${sample ? "" : " " + config.url}; object-src 'none'; base-uri 'none'; form-action 'self'; frame-ancestors 'none'
  Cache-Control: no-cache
`);
console.log(`build-teacher-site: wrote teachers-dist (${config.mode} data)`);
