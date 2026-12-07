# Computer Literacy & Workplace Digital Skills — course website

A ready-to-publish lesson website for **Class 09** at **Dalswin Life & Business Institute**.

The available materials now cover **Week 1 · Lessons 1–5: Computer Fundamentals** and **Week 2 · Lessons 1–2: Microsoft Word** (document creation, then formatting, tables and page layout). Each lesson includes reading material, teaching slides, interactive practice, a self-marking quiz, a workplace assignment and a teacher guide.

Everything is plain HTML, CSS and JavaScript. There is no build step for the website and no server required, so it works on GitHub Pages (or any static host) exactly as it is.

**Live site:** <https://clw-104.dlife.online/>
**Repository:** <https://github.com/Richardnzembe/computer-lessons>

---

## What is inside

```
computer-lessons-site/
├── index.html                     ← course home (start here)
├── week-01/
│   ├── lesson-01/ … lesson-05/    ← five foundation lessons
│   └── …
├── week-02/
│   ├── lesson-01/                 ← Introduction to Microsoft Word
│   └── lesson-02/                 ← Word formatting, tables & page layout
│       ├── index.html             ← lesson overview + progress
│       ├── reading.html           ← full reading material
│       ├── slides.html            ← 12-slide presentation
│       ├── practice.html          ← 3 interactive activities
│       ├── quiz.html              ← 10-question self-marking quiz
│       ├── assignment.html        ← printable brief + rubric
│       └── teacher.html           ← lesson plan + answer keys
├── assets/
│   ├── css/style.css              ← all styling
│   ├── js/app.js                  ← navigation + progress tracking
│   ├── js/slides.js               ← slide deck controls
│   ├── js/quiz.js                 ← shared quiz engine
│   ├── js/quiz-w2l1.js            ← Week 2 Lesson 1 quiz questions
│   ├── js/quiz-w2l2.js            ← Week 2 Lesson 2 quiz questions
│   ├── js/practice.js             ← shared practice engine
│   ├── js/practice-w2l1.js        ← Week 2 Lesson 1 practice activities
│   ├── js/practice-w2l2.js        ← Week 2 Lesson 2 practice activities
│   ├── img/                       ← generated photos, logo, favicon
│   └── docs/                      ← course brochure, print PDFs and offline quiz files
├── classroom/index.html           ← Classroom upload hub
├── dalswin-computer-lessons-offline.zip ← downloadable offline copy
├── build-offline-zip.py           ← rebuilds the offline ZIP
├── README.md
└── .nojekyll
```

**Student progress** (reading, slides, practice, quiz, assignment) and the best quiz score are saved in the learner's own browser using `localStorage`. Nothing is sent to a server, and clearing browser data resets progress.

---

## Classroom and verified certificate

On the first visit, the site shows a branded dialog offering two next steps:

1. **Join the Class 09 Google Classroom** — to track progress, submit work and keep files for offline audit.
2. **Apply for a verified certificate** — through the Dalswin online portal.

The dialog can be closed with the X, the **Maybe later** button, the Escape key or a click outside it. After it is dismissed it stays quiet for **3 days**, so it does not interrupt every lesson. Both links are also kept permanently in the site footer under **Programme**.

To change either address, edit the two constants at the top of the promo block in `assets/js/app.js`:

```js
var CLASSROOM_URL = "https://classroom.google.com/c/ODkwOTk3OTE3NjMw?cjc=yrz7hhhw";
var CERT_URL = "https://onb.richardn.online/apply/dalswin-life-business-institute-0ab50c9bc6/dlbi-27";
```

The dialog is automatically hidden when printing, so it never appears in PDFs.

---

## 1. Preview it on your computer

1. Open the folder `computer-lessons-site`.
2. Double-click **`index.html`**.
3. It opens in your browser. Click **Start Week 1 · Lesson 1**.
4. On the slides page, use the **← →** arrow keys (or space) to move. Press **N** for presenter notes and **F** for fullscreen.
5. To stop presenting, press **Esc**.

The site works offline. The only external request is for the Google fonts; if there is no internet, the built-in fallback fonts are used. You can also download the complete site as a ZIP from the **Download for offline use** button on the course home page.

---

## 2. Publish on GitHub Pages (click by click)

The site is already live at <https://richardnzembe.github.io/computer-lessons/>, served from the `main` branch of the repository. The steps below are kept so the site can be republished or recreated from scratch.

You need a free GitHub account: <https://github.com/signup>.

### Step A — create the repository

1. Sign in to GitHub.
2. Click the **+** button at the top right, then **New repository**.
3. Repository name: `computer-lessons` (or any name you like).
4. Choose **Public**.
5. Do **not** tick "Add a README file" (this folder already has one).
6. Click **Create repository**.

### Step B — upload the website

Upload the **contents** of `computer-lessons-site`, not the outer folder itself. `index.html` must sit at the top level of the repository.

1. On the new repository page, click **uploading an existing file** (or **Add file → Upload files**).
2. Open `computer-lessons-site` on your computer.
3. Select **everything inside it** — `index.html`, `week-01`, `assets`, `README.md`, `.nojekyll` — and drag it into the GitHub upload box.
4. Wait for the files to finish uploading. You should see `index.html`, `week-01/`, `assets/` in the list.
5. Click **Commit changes**.

> If you cannot see `.nojekyll` in your file explorer, enable "Show hidden files" in Windows. It is a tiny empty file; if it is missing, GitHub Pages usually still works because this site does not use underscores in asset names.

### Step C — switch on Pages

1. In the repository, click **Settings** (top menu).
2. In the left sidebar, click **Pages**.
3. Under **Build and deployment → Source**, choose **Deploy from a branch**.
4. Under **Branch**, choose **main** and folder **/ (root)**.
5. Click **Save**.
6. Wait 1–3 minutes, then refresh the page. GitHub shows the live address:

   `https://richardnzembe.github.io/computer-lessons/`

7. Open that address. If you see the course home page, publishing worked.

### Step D — share it

Send learners the live address, or link it from the student portal. On a phone, the site is fully responsive.

### Updating the site later

1. Go to the repository and open the file you want to change (for example `week-01/lesson-01/reading.html`).
2. Click the pencil icon, make the change, then **Commit changes**.
3. GitHub republishes automatically in about a minute.

---

## 3. Adding future lessons

The structure is designed to grow:

1. Duplicate an existing lesson folder (for example `week-02/lesson-02`) and rename it, for example `week-02/lesson-03`.
2. Edit the text in the new HTML pages. Keep the same file names so the tabs and links continue to work.
3. Copy `assets/js/quiz-w2l2.js` and `assets/js/practice-w2l2.js` to matching new files (for example `quiz-w2l3.js` and `practice-w2l3.js`), replace the questions and activities, and update the `<script>` tags in the new quiz and practice pages.
4. Set a unique progress key on every page in the suite, for example `data-lesson-progress="w2l3"`. The quiz and practice engines read this key, so each lesson keeps its own progress and best score.
5. Add the new lesson to:
   - `index.html` (the week card and lesson list),
   - the `site-nav` in every page, and
   - the `lesson-tabs` navigation in the lesson pages.
6. Add any print sources and PDFs under `assets/docs/class-09/`, then rebuild `dalswin-computer-lessons-offline.zip` so the offline copy stays current.

---

## 4. What can be edited without touching code

| To change… | Edit this |
|---|---|
| Reading text | `week-02/lesson-02/reading.html` |
| Slide text or notes | `week-02/lesson-02/slides.html` (`data-notes` holds presenter notes) |
| Quiz questions and answers | `assets/js/quiz-w2l2.js` — the `QUIZ_QUESTIONS` list |
| Practice activities | `assets/js/practice-w2l2.js` — the `PRACTICE_DATA` object |
| Assignment and rubric | `week-02/lesson-02/assignment.html` |
| Teacher plan / answer keys | `week-02/lesson-02/teacher.html` |
| Classroom and certificate links | `assets/js/app.js` — `CLASSROOM_URL` and `CERT_URL` |
| Popup wording or repeat interval | `assets/js/app.js` — the promo block and `PROMO_SNOOZE_DAYS` |
| Colours and fonts | the `:root` block at the top of `assets/css/style.css` |
| Photos | replace files in `assets/img/` with the same file names |

Brand colours used throughout: forest green `#0A4027`, gold `#F2A91C`, warm cream `#FAF7EF`.

---

## 5. Printing and offline use

- **Assignment brief:** open `assignment.html` and click **Print brief** (or Ctrl/Cmd + P). Navigation and buttons are hidden automatically.
- **Slides:** Ctrl/Cmd + P prints all slides in the deck, one per page.
- **Reading:** Ctrl/Cmd + P prints a clean article without the table of contents.
- **No internet in class?** Download `dalswin-computer-lessons-offline.zip` from the course home page, unzip it and open `index.html`. Every lesson, PDF and offline quiz is included. Alternatively, print the reading, slides and assignment beforehand. The quiz and practice lab need the browser's JavaScript, but they run locally without a connection.
- **Keeping the offline copy current:** run `python build-offline-zip.py` after changing lesson pages or resources. The script rebuilds the ZIP and adjusts the download button inside the offline copy so there are no broken self-links.
- The classroom/certificate popup is hidden automatically when printing; it never appears in a PDF.

---

## 6. Credits

- Curriculum and branding based on the institute's 2026 course brochure (`assets/docs/course-brochure.pdf`).
- Photographs are AI-generated illustrations created for this lesson site. They are not photographs of real learners or staff.
- Fonts: Fraunces and Manrope via Google Fonts (SIL Open Font License).
- Icons: simple inline SVG drawn for this site.

Certificate of completion recognises the institute's own training programme. It is not an official Microsoft qualification or accreditation unless separately obtained.
