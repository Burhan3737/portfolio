# Portfolio design: round 2, Voyage

**Open `concepts/voyage.html`** in a desktop browser (it needs an internet connection for three.js, the fonts and
the Earth data). Scroll slowly. Turn the sound on.

## What changed and why
Round 1 was four layouts with a gimmick. They were full of text, and they looked like generated pages. Round 2 is
one cinematic, scroll-driven WebGL journey with almost no text. Every scene is a real fact turned into an image:

| Scroll | Scene | What it says |
|---|---|---|
| Load | A green-screen calculator types `1 + 1 =`, prints `2`, and explodes into stars that write your name | Age 12, your first program |
| 1 | A stellar nursery: dark pillars of dust lit from behind by glowing gas, where stars are still forming and none has lit yet. Five protostellar jets (Herbig-Haro objects) erupt from the dust one by one, one per Dean's List term; pointing at "five Dean's List" flares all five. The first light comes in 2023 and the constellation in 2025, so each chapter grows from the last. Earth is kept for the flight only | BSCS, 2020: BS CS at FAST-NUCES, five Dean's List terms, a full-time job in the final year |
| 2 | A single bright star appears in the dark. Its light passes through a prism into a spectrum with four bright emission lines, Track, Signals, Crossings and Locomotives, each linking to its TekTracking product page (Track, Signals, Crossing and Locomotive CSMA). Astronomers read a star's make-up from those lines the same way | 2023, Software Engineer Intern at EyraTech: the first light |
| 3 | A new constellation, the Locomotive: one star per railroad, joined by lines with a faint engraved locomotive behind them, like an old star atlas. The 2023 star is its headlamp. Brighter stars use more products. Point at (or tap) a star for its full name, what it uses, and its website | 2025, Software Engineer |
| 4 | The globe turns while a comet flies Lahore to Waterloo, a km counter runs to 11,294 and stays as the stage's heading; the landing line and drag hint fade in beneath it, one stage rather than two, and rings ripple out on landing. Drag the globe to turn it | 2026, the move to Canada for the Master of Applied Computing |
| 5 | A black hole with ray-traced light bending, centred. The projects sit on stable orbits (inner ones faster). Hover a planet to hold it still and read its name. Click (or tap) a planet and the camera flies in and rides alongside it as it orbits, the black hole bending light behind it, with its name, description and an Open button; clicking the planet again also opens it. Back, Esc, clicking empty space or scrolling flies back out. A dashed ring marks the innermost stable orbit: with a mouse, drag a planet inside it and it falls in, stretched and reddened, and is thrown out along a jet back to its orbit. Contact links bottom-left | After hours, and the end |

**Railroads (15):** production customers from `cutomers_and_products.xlsx` (marked Production in the 2025 list,
plus Gulf & Ohio and Columbia Rail, whose ReVAMP instances are named Production in the newer sheet), and CN, CPKC
and PATH, which you asked to include. Only names and public websites appear. Each link was checked live on
2026-12-02. Pioneer Valley, Grenada and FG&A link to their owner, Pinsly; TXNW links to TNW Corporation.

The team scene and the Summer 2027 co-op line are gone.

The scheduler and agent metrics are gone from the page, as you asked. They stay on the resume.

**Projects added from GitHub:** mbtskills, Mushaf, Prospect, Zakatify, LinkedIn Profile Optimizer, claude-cli-api,
grAImmer, AI Content Filter, TocaCraft, Coldo. Wedding RSVP and Prospect removed at your request. Skipped: repos with no README or no code yet (gameroll,
flyCheap, timekeeping, PMS, Clustering, react-widget-dashboard, the ccx design spec, the workshop and orientation
pages). **Note:** your resume rules bar grAImmer, TocaCraft, claude-cli-api and Wedding RSVP from resumes. A
portfolio is a different place, but say if you want them off here too.

The look comes from a nebula sky that changes colour by chapter, bloom, film grain, a vignette with slight colour
fringing, warp streaks when you scroll fast, and an optional synthesized drone that opens up with speed. The type
is one serif (Cormorant Garamond) in italics, so it reads like a film title, not a website. A timeline on the right
(age 12, 2020 … 2027) shows where you are in time.

**Checked:** no console errors; works at 1440 × 900 and 390 × 844 (the camera widens its view on tall screens);
80–235 fps on this laptop's integrated GPU; respects "reduce motion"; the full story is in the page as text for
screen readers and search engines.

## My honest critique of round 2
- **Strong:** the opening (calculator to name), the galaxy collapse, the final Lahore-to-Waterloo arc. These are the
  moments people will remember.
- **Weaker:** the agents constellation is the most abstract scene; a visitor won't see that it means agents without
  the caption. The planet labels are small on phones.
- **Not yet built:** a "skip to contact" path for recruiters in a hurry, a photo of you, and a link to your resume
  PDF (the button is a placeholder).

---

# Round 1 notes (rejected)

Open `concepts/index.html` in a browser. Each concept is a working, single-file prototype that uses your real
content. They are prototypes for choosing a direction: each one shows a hero and the signature interaction, not
a finished site.

## What the research says a portfolio needs

Common advice in recent hiring guides (vendor and community blogs; I found no recruiter survey):

- **A short bio**, **3–5 strong projects written as case studies** (problem, what you did, result), **skills**,
  **contact**, a **resume link**, and your **GitHub** (recruiters look there early).
- A **"currently building"** section shows you are still learning.
- **AI projects are expected in 2026**, but they have to be more than an API wrapper. Your report agent, evals and
  patch agent clear that bar easily.
- **Polished, not over-designed.** The page has to stay quick to skim. Each concept below has one big idea and
  keeps everything else plain.

**On experience:** include it. Your strongest proof is EyraTech work (15+ railroads, measured speed-ups, agents in
production), and most of it isn't on GitHub. Every concept tells it as a story, not a resume list.

## The four concepts

| | Concept | The big idea | Best for | The memorable moment |
|---|---|---|---|---|
| A | **The Line** | Your career as a railway line. A split-flap departure board opens the page, a locomotive rides down the track as you scroll, and proof hangs on **blue cards**, the inspection cards your software prints | Everyone; most "you" | Name flipping in on the board; signals turning green as the train passes |
| B | **Trace** | Your career as an **agent trace waterfall**. Ask a question, press Run, spans stream in, click a span to inspect it | AI engineering roles | Pressing Run and watching your career stream in like an agent run |
| C | **Feel the numbers** | Every resume number becomes something the visitor **runs**: a real-time 4 s versus 6 min scheduler race, latency buttons (real 250 ms vs 50 ms delays), a 100 km track shrinking to 5 km, the agent's self-correcting loop | SWE and performance roles | Watching the 4-second bar finish while the 6-minute one has barely moved |
| D | **Night shift** | The most **anecdotal** one: three nights (the first calculator, the 8 a.m. exam, the blue card crash) told by a clock while the sky moves from dusk to dawn | Memorability, human connection | Pressing `git revert` yourself and watching the blue card print again |

### Why these and not a 3D room or a fake desktop
3D rooms, fake operating systems and terminal portfolios have been done thousands of times. These four come from
things that are only true of you: you build software for **railroads**, you debug **agents by their traces**,
your best results are **measured speed-ups**, and your best stories happened **at night**. Nobody else can
credibly copy them.

### Design choices per concept
- **A, The Line:** station-navy, signal amber, signal green and red, and the blue-card blue. Overpass (a typeface
  based on Highway Gothic, the road-sign letterform) with a monospace face only on the split-flap board. All caps
  only on the board, because real boards are.
- **B, Trace:** a light observability-tool look. IBM Plex Sans and Mono; mono only where the content is code (span
  names). Colour means span kind (role, agent, speed-up, incident, project), as in real trace viewers.
- **C, Feel the numbers:** cool grey-green paper, ink, and one electric cobalt for "after". Bricolage Grotesque for
  the big numbers. Grey for "before" and blue for "after" throughout, so the colour itself says better.
- **D, Night shift:** Newsreader serif, a sky colour driven by scroll, a desk-lamp glow that follows the pointer in
  the darkest chapter, and amber clock times that turn rust-red at dawn.

All four: responsive down to phone width, visible keyboard focus, respect "reduce motion", no console errors
(checked with Playwright at 1440 px and 390 px).

## Facts and privacy

- Every figure comes from your fact bank (`resume_coverletter_creator/_applications`) and the final resumes. Where
  the bank had no detail, I didn't invent one: concept D labels the crash night "around 9 p.m." and "later, at home"
  instead of exact clock times, and concept B draws achievements inside a role without made-up dates.
- Titles follow R-73 (Software Engineer, Jan 2025 to now; Software Engineer Intern, Jul 2023 to Dec 2024). No
  "Senior", no CPKC, CN or CTA details, none of the banned projects.
- **Left off on purpose:** phone number and street address, since this page is public. Only your work email,
  GitHub and LinkedIn appear.
- Project dates in B come from the GitHub repo creation dates.

## Decisions for you

1. **Which direction?** Pick one, or combine them. Combinations that would work well:
   - **A + D:** The Line as the frame, with D's night story as one station you can step into.
   - **A + C:** The Line, where each blue card opens C's live experiment for that number.
   - **B as a hidden mode:** any concept, with a "view as trace" toggle for AI recruiters.
2. **Your name:** I used "Muhammad Burhan Tahir" in full in A and D, and "Burhan Tahir" in B. Which do you go by?
3. **Photo:** none yet. Do you want one?
4. **Stories:** D uses the blue card night, the exam night and the calculator. Are you comfortable having these
   public? The crash story names no customer.
5. **Hosting:** Vercel, like your other projects? A custom domain?

## Files

- `concepts/index.html`: start here
- `concepts/a-the-line.html`, `b-trace.html`, `c-feel-the-numbers.html`, `d-night-shift.html`
- Fonts load from Google Fonts, so the pages need an internet connection.


**Copy is count-free:** the page no longer says how many railroads or projects there are, so adding or removing one needs no text change.

**Sizes carry meaning, never labelled.** A railroad's star is bigger and brighter the bigger the railroad (1 to 5: CN and
CPKC 5, PATH 3.5, Ontario Northland and Belt Railway 3, NYSW, Tri-Rail and FG&A 2.5, Gulf & Ohio and Grenada 2, NOPB,
Columbia Rail and TXNW 1.5, Pioneer Valley and Essex Terminal 1). A project's planet is bigger the more impact it has:
Connect with Techies, Prefix-cache routing, Tutr, Dermaestha, Crew, Mushaf, TocaCraft, then the smaller tools. Both are
set in `voyage.html` (`size` on each railroad, `r` on each project) and can be changed in one place.



**Transitions between chapters.** Age 12 to 2020: the name disperses into stars. 2023 to 2025: the constellation draws itself out of the headlamp. 2025 to 2026: a jump to light speed, star trails streaking past while Earth waits at the centre. 2026 to after hours: the black hole's gravity bends the view (gravitational lensing, with a shadow and a photon ring) before the black hole itself resolves. The old "scheduler galaxy" from round 1 was still being drawn invisibly on the flight path; it has been deleted.

**Scroll follows the finger.** The camera tracks the scroll directly, with only a light smoothing of mouse-wheel steps.
Pacing comes from how much scroll each stretch gets (`SCROLL_PLAN` in `voyage.html`, in screens): the transitions get as
much room as the chapters, so a steady scroll never rushes through them.

**2023 to 2025.** The four coloured lines of the spectrum flow back through the prism and up the beam into the star,
the star flares, and the constellation's lines grow out of it.

**Copy is written for the visitor.** Headline: Software Engineer, Master of Applied Computing, Waterloo. Chapters:
Computer Science, Intern, Engineer, the 11,294 km flight, Side projects. GitHub, LinkedIn and the resume (a Google Drive
file) open in a new tab.

**Performance and deployment:** see `DEPLOY.md`.

**Age 12 to 2020: the Big Bang.** Scrolling past the headline, the name's stars collapse into one white-hot point, which
explodes with a flash and a shockwave. The debris streams past the camera, cooling from white to amber to the reds and
violets of the nebula. Then matter spirals in from all sides and builds the three Pillars of Creation, and the dark dust
settles over them.

**2020 to 2023: into the pillar.** The camera banks and steers into the head of the tallest pillar. Inside, the smoke is
thick and dark, with sparks of young stars; it thins and lightens slowly, and the glow ahead sharpens into the 2023 star.

**2025 to 2026: pale blue dot to sunrise.** The locomotive's headlamp leaves the constellation as a comet and leads the way
across the dark. A pale blue dot ahead grows into Earth, and the Sun crests over its edge, an orbital sunrise. The comet
lands on Lahore and becomes the flight. Earth now has a dark body and a thin atmosphere line, gold where the Sun rose.

**2026 to projects: out to the galaxy's core.** The camera backs away until Earth is a dot, labelled, on one of the
Milky Way's spiral arms about halfway out, as the Sun really is. It holds on the whole galaxy, then flies down into the
disc, past Earth, and inward through the arms to the core, where the black hole is. Once there, the disc stays around
you as a faint band of stars.

**The projects are stars.** They are the S-stars: the real stars that orbit Sagittarius A*, the black hole at the centre
of the Milky Way. Each one keeps its colour, with a darker edge and a moving surface up close, and its size still
follows the project's impact.

**One of the stars is this portfolio.** It is labelled, and its panel speaks to the visitor: "You're inside it. To
understand this star, first understand this star." It is the only project that does not open in a new tab. Its button,
"Start again", takes the visitor back to the first frame and replays the calculator and the name, so the journey
contains itself.
