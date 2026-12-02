# Deploying the portfolio

The page is written as one file, `concepts/voyage.html`. That file is the only place to edit.
`site/` turns it into a production build: it bundles three.js and the fonts, minifies everything,
and gives each file a content hash so browsers can cache it for a year.

## What the build changes compared with opening the concept file

| | Concept file | Built site (`site/dist`) |
|---|---|---|
| three.js | Whole library from a CDN, unminified addons | Minified, only what is used: 122 KB gzipped |
| Fonts | Google Fonts (extra DNS lookups and CSS request) | Self-hosted, Latin only, `woff2` |
| Earth textures | 935 KB, from a CDN | 186 KB, served from the site |
| Caching | None | Hashed files cached for a year (`vercel.json`, `site/public/_headers`) |
| Outside requests | jsdelivr, Google Fonts | None |

## Build and preview locally

```sh
cd site
npm install          # once
npm run build        # copies concepts/voyage.html into the app, then builds to site/dist
npm run preview      # serves the build at http://localhost:4173
```

Rebuild after any change to `concepts/voyage.html`.

## Hosting (recommended: Vercel or Cloudflare Pages, both free)

It is a static site, so any static host works. Pick one with a global CDN and Brotli compression.

**Vercel** (the one in use)
1. Vercel, Add New, Project, import `Burhan3737/portfolio` from GitHub.
2. Root Directory can be left empty or set to `site`; both work. `vercel.json` (at the root, and a matching one in
   `site/`) installs and builds `site/` and publishes its output. If Root Directory is `site`, keep "Include files
   outside the root directory in the Build Step" on, because the build reads `concepts/voyage.html`.
3. Deploy. Every push to `main` redeploys; other branches get preview links.
4. Optional: Settings, Domains, add a custom domain.

**Cloudflare Pages**
1. Workers & Pages, Create, Pages, connect the repository.
2. Root directory `site`, build command `npm run build`, output directory `dist`.
3. The cache rules in `site/public/_headers` are picked up automatically.

**Netlify** works the same way as Cloudflare Pages: base directory `site`, build `npm run build`, publish `site/dist`.

The build reads `concepts/voyage.html`, which is outside `site/`, so always build from the whole repository.

## Link previews

`site/public/og.jpg` (1200x630) is the image shown when the link is shared on LinkedIn, Slack, WhatsApp or X.
Those sites need full URLs, so the build writes them for the production address, `https://mburhantahir.vercel.app`
(`og:url`, `og:image`, `twitter:image` and the canonical link). It is fixed in `site/scripts/sync.mjs` rather than
taken from Vercel's build variables, which can name a one-off deployment address. If the site moves to a custom
domain, set `SITE_URL=https://your-domain` in the Vercel project's environment variables and redeploy.
The preview title is the page's own `<title>` in `concepts/voyage.html`.
The image is a frame of the page itself (the galaxy view).

## Before the first push

- `.gitignore` excludes `node_modules/`, `site/dist/` and `.agentTempWork/`.
- Nothing secret is in the repository: no keys or `.env` files are used. Check `git ls-files` before pushing.

## Performance features built into the page

- The nebula sky is drawn at 30% of screen resolution and redrawn every other frame; it is soft, so it looks the same.
- Resolution adapts: it starts at 1.5x and steps down (to 1x on desktop, 0.85x on phones) if the frame rate drops below 48 fps, and back up when there is room.
- The lensing effect only runs while the black hole is being approached.
- The heavy scenes (the pillars, the inside of the pillar, Earth, the galaxy, the black hole) are switched off
  outside the part of the journey where they appear.
