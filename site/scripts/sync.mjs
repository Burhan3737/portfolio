// Turns the single-file concept (concepts/voyage.html) into a buildable app:
//   index.html   the page, without the CDN import map or the Google Fonts link
//   src/main.js  the scene script, importing three and the fonts from npm
// The concept file stays the one place to edit; run `npm run build` after changing it.
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const root = resolve(here, '..');
const srcPath = resolve(root, '../concepts/voyage.html');
let src;
try { src = readFileSync(srcPath, 'utf8'); }
catch (e) { throw new Error(`cannot read ${srcPath}. The build needs the whole repository: on Vercel, leave Root Directory empty, or turn on "Include files outside the root directory in the Build Step".`); }

const open = '<script type="module">';
const start = src.indexOf(open), end = src.indexOf('</script>', start);
if (start < 0 || end < 0) throw new Error('could not find the module script in voyage.html');
let js = src.slice(start + open.length, end);
let html = src.slice(0, start) + '<script type="module" src="/src/main.js"></script>' + src.slice(end + '</script>'.length);

// no import map: Vite resolves 'three' and 'three/addons/...' from node_modules
html = html.replace(/<script type="importmap">[\s\S]*?<\/script>\s*/, '');
// fonts are bundled from @fontsource instead of fetched from Google
html = html.replace(/<link rel="preconnect" href="https:\/\/fonts\.(googleapis|gstatic)\.com"[^>]*>\s*/g, '');
html = html.replace(/<link href="https:\/\/fonts\.googleapis\.com[^>]*>\s*/, '');
// the concept-gallery link has no target in the deployed site
html = html.replace(/<a class="concept-tag"[^>]*>[^<]*<\/a>\s*/, '');
// search and sharing. Link previews (LinkedIn, Slack, WhatsApp, X) need the image as a full URL, so the site's
// address comes from SITE_URL if set, otherwise from the host's own build variables (Vercel, Cloudflare Pages).
const site = (process.env.SITE_URL
  || (process.env.VERCEL_PROJECT_PRODUCTION_URL && 'https://' + process.env.VERCEL_PROJECT_PRODUCTION_URL)
  || process.env.CF_PAGES_URL || '').replace(/\/$/, '');
if (!site) console.warn('SITE_URL is not set: link previews need it to find og.jpg (fine for local builds)');
const desc = 'Software engineer. A journey from a first calculator program to rail inspection software and a Master of Applied Computing in Waterloo.';
const title = 'Burhan Tahir, Software Engineer';
html = html.replace('</title>', `</title>
<meta name="description" content="${desc}">
<meta name="theme-color" content="#020309">
<meta property="og:type" content="website">
<meta property="og:title" content="${title}">
<meta property="og:description" content="${desc}">
${site ? `<meta property="og:url" content="${site}/">\n` : ''}<meta property="og:image" content="${site}/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="The initials BT beside a spiral galaxy">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="${title}">
<meta name="twitter:description" content="${desc}">
<meta name="twitter:image" content="${site}/og.jpg">`);

const fonts = [
  "import '@fontsource/cormorant-garamond/latin-300.css';",
  "import '@fontsource/cormorant-garamond/latin-300-italic.css';",
  "import '@fontsource/cormorant-garamond/latin-500.css';",
  "import '@fontsource/cormorant-garamond/latin-500-italic.css';",
  "import '@fontsource/vt323/latin-400.css';",
].join('\n');
js = fonts + '\n' + js;
// Earth textures are served from this site, already reduced to the size the page samples them at
js = js.replace(/const TEX = '[^']*';/, "const TEX = '/textures/';");
js = js.replace("'earth_specular_2048.jpg'", "'earth_specular.jpg'").replace("'earth_lights_2048.png'", "'earth_lights.png'");
if (js.includes('cdn.jsdelivr')) throw new Error('a CDN URL is still in the script');

mkdirSync(resolve(root, 'src'), { recursive: true });
writeFileSync(resolve(root, 'index.html'), html);
writeFileSync(resolve(root, 'src/main.js'), js);
console.log('synced voyage.html -> index.html + src/main.js');
