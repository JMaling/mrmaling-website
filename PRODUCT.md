# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

Mr. Maling's students, working in class mostly on school Chromebooks. They arrive to do a specific job: open the resource for an assignment (e.g. Live Tree or Die debate research) or play a learning game. Grades 6, 7, and 8 (ages ~11–14), with a wide spread of reading ability.

The site is also a long-term repository: students (including after they graduate) return to reference documents such as grammar and conventions posters. Content must stay findable and durable, not tied to one semester.

## Product Purpose

mrmaling.com is a teacher-built class website: a single trusted place for assignment resources plus original learning games tied to what is being taught. Success is students finding the right thing fast, staying on vetted material, and practicing content (e.g. state locations, spelling, facts) through play.

## Positioning

Every resource is chosen by the teacher for a specific assignment, and every game is built by him for his own classes. Students are not sent wandering the open web, and a generic link page or commercial game site could not truthfully claim that.

## Operating Context

Used during class periods on school-managed Chromebooks, one-screen layouts matter (recent work targeted a one-screen Chromebook layout). Teacher-maintained; hosted as static files on Cloudflare at mrmaling.com (see README.md and docs/DEPLOYMENT.md).

## Capabilities and Constraints

- Home page splits into Resources and Games.
- Resources: Live Tree or Die debate resources (tree guides, catalogs, encyclopedias). Games: Fifty States Challenge (map game, library of unlockable facts, sources page).
- No student accounts and no collection of student data on the student site, which does not use Supabase; keep it that way unless the teacher decides otherwise.
- The teacher site (`teachers/`) is separate and has sign-in. It is built to use Supabase, but no data goes into Supabase until the teacher gives the go-ahead (teacher decision, Dec 2026). Student work (the Scan Desk) also waits for the school's agreement.
- Student-facing text may be drafted by Claude in plain language, but every factual claim must be backed by two or more reputable sources, credited on the page's Sources section (teacher decision, Dec 2026). Never invent facts; earlier leveled readings of real sources stay as they are. Site chrome and short definitions are written as before.
- Existing stack: plain static HTML/CSS/JS, no build step (README). A build step is acceptable if it helps, but pages must stay fast and responsive on low-end school Chromebooks.

## Brand Commitments

Site name "Mr. Maling's Website". The current look (blue band, cream page, coral and yellow accents, Atkinson Hyperlegible body, Lilita One headings) is NOT binding and may change, including its colors. The site must stay colorful.

## Evidence on Hand

Real content at public/resources/live-tree-or-die/ and public/resources/fifty-states/ (data.js, sources.html, library.html). No testimonials, usage data, or press; do not fabricate any.

## Product Principles

1. Teacher-curated beats comprehensive: fewer, vetted resources over broad link lists.
2. Provenance over polish: real sources, visible attribution, never invented student content.
3. Zero friction for a class period: no logins, fast to load, obvious next click on a Chromebook.
4. Games serve the curriculum: play reinforces what is taught, with learning (facts, sources) behind the fun.
5. Private by default: collect nothing about students.

## Accessibility & Inclusion

Accessibility-first for a range of readers, including struggling readers: large, highly legible text, keyboard and screen-reader support, and clear structure. The teacher has no preferred standard and is open to adopting one; working default: WCAG 2.2 AA.
