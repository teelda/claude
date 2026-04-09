#!/usr/bin/env python3
"""
Lovable-to-Figma — DOM-accurate converter (like html.to.design)
Reads actual computed styles from the rendered page and converts
each element directly to Figma nodes. No AI guessing.

Usage:
    python agent.py https://your-app.lovable.app
"""

import sys
import json
import asyncio
import os
import re
import math
import glob as _glob
from playwright.async_api import async_playwright

# ── Playwright extractor ─────────────────────────────────────────────────────

EXTRACTOR_JS = """
() => {
  const SKIP_TAGS = new Set(['script','style','noscript','meta','link','head','html']);
  const MIN_SIZE = 2;

  function rgba(css) {
    if (!css) return null;
    const m = css.match(/rgba?\\((\\d+),\\s*(\\d+),\\s*(\\d+)(?:,\\s*([\\d.]+))?/);
    if (!m) return null;
    const a = m[4] !== undefined ? parseFloat(m[4]) : 1;
    if (a < 0.03) return null;
    return { r: +m[1]/255, g: +m[2]/255, b: +m[3]/255, a };
  }

  function parseShadow(s) {
    const m = s.match(/rgba?\\([^)]+\\)/);
    if (!m) return null;
    const color = rgba(m[0]);
    const nums = s.replace(/rgba?\\([^)]+\\)/, '').match(/-?[\\d.]+px/g);
    if (!nums || nums.length < 3) return null;
    return {
      color,
      x: parseFloat(nums[0]),
      y: parseFloat(nums[1]),
      blur: parseFloat(nums[2]),
      spread: nums[3] ? parseFloat(nums[3]) : 0
    };
  }

  function capture(el) {
    const tag = el.tagName.toLowerCase();
    if (SKIP_TAGS.has(tag)) return null;

    const rect = el.getBoundingClientRect();
    if (rect.width < MIN_SIZE || rect.height < MIN_SIZE) return null;

    const cs = window.getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden') return null;
    if (parseFloat(cs.opacity) < 0.03) return null;

    const node = {
      tag,
      x: Math.round(rect.left + window.scrollX),
      y: Math.round(rect.top  + window.scrollY),
      w: Math.round(rect.width),
      h: Math.round(rect.height),
    };

    const bg = rgba(cs.backgroundColor);
    if (bg) node.bg = bg;

    if (cs.backgroundImage && cs.backgroundImage !== 'none') {
      node.bgImage = cs.backgroundImage.substring(0, 500);
    }

    if (tag === 'img' && el.currentSrc) node.imageSrc = el.currentSrc;

    const bw = parseFloat(cs.borderTopWidth);
    if (bw > 0) {
      const bc = rgba(cs.borderTopColor);
      if (bc) node.border = { color: bc, width: bw };
    }

    // All 4 corner radii individually
    const radii = [
      parseFloat(cs.borderTopLeftRadius),
      parseFloat(cs.borderTopRightRadius),
      parseFloat(cs.borderBottomRightRadius),
      parseFloat(cs.borderBottomLeftRadius),
    ];
    if (radii.some(r => r > 0)) node.radii = radii.map(r => Math.round(r));

    if (cs.boxShadow && cs.boxShadow !== 'none') {
      node.shadow = parseShadow(cs.boxShadow);
    }

    const op = parseFloat(cs.opacity);
    if (op < 1) node.opacity = op;

    // Clip content for overflow:hidden elements
    if (cs.overflow === 'hidden' || cs.overflowX === 'hidden' || cs.overflowY === 'hidden') {
      node.clipContent = true;
    }

    // Direct text only
    const text = Array.from(el.childNodes)
      .filter(n => n.nodeType === 3)
      .map(n => n.textContent.trim())
      .filter(Boolean)
      .join(' ')
      .trim();

    if (text) {
      node.text = text.substring(0, 300);
      node.fontSize   = Math.round(parseFloat(cs.fontSize));
      node.fontFamily = cs.fontFamily.split(',')[0].replace(/['"]/g,'').trim();
      node.fontStyle  = (() => {
        const w = parseInt(cs.fontWeight)||400;
        if(w>=800) return 'Extra Bold';
        if(w>=700) return 'Bold';
        if(w>=600) return 'Semi Bold';
        if(w>=500) return 'Medium';
        return 'Regular';
      })();
      node.lineHeight  = cs.lineHeight;
      node.letterSpace = cs.letterSpacing;
      node.textAlign   = cs.textAlign;
      const tc = rgba(cs.color);
      if (tc) node.textColor = tc;
    }

    const children = [];
    for (const child of el.children) {
      const c = capture(child);
      if (c) children.push(c);
    }
    if (children.length) node.children = children;

    return node;
  }

  window.scrollTo(0, 0);

  const fonts = [...new Set(
    Array.from(document.querySelectorAll('*'))
      .map(e => window.getComputedStyle(e).fontFamily.split(',')[0].replace(/['"]/g,'').trim())
      .filter(Boolean)
  )].slice(0, 15);

  return {
    title: document.title,
    width: Math.min(document.documentElement.scrollWidth, 390),
    height: document.documentElement.scrollHeight,
    fonts,
    tree: capture(document.body)
  };
}
"""

# ── Route discovery ─────────────────────────────────────────────────────────

ROUTE_EXTRACTOR_JS = """
async (baseUrl) => {
    const routes = new Set(['/']);

    // 1. Collect all <a href> links on the page
    document.querySelectorAll('a[href]').forEach(a => {
        const h = a.getAttribute('href');
        if (h && h.startsWith('/') && !h.startsWith('//')) {
            routes.add(h.split('?')[0].split('#')[0]);
        }
    });

    // 2. React Router fiber tree (v5 + v6)
    try {
        const root = document.getElementById('root') || document.querySelector('[data-reactroot]');
        function walkFiber(fiber, depth) {
            if (!fiber || depth > 80) return;
            try {
                const props = fiber.memoizedProps || {};
                const type = fiber.type;
                // Route path prop
                if (props.path && typeof props.path === 'string' && props.path.startsWith('/'))
                    routes.add(props.path.split('?')[0]);
                // Link/NavLink to prop
                if (props.to) {
                    const t = typeof props.to === 'string' ? props.to : props.to.pathname;
                    if (t && t.startsWith('/')) routes.add(t.split('?')[0]);
                }
                // href on element
                if (props.href && typeof props.href === 'string' && props.href.startsWith('/'))
                    routes.add(props.href.split('?')[0]);
            } catch(e) {}
            try { walkFiber(fiber.child, depth+1); } catch(e) {}
            try { walkFiber(fiber.sibling, depth+1); } catch(e) {}
        }
        const fiberKey = Object.keys(root).find(k => k.startsWith('__reactFiber') || k.startsWith('__reactInternalInstance'));
        if (fiberKey) walkFiber(root[fiberKey], 0);
    } catch(e) {}

    // 3. Scan ALL JS bundles with broader patterns
    try {
        const scripts = Array.from(document.scripts)
            .map(s => s.src)
            .filter(s => s && s.includes(location.origin));

        for (const src of scripts.slice(0, 8)) {
            try {
                const res = await fetch(src);
                const text = await res.text();

                // Pattern A: path/to/route = "/foo" or path:"/foo"
                for (const m of text.matchAll(/(?:path|to|route|href|navigate|push)\\s*[=:]\\s*["'\\`](\\/[a-zA-Z0-9/_:-]+)["'\\`]/g)) {
                    const p = m[1].split('?')[0];
                    if (p.length > 1 && p.length < 80 && !p.includes('*')) routes.add(p);
                }

                // Pattern B: standalone route-like strings in arrays/objects
                for (const m of text.matchAll(/["'\\`](\\/[a-z][a-z0-9-]*(?:\\/[a-z][a-z0-9-]*)*)["'\\`]/g)) {
                    const p = m[1];
                    if (p.length > 1 && p.length < 60 &&
                        !p.includes('.') && !p.includes('__') &&
                        !/^\\/(api|static|assets|images|fonts|icons)/.test(p)) {
                        routes.add(p);
                    }
                }

                // Pattern C: routes config array [{path:"...",element:...}]
                for (const m of text.matchAll(/\\{[^}]*path\\s*:\\s*["'\\`](\\/[a-zA-Z0-9/_:-]+)["'\\`]/g)) {
                    const p = m[1].split('?')[0];
                    if (p.length > 1 && !p.includes('*')) routes.add(p);
                }
            } catch(e) {}
        }
    } catch(e) {}

    return [...routes].sort();
}
"""

MODAL_TRIGGER_JS = """
async () => {
    const triggers = [];
    const seen = new Set();

    const candidates = Array.from(document.querySelectorAll(
        'button, [role=button], a[href="#"], a[href=""], ' +
        '[data-modal], [data-dialog], [data-drawer], ' +
        '[aria-haspopup], [aria-controls]'
    ));

    for (const el of candidates) {
        if (!el.offsetParent) continue;
        const r = el.getBoundingClientRect();
        if (r.width < 4 || r.height < 4) continue;
        const label = (el.textContent || el.getAttribute('aria-label') || el.getAttribute('title') || el.tagName).trim().substring(0, 60);
        const key = label + '|' + Math.round(r.x) + ',' + Math.round(r.y);
        if (seen.has(key)) continue;
        seen.add(key);
        triggers.push({ label, x: Math.round(r.x + r.width/2), y: Math.round(r.y + r.height/2) });
    }
    return triggers.slice(0, 60);
}
"""

SNAPSHOT_FIXED_JS = """
() => {
    const snap = new Set();
    for (const node of document.querySelectorAll('*')) {
        const cs = window.getComputedStyle(node);
        if (cs.position === 'fixed' || cs.position === 'absolute') {
            const r = node.getBoundingClientRect();
            if (r.width > 60 && r.height > 60) {
                snap.add(node.className + '|' + Math.round(r.top) + '|' + Math.round(r.height));
            }
        }
    }
    window.__modalBaseline = snap;
    return snap.size;
}
"""

HAS_MODAL_JS = """
() => {
    // 1. Named modal roles (most reliable)
    const named = '[role=dialog],[role=alertdialog],[data-radix-dialog-content],[aria-modal=true],[data-state=open]';
    for (const el of document.querySelectorAll(named)) {
        const r = el.getBoundingClientRect();
        if (r.width > 60 && r.height > 100) return true;
    }

    // 2. New fixed/absolute element that wasn't in baseline
    const baseline = window.__modalBaseline || new Set();
    for (const node of document.querySelectorAll('*')) {
        const cs = window.getComputedStyle(node);
        if (cs.position === 'fixed' || cs.position === 'absolute') {
            const r = node.getBoundingClientRect();
            if (r.width > 100 && r.height > 120) {
                const key = node.className + '|' + Math.round(r.top) + '|' + Math.round(r.height);
                if (!baseline.has(key)) return true;
            }
        }
    }
    return false;
}
"""

CLOSE_MODAL_JS = """
() => {
    document.dispatchEvent(new KeyboardEvent('keydown',{key:'Escape',bubbles:true}));
    const closeBtn = document.querySelector('[aria-label*=close i],[aria-label*=dismiss i],[data-dismiss],[class*=close],[class*=Close]');
    if (closeBtn) closeBtn.click();
}
"""

COLLECT_LINKS_JS = """
() => {
    const links = new Set();
    document.querySelectorAll('a[href]').forEach(a => {
        const h = a.getAttribute('href');
        if (h && h.startsWith('/') && !h.startsWith('//')) {
            links.add(h.split('?')[0].split('#')[0]);
        }
    });
    return [...links];
}
"""

IS_404_JS = """
() => {
    const body = document.body.innerText || '';
    return body.includes('404') || body.includes('Page not found') || body.includes('page not found') || body.includes('Not Found');
}
"""

MODAL_TRIGGER_BROAD_JS = """
async () => {
    const triggers = [];
    const seen = new Set();

    const all = Array.from(document.querySelectorAll(
        'button, [role=button], [role=tab], input[type=button], input[type=submit]'
    ));

    for (const el of all) {
        if (!el.offsetParent) continue;
        const r = el.getBoundingClientRect();
        if (r.width < 4 || r.height < 4) continue;
        const isNav = el.closest('nav, [role=navigation], [role=tablist]');
        const label = (el.textContent || el.getAttribute('aria-label') || '').trim().substring(0, 60);
        const key = label + '|' + Math.round(r.x) + ',' + Math.round(r.y);
        if (seen.has(key)) continue;
        seen.add(key);
        triggers.push({ label, x: Math.round(r.x + r.width/2), y: Math.round(r.y + r.height/2), isNav: !!isNav });
    }
    return triggers.slice(0, 80);
}
"""

# Common auth / onboarding routes to probe
AUTH_ROUTES = [
    "/login", "/signin", "/sign-in", "/auth", "/auth/login",
    "/register", "/signup", "/sign-up", "/onboarding",
    "/welcome", "/forgot-password", "/reset-password",
]


async def discover_all_routes(page, base_url: str) -> list:
    print("  🔍 Discovering routes (bundle scan + fiber tree)...")
    found = set()

    try:
        routes = await page.evaluate(ROUTE_EXTRACTOR_JS, base_url)
        for r in routes:
            if re.match(r'^/[a-zA-Z0-9/_:-]*$', r) and len(r) < 80:
                found.add(r)
    except Exception as e:
        print(f"  ⚠️  Static discovery failed: {e}")

    clean = sorted(found) if found else ["/"]
    print(f"  Found {len(clean)} routes: {clean}")
    return clean


# ── Image helpers ─────────────────────────────────────────────────────────────

def collect_image_urls(tree: dict) -> list:
    """Recursively collect all image URLs from the DOM tree."""
    urls = []
    if not tree:
        return urls
    if tree.get("imageSrc"):
        urls.append(tree["imageSrc"])
    # Also extract URLs from CSS background-image: url(...)
    if tree.get("bgImage"):
        m = re.match(r'url\(["\']?([^"\')\s]+)["\']?\)', tree["bgImage"])
        if m:
            urls.append(m.group(1))
    for child in tree.get("children") or []:
        urls.extend(collect_image_urls(child))
    # Deduplicate preserving order
    seen = set()
    result = []
    for u in urls:
        if u not in seen:
            seen.add(u)
            result.append(u)
    return result


async def fetch_image_base64(page, url: str) -> str | None:
    """Fetch an image as base64 from within the browser context (respects auth/cookies)."""
    try:
        result = await page.evaluate("""
            async (url) => {
                try {
                    const resp = await fetch(url);
                    if (!resp.ok) return null;
                    const blob = await resp.blob();
                    // Skip very large images (> 400KB)
                    if (blob.size > 400000) return null;
                    return new Promise(resolve => {
                        const reader = new FileReader();
                        reader.onload = () => resolve(reader.result);
                        reader.onerror = () => resolve(null);
                        reader.readAsDataURL(blob);
                    });
                } catch(e) { return null; }
            }
        """, url)
        if result and isinstance(result, str) and ',' in result:
            return result.split(',', 1)[1]  # strip "data:image/...;base64," prefix
    except Exception:
        pass
    return None


# ── Playwright helpers ───────────────────────────────────────────────────────

def find_chrome():
    base = os.path.expanduser("~/Library/Caches/ms-playwright")
    if not os.path.exists(base):
        base = os.path.expanduser("~/.cache/ms-playwright")
    for pat in [
        f"{base}/chromium-*/chrome-mac-arm64/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing",
        f"{base}/chromium-*/chrome-mac-x64/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing",
        f"{base}/chromium-*/chrome-linux-x64/chrome",
    ]:
        hits = _glob.glob(pat)
        if hits:
            return hits[0]
    return None


async def wait_for_render(page):
    try:
        await page.wait_for_function(
            """() => {
                const els = document.querySelectorAll('div,section,main,header,nav');
                for (const el of els) {
                    const r = el.getBoundingClientRect();
                    if (r.width > 100 && r.height > 50) return true;
                }
                return false;
            }""",
            timeout=15000
        )
    except Exception:
        pass
    await page.wait_for_timeout(2500)
    await page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
    await page.wait_for_timeout(600)
    await page.evaluate("window.scrollTo(0, 0)")
    await page.wait_for_timeout(400)


async def capture_screen(page, label: str, shot_path: str) -> dict:
    """Capture current page state as a screen dict, including images."""
    await page.screenshot(path=shot_path, full_page=True)
    data = await page.evaluate(EXTRACTOR_JS)
    data["route"] = label
    data["shotPath"] = shot_path

    # Fetch all images referenced in the DOM tree (within-browser fetch, respects auth)
    img_urls = collect_image_urls(data.get("tree") or {})
    images = {}
    for url in img_urls[:25]:  # cap at 25 images per screen to keep JS size reasonable
        b64 = await fetch_image_base64(page, url)
        if b64:
            images[url] = b64
    data["images"] = images

    n = json.dumps(data.get("tree") or {}).count('"tag"')
    print(f"     → {n} elements, {len(images)} images, screenshot: {shot_path}")
    return data


async def capture_all(base_url: str) -> list:
    from urllib.parse import urlparse
    parsed = urlparse(base_url)
    origin = f"{parsed.scheme}://{parsed.netloc}"

    # ── Clean up previews from previous runs for a fresh sequential numbering ──
    old_previews = _glob.glob("preview_*.png")
    if old_previews:
        print(f"  🧹 Removing {len(old_previews)} old preview files...")
        for f in old_previews:
            os.remove(f)

    exe = find_chrome()
    kwargs = {"executable_path": exe} if exe else {}

    screens = []
    screen_idx = [0]   # mutable counter
    visited_routes = set()

    def next_shot(label: str) -> str:
        idx = screen_idx[0]
        screen_idx[0] += 1
        safe = re.sub(r'[^\w-]', '_', label.strip("/") or "root")[:40]
        return f"preview_{idx:02d}_{safe}.png"

    captured_final_urls = set()   # deduplicate by final URL after redirects
    captured_fingerprints = set() # deduplicate by content fingerprint

    async def goto_and_capture(page, route: str, label: str = None):
        """Navigate to a route and capture it. Returns screen dict or None."""
        if route in visited_routes:
            return None
        visited_routes.add(route)
        nav_url = origin + route
        label = label or route
        print(f"  Capturing {nav_url}  [{label}]")
        try:
            try:
                await page.goto(nav_url, wait_until="networkidle", timeout=30000)
            except Exception:
                await page.goto(nav_url, wait_until="domcontentloaded", timeout=20000)
            await wait_for_render(page)

            # Skip 404 pages
            is_404 = await page.evaluate(IS_404_JS)
            if is_404:
                print(f"     ↳ 404, skipping")
                return None

            # Deduplicate by final URL (catches redirects to already-captured screens)
            final_url = page.url.rstrip('/')
            if final_url in captured_final_urls:
                print(f"     ↳ redirect duplicate ({final_url}), skipping")
                return None
            captured_final_urls.add(final_url)

            # Deduplicate by content fingerprint (same DOM = same screen)
            fingerprint = await page.evaluate("""() => {
                const h1s = Array.from(document.querySelectorAll('h1,h2,[class*=title],[class*=heading]'))
                             .map(e => e.textContent.trim()).join('|').substring(0, 120);
                const elCount = document.querySelectorAll('div,section,main,nav,button,input').length;
                return elCount + '|' + h1s;
            }""")
            if fingerprint in captured_fingerprints:
                print(f"     ↳ content duplicate, skipping")
                return None
            captured_fingerprints.add(fingerprint)

            shot = next_shot(label)
            return await capture_screen(page, label, shot)
        except Exception as e:
            print(f"     ⚠️  Failed: {e}")
            return None

    async with async_playwright() as pw:
        browser = await pw.chromium.launch(**kwargs)
        context = await browser.new_context(viewport={"width": 390, "height": 844})

        # ── Inject prototype-access bypass into sessionStorage ────────────
        await context.add_init_script("""
            Object.defineProperty(window, '_protoBypass', { value: true });
            const _origSS = window.sessionStorage;
            try { sessionStorage.setItem('prototype-access', 'true'); } catch(e) {}
        """)

        page = await context.new_page()

        # ── Phase 1: Load home, set session cookie, discover routes ──────
        print(f"\n  Loading {base_url} ...")
        await page.goto(base_url, wait_until="networkidle", timeout=30000)

        # Inject prototype-access after load (belt + suspenders)
        await page.evaluate("sessionStorage.setItem('prototype-access','true')")

        # If caller passed session cookies via environment, inject them
        session_id = os.environ.get("LOVABLE_SESSION_ID", "")
        if session_id:
            await context.add_cookies([{
                "name": "session-id",
                "value": session_id,
                "domain": parsed.netloc,
                "path": "/",
            }])
            print(f"  🍪 Injected session-id cookie")

        await wait_for_render(page)
        routes = await discover_all_routes(page, origin)

        # ── Expand dynamic routes to concrete paths with placeholder IDs ──
        expanded = []
        for r in routes:
            if ':' in r:
                # Replace :param segments with placeholder "1"
                concrete = re.sub(r':[^/]+', '1', r)
                expanded.append(concrete)
            else:
                expanded.append(r)
        routes = list(dict.fromkeys(expanded))  # deduplicate preserving order

        # ── Phase 3: Capture all URL routes ──────────────────────────────
        print(f"\n  📸 Capturing {len(routes)} URL routes...")
        for route in routes:
            s = await goto_and_capture(page, route)
            if s:
                screens.append(s)
                try:
                    sub_links = await page.evaluate(COLLECT_LINKS_JS)
                    for lnk in sub_links:
                        if lnk not in visited_routes and re.match(r'^/[a-zA-Z0-9/_:-]*$', lnk):
                            routes.append(lnk)
                except Exception:
                    pass

        # ── Phase 4: Capture modals/overlays on each main route ──────────
        print("\n  🪟 Capturing modals & overlays...")
        main_routes = [r for r in visited_routes]

        for base_route in main_routes:
            try:
                nav_url = origin + base_route
                await page.goto(nav_url, wait_until="networkidle", timeout=20000)
                await wait_for_render(page)

                is_404 = await page.evaluate(IS_404_JS)
                if is_404:
                    continue

                await page.evaluate(SNAPSHOT_FIXED_JS)
                triggers = await page.evaluate(MODAL_TRIGGER_BROAD_JS)
                if not triggers:
                    continue

                print(f"  → {base_route}: testing {len(triggers)} buttons for modals...")

                for trig in triggers:
                    label = trig.get("label", "btn")
                    tx, ty = trig.get("x", 0), trig.get("y", 0)
                    if trig.get("isNav"):
                        continue
                    try:
                        url_before = page.url
                        await page.evaluate(SNAPSHOT_FIXED_JS)
                        await page.mouse.click(tx, ty)
                        await page.wait_for_timeout(900)

                        if page.url.rstrip('/') != url_before.rstrip('/'):
                            await page.goto(nav_url, wait_until="domcontentloaded", timeout=20000)
                            await wait_for_render(page)
                            continue

                        has_modal = await page.evaluate(HAS_MODAL_JS)
                        if has_modal:
                            modal_key = f"{base_route}|{label[:40]}"
                            if modal_key not in visited_routes:
                                visited_routes.add(modal_key)
                                safe_label = re.sub(r'[^\w-]', '_', label[:25])
                                safe_route = base_route.strip('/').replace('/', '_') or 'root'
                                print(f"     Modal found: [{label[:40]}]")
                                shot = next_shot(f"modal_{safe_route}_{safe_label}")
                                s = await capture_screen(page, modal_key, shot)
                                screens.append(s)

                        await page.evaluate(CLOSE_MODAL_JS)
                        await page.wait_for_timeout(500)

                        if page.url.rstrip('/') != nav_url.rstrip('/'):
                            await page.goto(nav_url, wait_until="networkidle", timeout=20000)
                            await wait_for_render(page)

                    except Exception:
                        try:
                            await page.goto(nav_url, wait_until="networkidle", timeout=20000)
                            await wait_for_render(page)
                        except Exception:
                            break

            except Exception as e:
                print(f"     ⚠️  Modal scan failed on {base_route}: {e}")

        await browser.close()

    print(f"\n  Total screens captured: {len(screens)}")
    return screens


# ── DOM → Figma code converter ───────────────────────────────────────────────

class FigmaWriter:
    def __init__(self, screen_index=0, images=None):
        self._lines = []
        self._idx = 0
        self._fonts = set()
        self._prefix = f"s{screen_index}_"
        self._images = images or {}   # url → base64 string

    def _var(self):
        v = f"{self._prefix}n{self._idx}"
        self._idx += 1
        return v

    def _c(self, c):
        if not c:
            return "{r:0,g:0,b:0,a:1}"
        a = c.get("a", 1)
        return f"{{r:{c['r']:.3f},g:{c['g']:.3f},b:{c['b']:.3f},a:{a:.3f}}}"

    def _fill(self, c):
        return f"[{{type:'SOLID',color:{{r:{c['r']:.3f},g:{c['g']:.3f},b:{c['b']:.3f}}},opacity:{c.get('a',1):.3f}}}]"

    def _shadow(self, s):
        if not s or not s.get("color"):
            return None
        c = s["color"]
        return (f"[{{type:'DROP_SHADOW',color:{self._c(c)},"
                f"offset:{{x:{s['x']},y:{s['y']}}},radius:{s['blur']},"
                f"spread:{s.get('spread',0)},visible:true,blendMode:'NORMAL'}}]")

    def emit(self, line):
        self._lines.append(line)

    def need_font(self, family, style):
        self._fonts.add((family, style))

    # ── Gradient parsing ──────────────────────────────────────────────────────

    def _split_gradient_args(self, args: str) -> list:
        """Split gradient args by top-level commas (respecting nested parens)."""
        parts, depth, current = [], 0, []
        for ch in args:
            if ch == '(':
                depth += 1
                current.append(ch)
            elif ch == ')':
                depth -= 1
                current.append(ch)
            elif ch == ',' and depth == 0:
                parts.append(''.join(current).strip())
                current = []
            else:
                current.append(ch)
        if current:
            parts.append(''.join(current).strip())
        return parts

    def _rgba_from_str(self, s: str) -> dict | None:
        """Parse a CSS color string to {r,g,b,a} dict."""
        s = s.strip()
        m = re.match(r'rgba?\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*(?:,\s*([\d.]+))?\s*\)', s)
        if m:
            a = float(m.group(4)) if m.group(4) is not None else 1.0
            return {"r": int(m.group(1))/255, "g": int(m.group(2))/255,
                    "b": int(m.group(3))/255, "a": a}
        m = re.match(r'#([0-9a-fA-F]{8})$', s)
        if m:
            h = m.group(1)
            return {"r": int(h[0:2],16)/255, "g": int(h[2:4],16)/255,
                    "b": int(h[4:6],16)/255, "a": int(h[6:8],16)/255}
        m = re.match(r'#([0-9a-fA-F]{6})$', s)
        if m:
            h = m.group(1)
            return {"r": int(h[0:2],16)/255, "g": int(h[2:4],16)/255,
                    "b": int(h[4:6],16)/255, "a": 1.0}
        m = re.match(r'#([0-9a-fA-F]{3})$', s)
        if m:
            h = m.group(1)
            return {"r": int(h[0]+h[0],16)/255, "g": int(h[1]+h[1],16)/255,
                    "b": int(h[2]+h[2],16)/255, "a": 1.0}
        return None

    def _parse_color_stop(self, s: str):
        """Parse a gradient color stop. Returns (color_dict_or_None, position_or_None)."""
        s = s.strip()
        pos = None
        pct_m = re.search(r'([\d.]+)%\s*$', s)
        if pct_m:
            pos = float(pct_m.group(1)) / 100.0
            s = s[:pct_m.start()].strip()
        color = self._rgba_from_str(s)
        return color, pos

    def _linear_gradient_fill(self, args: str) -> str | None:
        """Parse linear-gradient(...) args into a Figma GRADIENT_LINEAR fill JS snippet."""
        parts = self._split_gradient_args(args)
        if not parts:
            return None

        # Determine direction
        first = parts[0].strip().lower()
        first_color, _ = self._parse_color_stop(parts[0])

        if first_color is not None:
            # No direction token — CSS default is "to bottom" = 180deg
            angle_deg = 180.0
            stop_parts = parts
        elif first.startswith('to '):
            dir_map = {
                'to top': 0, 'to right': 90, 'to bottom': 180, 'to left': 270,
                'to top right': 45,   'to right top': 45,
                'to bottom right': 135, 'to right bottom': 135,
                'to bottom left': 225,  'to left bottom': 225,
                'to top left': 315,     'to left top': 315,
            }
            angle_deg = dir_map.get(first, 180)
            stop_parts = parts[1:]
        else:
            angle_m = re.match(r'([\d.]+)(deg|turn|rad)', first)
            if angle_m:
                val, unit = float(angle_m.group(1)), angle_m.group(2)
                angle_deg = val if unit == 'deg' else val * 360 if unit == 'turn' else math.degrees(val)
            else:
                angle_deg = 180.0
            stop_parts = parts[1:]

        # Gradient direction vector (CSS: 0deg = to top, 90deg = to right)
        rad = math.radians(angle_deg)
        dx = math.sin(rad)
        dy = -math.cos(rad)

        # Handles centred at (0.5, 0.5), spanning ±0.5 in gradient direction
        sx, sy = 0.5 - dx * 0.5, 0.5 - dy * 0.5
        ex, ey = 0.5 + dx * 0.5, 0.5 + dy * 0.5

        # Figma gradientTransform: [[a, b, c], [d, e, f]]
        # such that start = (c, f) and end = (a+c, d+f)
        a, d = ex - sx, ey - sy   # gradient axis
        b, e = -dy, dx            # perpendicular (normalised)
        transform = f"[[{a:.4f},{b:.4f},{sx:.4f}],[{d:.4f},{e:.4f},{sy:.4f}]]"

        # Parse color stops
        stops = []
        for i, sp in enumerate(stop_parts):
            color, pos = self._parse_color_stop(sp)
            if color is None:
                continue
            if pos is None:
                pos = i / max(len(stop_parts) - 1, 1)
            stops.append((pos, color))

        if len(stops) < 2:
            return None

        stops_js = ",".join(
            f"{{position:{p:.4f},color:{{r:{c['r']:.3f},g:{c['g']:.3f},b:{c['b']:.3f},a:{c.get('a',1):.3f}}}}}"
            for p, c in stops
        )
        return f"{{type:'GRADIENT_LINEAR',gradientTransform:{transform},gradientStops:[{stops_js}]}}"

    def _parse_css_gradient(self, bg_image: str) -> str | None:
        """Try to convert a CSS background-image gradient string to Figma fill JS."""
        if not bg_image:
            return None
        lin_m = re.match(r'linear-gradient\((.+)\)$', bg_image.strip(), re.DOTALL)
        if lin_m:
            return self._linear_gradient_fill(lin_m.group(1))
        return None

    # ── Node property emitters ────────────────────────────────────────────────

    def _apply_fills(self, v: str, node: dict):
        """Emit fill statements: image > gradient > solid colour > empty."""
        img_url = node.get("imageSrc") or ""
        bg_img  = node.get("bgImage", "")

        # 1. <img> element or CSS background-image: url(...)
        resolved_url = img_url
        if not resolved_url and bg_img:
            url_m = re.match(r'url\(["\']?([^"\')\s]+)["\']?\)', bg_img)
            if url_m:
                resolved_url = url_m.group(1)

        if resolved_url and resolved_url in self._images:
            b64 = self._images[resolved_url]
            img_v = self._var()
            self.emit(
                f"const {img_v}=figma.createImage(b64toBytes({json.dumps(b64)})).hash;"
            )
            self.emit(f"{v}.fills=[{{type:'IMAGE',imageHash:{img_v},scaleMode:'FILL'}}];")
            return

        # 2. CSS gradient
        if bg_img and "gradient" in bg_img:
            grad = self._parse_css_gradient(bg_img)
            if grad:
                self.emit(f"{v}.fills=[{grad}];")
                return

        # 3. Solid background colour
        if node.get("bg"):
            self.emit(f"{v}.fills={self._fill(node['bg'])};")
            return

        self.emit(f"{v}.fills=[];")

    def _apply_radii(self, v: str, node: dict):
        """Emit corner-radius statements for all four corners."""
        if node.get("radii"):
            r = node["radii"]
            if len(set(r)) == 1:
                self.emit(f"{v}.cornerRadius={r[0]};")
            else:
                self.emit(f"{v}.topLeftRadius={r[0]};")
                self.emit(f"{v}.topRightRadius={r[1]};")
                self.emit(f"{v}.bottomRightRadius={r[2]};")
                self.emit(f"{v}.bottomLeftRadius={r[3]};")

    def _apply_stroke(self, v: str, node: dict):
        if node.get("border"):
            b = node["border"]
            self.emit(f"{v}.strokes={self._fill(b['color'])};")
            self.emit(f"{v}.strokeWeight={b['width']};{v}.strokeAlign='INSIDE';")

    def _apply_shadow(self, v: str, node: dict):
        if node.get("shadow"):
            s = self._shadow(node["shadow"])
            if s:
                self.emit(f"{v}.effects={s};")

    def _apply_opacity(self, v: str, node: dict):
        if node.get("opacity") is not None:
            self.emit(f"{v}.opacity={node['opacity']:.3f};")

    def _emit_text(self, node: dict, parent: str, ox: int = 0, oy: int = 0):
        """Emit a Figma text node. ox/oy are the parent container's absolute origin."""
        fam = node.get("fontFamily", "Inter")
        sty = node.get("fontStyle", "Regular")
        self.need_font(fam, sty)
        v = self._var()
        safe_text = json.dumps(node["text"])
        x = node["x"] - ox
        y = node["y"] - oy
        w, h = node["w"], node["h"]

        self.emit(f"const {v}=figma.createText();")
        self.emit(f"{v}.x={x};{v}.y={y};{v}.resize({max(w,1)},{max(h,1)});")
        self.emit(f"{v}.textAutoResize='HEIGHT';")
        self.emit(f"{v}.fontName=safeFontName({json.dumps(fam)},{json.dumps(sty)});")
        self.emit(f"{v}.characters={safe_text};")

        if node.get("fontSize"):
            self.emit(f"{v}.fontSize={node['fontSize']};")
        if node.get("textColor"):
            self.emit(f"{v}.fills={self._fill(node['textColor'])};")
        if node.get("textAlign") in ("center", "right"):
            self.emit(f"{v}.textAlignHorizontal='{node['textAlign'].upper()}';")

        # Letter spacing
        ls = node.get("letterSpace", "")
        if ls and ls not in ("normal", "0px"):
            m = re.match(r'([-\d.]+)(px|em)', ls)
            if m:
                val, unit = float(m.group(1)), m.group(2)
                if unit == 'em':
                    self.emit(f"{v}.letterSpacing={{value:{val*100:.2f},unit:'PERCENT'}};")
                else:
                    self.emit(f"{v}.letterSpacing={{value:{val:.2f},unit:'PIXELS'}};")

        # Line height
        lh = node.get("lineHeight", "")
        if lh and lh != "normal":
            m = re.match(r'([\d.]+)(px|%)', lh)
            if m:
                val, unit = float(m.group(1)), m.group(2)
                lh_unit = 'PERCENT' if unit == '%' else 'PIXELS'
                self.emit(f"{v}.lineHeight={{value:{val:.1f},unit:'{lh_unit}'}};")

        self._apply_opacity(v, node)
        self.emit(f"{parent}.appendChild({v});")

    # ── Tree walker ───────────────────────────────────────────────────────────

    def walk(self, node, parent, ox=0, oy=0):
        """
        Recursively emit Figma nodes.
        ox, oy: absolute pixel origin of the parent container
                (used to convert absolute DOM coords to frame-relative coords).
        """
        if not node:
            return

        x = node["x"] - ox
        y = node["y"] - oy
        w, h = node["w"], node["h"]

        has_visual = (node.get("bg") or node.get("border") or node.get("radii")
                      or node.get("shadow") or node.get("bgImage") or node.get("imageSrc"))
        has_text    = bool(node.get("text") and node.get("textColor"))
        has_children = bool(node.get("children"))
        use_frame   = node.get("clipContent") and has_children

        if use_frame:
            # ── Clipping frame (overflow:hidden container) ────────────────
            v = self._var()
            self.emit(f"const {v}=figma.createFrame();")
            self.emit(f"{v}.x={x};{v}.y={y};{v}.resize({max(w,1)},{max(h,1)});")
            self.emit(f"{v}.clipsContent=true;")
            self._apply_fills(v, node)
            self._apply_radii(v, node)
            self._apply_stroke(v, node)
            self._apply_shadow(v, node)
            self._apply_opacity(v, node)
            self.emit(f"{parent}.appendChild({v});")

            # Text on this element (relative to the frame)
            if has_text:
                self._emit_text(node, v, ox=node["x"], oy=node["y"])

            # Children are positioned relative to this frame
            for child in node.get("children") or []:
                self.walk(child, v, ox=node["x"], oy=node["y"])
            return

        # ── Non-clipping: background rect + text, both at adjusted coords ──
        if has_visual:
            v = self._var()
            self.emit(f"const {v}=figma.createRectangle();")
            self.emit(f"{v}.x={x};{v}.y={y};{v}.resize({max(w,1)},{max(h,1)});")
            self._apply_fills(v, node)
            self._apply_radii(v, node)
            self._apply_stroke(v, node)
            self._apply_shadow(v, node)
            self._apply_opacity(v, node)
            self.emit(f"{parent}.appendChild({v});")

        if has_text:
            self._emit_text(node, parent, ox=ox, oy=oy)

        for child in node.get("children") or []:
            self.walk(child, parent, ox=ox, oy=oy)

    # ── Screen / plugin builders ──────────────────────────────────────────────

    def screen_to_code(self, screen: dict, frame_var: str, x_offset: int) -> list:
        route = screen.get("route", "/")
        w = min(screen.get("width", 390), 390)
        h = screen.get("height", 844)
        name = json.dumps(route or "/")

        lines = [
            f"// ── Screen: {route} ──────────────────",
            f"const {frame_var}=figma.createFrame();",
            f"{frame_var}.name={name};",
            f"{frame_var}.resize({w},{h});",
            f"{frame_var}.x={x_offset};{frame_var}.y=0;",
            f"{frame_var}.clipsContent=true;",
            f"{frame_var}.fills=[{{type:'SOLID',color:{{r:1,g:1,b:1}}}}];",
            f"figma.currentPage.appendChild({frame_var});",
        ]
        self._lines = lines
        tree = screen.get("tree")
        if tree:
            # Use the body element's absolute origin as the coordinate offset,
            # so all child positions are relative to the body's top-left (not the viewport).
            self.walk(tree, frame_var, ox=tree.get("x", 0), oy=tree.get("y", 0))
        return self._lines[:]

    def build_plugin(self, screens: list) -> str:
        frame_vars = [f"frame_{i}" for i in range(len(screens))]
        gap = 60
        frame_width = 390

        all_lines = []
        for i, screen in enumerate(screens):
            x_off = i * (frame_width + gap)
            w = FigmaWriter(screen_index=i, images=screen.get("images", {}))
            block = w.screen_to_code(screen, frame_vars[i], x_off)
            for fam, sty in w._fonts:
                self._fonts.add((fam, sty))
            all_lines.append("\n".join(block))

        # Font loading — Inter always first (guaranteed available), custom fonts try/catch
        font_loads = []
        seen = set()
        for sty in ["Regular", "Medium", "Semi Bold", "Bold", "Extra Bold"]:
            font_loads.append(
                f"  await figma.loadFontAsync({{family:\"Inter\",style:{json.dumps(sty)}}});"
            )
            seen.add(("Inter", sty))

        for fam, sty in self._fonts:
            key = (fam, sty)
            if key not in seen:
                seen.add(key)
                k = json.dumps(fam + '|' + sty)
                font_loads.append(
                    f"  await figma.loadFontAsync({{family:{json.dumps(fam)},style:{json.dumps(sty)}}})"
                    f".catch(()=>{{ loadedFonts[{k}]=false; }});"
                )

        zoom_targets = "[" + ",".join(frame_vars) + "]"

        preamble = """\
const loadedFonts = {};
function safeFontName(family, style) {
  if (loadedFonts[family+'|'+style] === false) return {family:"Inter",style:"Regular"};
  return {family, style};
}
function b64toBytes(s){
  const t='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/';
  s=s.replace(/[^A-Za-z0-9+/]/g,'');
  const out=[];let bc=0,bl=0;
  for(let i=0;i<s.length;i++){bc=(bc<<6)|t.indexOf(s[i]);bl+=6;if(bl>=8){bl-=8;out.push((bc>>bl)&0xff);}}
  return new Uint8Array(out);
}"""

        parts = ["(async () => {", preamble, "\n".join(font_loads), ""]
        parts.extend(all_lines)
        parts.append(f"\nfigma.viewport.scrollAndZoomIntoView({zoom_targets});")
        parts.append(f'figma.closePlugin("Done — {len(screens)} screens");')
        parts.append("})();")
        return "\n".join(parts)


# ── Entry point ──────────────────────────────────────────────────────────────

def main():
    if len(sys.argv) < 2:
        print("Usage: python agent.py <url>")
        sys.exit(1)

    url = sys.argv[1]
    print(f"\n🚀 Discovering and capturing all screens from {url}\n")

    screens = asyncio.run(capture_all(url))

    if not screens:
        print("❌ No screens captured.")
        sys.exit(1)

    print(f"\n⚙️  Converting DOM → Figma code...")
    writer = FigmaWriter()
    code = writer.build_plugin(screens)

    out = "figma-hifi-plugin"
    os.makedirs(out, exist_ok=True)

    with open(f"{out}/code.js", "w") as f:
        f.write(code)

    manifest = {
        "name": "Hi-Fi from Lovable",
        "id": "lovable-hifi-agent",
        "api": "1.0.0",
        "main": "code.js",
        "editorType": ["figma"],
    }
    with open(f"{out}/manifest.json", "w") as f:
        json.dump(manifest, f, indent=2)

    total = code.count("figma.create")
    print(f"✅ Done — {total} Figma nodes across {len(screens)} screens")
    print(f"   Plugin: {out}/manifest.json")
    print("""
┌──────────────────────────────────────────────────┐
│  In Figma: Plugins → Development → Run plugin    │
└──────────────────────────────────────────────────┘
""")


if __name__ == "__main__":
    main()
