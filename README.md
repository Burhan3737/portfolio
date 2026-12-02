# Portfolio of Muhammad Burhan Tahir

**Live: [mburhantahir.vercel.app](https://mburhantahir.vercel.app)**

A portfolio told as one scroll through space. It starts with my name written in stars,
which collapses into a Big Bang. From there the scroll moves through a star nursery,
my internship and my job in rail inspection software, past Earth seen as a pale blue dot,
and out to the Milky Way. It ends at the black hole at the galaxy's centre, where each
side project is a star in orbit.

Built with [three.js](https://threejs.org) and custom WebGL shaders, bundled with
[Vite](https://vite.dev), and deployed on [Vercel](https://vercel.com).

## Run it locally

```sh
cd site
npm ci
npm run dev      # development server
npm run build    # production build in site/dist
```

You can also open `concepts/voyage.html` directly in a browser. That version loads
three.js and the fonts from a CDN, so it needs an internet connection.

## How it is put together

- `concepts/voyage.html` is the whole page: markup, styles and the scene script. Edit this file.
- `site/scripts/sync.mjs` turns it into a Vite app. It swaps the CDN imports for npm packages,
  serves the Earth textures locally and adds the link-preview tags.
- `site/public` holds the textures and the link-preview image.
- `vercel.json` tells Vercel how to build and how long to cache files.

More detail is in [DEPLOY.md](DEPLOY.md) (hosting and performance) and
[DESIGN_CONCEPTS.md](DESIGN_CONCEPTS.md) (what each part of the journey is and why).
