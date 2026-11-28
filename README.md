# SP Exam — Multi-page Static SEO Version

Site 01 of 12 in the SP Siam Ahmed rebuild list. A NEW static site — do NOT
edit the existing React app in `~/workspace/sp-exam/`.

## What it is
Pure static HTML + one shared CSS file (`assets/css/style.css`). No framework,
no single-page app. A small vanilla JS file (`assets/js/exam.js`) powers only
the interactive practice exam and the mobile menu — every page reads fully
without JavaScript (except the interactive exam itself, which needs JS).

Planned live base URL: https://sp-exam-bd.netlify.app/
(Not deployed yet — parent handles Netlify + GitHub upload.)

## Pages (16)
| Path | Page |
|---|---|
| `/` | Home — hero, 4 stat cards, how-it-works, papers list |
| `/about/` | About SP Exam |
| `/features/` | Features (MCQ/CQ, timer, palette, Mark for Review, autosave, auto-submit, negative marking, results, leaderboard) |
| `/exams/` | All exams list |
| `/exams/chemistry-1st-paper/` | Chemistry 1st Paper — code 176, set ক, 25 questions |
| `/exams/chemistry-2nd-paper/` | Chemistry 2nd Paper — code 177, set খ, 25 questions |
| `/exam-portal/` | Working practice exam (see below) |
| `/results/` | Results — honest empty state, no fake results |
| `/leaderboard/` | Leaderboard — honest empty state, no fake names/scores |
| `/login/` | Login — demo form only, noindex |
| `/register/` | Register — demo form only, noindex |
| `/profile/` | Profile — demo, noindex |
| `/contact/` | Contact — demo form |
| `/developer/` | Developer: SP Siam Ahmed — Full Stack Web Developer, CEO Nlith Agency |
| `/privacy/` | Privacy Policy |
| `/terms/` | Terms of Use |

Every public page has: unique `<title>`, meta description, keywords
(including "SP Exam", "SP Siam Ahmed project", "sp siam ahmed", "md siam",
"md siam project", "nlith agency"), canonical, Open Graph, JSON-LD
(WebPage + EducationalOrganization/Person), and the footer
"Project by Nlith Agency" (https://nlith-agency.netlify.app/) +
"Developer: SP Siam Ahmed, CEO Nlith Agency".
No link anywhere to sp-siam-ahmed.netlify.app (per user instruction — separate
standalone sites for now).

`sitemap.xml` lists the 13 public pages; `robots.txt` disallows
/login/, /register/, /profile/ (those pages also carry noindex meta).

## Practice exam (Exam Portal)
10 original general HSC Chemistry questions, written for this site
(not copied board questions), labelled practice/sample:
- 10-minute timer, auto-submit on expiry
- Question palette, Mark for Review, autosave to browser localStorage
- On submit: score, correct/wrong/unanswered counts, % score, and a
  per-question explanation
- 1 mark per question, NO negative marking in practice (real exams may
  use 0 / 0.25 — stated on the exam pages)
- Client-side only: nothing is sent to any server.

## Honest limits
- Only Chemistry is populated. No other subjects are invented, and no
  fake questions, users, results, reviews or enrolment counts exist.
- No AAP Pathshala integration and no claim of one — SP Exam uses its
  own question bank; this is stated on the site.
- Login / Register / Contact forms are front-end demo only: nothing is
  sent or stored anywhere, no accounts are created.
- No backend, no database, no real authentication in this version.

## Build / verify
```
python3 build.py        # regenerates all pages + sitemap.xml + robots.txt
python3 -m http.server 8000   # then open http://localhost:8000/
```
Verified locally 2026-11-28: all 16 pages return 200, no broken internal
links, sitemap lists all 13 public pages, practice-exam JS contains
10 questions with answers + explanations.
