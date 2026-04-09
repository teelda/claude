# Wowzi Design System
## Adapted from Wise Design Language

---

## 1. Visual Theme & Atmosphere

Wowzi is a bold, trust-forward fintech brand built on a deep navy foundation. Where Wise uses lime-green on warm white, Wowzi uses vibrant teal on deep navy — projecting depth, energy, and modernity. The palette signals authority without corporate coldness.

The design operates in two modes:
- **Light canvas**: White (`#FFFFFF`) or off-white (`#F4F6FB`) background with Deep Navy (`#0D1C4A`) text and Teal (`#00D4BC`) accents
- **Dark canvas**: Deep Navy (`#0D1C4A`) background with white text and Teal accents — used for hero sections (à la Lemfi)

**Figtree Black** (weight 900) handles all display — a rounded geometric sans that feels bold but approachable. It replaces Wise Sans. **Inter** handles all UI text, captions, and body copy. Both fonts use OpenType `"calt"` (contextual alternates) across all sizes.

Teal (`#00D4BC`) is the brand's primary accent — vivid enough to pop on both dark navy and white. It replaces Wise's lime green but plays the same role: button fill, brand spark, energy. Button text on Teal uses Deep Teal (`#003730`), a near-black with warmth.

Hover interactions use `scale(1.05)` expansion — buttons physically grow. Active states compress to `scale(0.95)`. These match Wise's interaction philosophy.

**Key Characteristics:**
- Figtree at weight 900, 0.88 line-height — billboard-scale bold headlines
- Teal (`#00D4BC`) accent with Deep Teal text (`#003730`) — modern fintech energy
- Inter weight 600 as body default — confident, not light
- Deep Navy (`#0D1C4A`) primary with blue depth
- `scale(1.05)` hover animations — buttons physically grow
- OpenType `"calt"` on all text
- Pill buttons (9999px) and large rounded cards (24px–40px)
- Two-surface system: white for content, deep navy for hero/dark sections

---

## 2. Color Palette & Roles

### Primary Brand
| Token | Hex | Role |
|-------|-----|------|
| `--color-brand-navy` | `#0D1C4A` | Primary dark — text, hero backgrounds, dark sections |
| `--color-brand-teal` | `#00D4BC` | Primary CTA button, brand accent, interactive highlight |
| `--color-brand-teal-dark` | `#003730` | Button text on teal, deep teal accent |
| `--color-brand-teal-light` | `#CCFAF6` | Soft teal surface, badge backgrounds, hover tints |
| `--color-brand-teal-mid` | `#00B5A0` | Teal hover state (darkened), active teal |

### Navy Scale (from #0D1C4A)
| Token | Hex | Role |
|-------|-----|------|
| `--color-navy-950` | `#060D20` | Deepest navy — rarely used, footer depth |
| `--color-navy-900` | `#091535` | Deep background alt |
| `--color-navy-800` | `#0D1C4A` | Brand deep (primary) |
| `--color-navy-700` | `#162966` | Slightly lighter navy |
| `--color-navy-600` | `#1E3680` | Hover on dark surfaces |
| `--color-navy-500` | `#2D4D9E` | Mid navy, icon tones |
| `--color-navy-400` | `#4F6BB5` | Muted blue-navy |
| `--color-navy-300` | `#7A93C9` | Subtle navy — borders on dark |
| `--color-navy-200` | `#B0BDE0` | Light navy — disabled states |
| `--color-navy-100` | `#D5DCEF` | Very light navy surface |
| `--color-navy-50` | `#EDF0F8` | Near-white with navy tint — subtle backgrounds |

### Semantic
| Token | Hex | Role |
|-------|-----|------|
| `--color-sentiment-positive` | `#00875A` | Success, positive states |
| `--color-sentiment-positive-light` | `#E3FBF2` | Success tint background |
| `--color-sentiment-negative` | `#D03238` | Error, destructive |
| `--color-sentiment-negative-light` | `#FDECEA` | Error tint background |
| `--color-sentiment-warning` | `#F59E0B` | Warning |
| `--color-sentiment-warning-light` | `#FEF3C7` | Warning tint |
| `--color-sentiment-info` | `#3B82F6` | Informational |
| `--color-sentiment-info-light` | `#EFF6FF` | Info tint |

### Neutral
| Token | Hex | Role |
|-------|-----|------|
| `--color-text-primary` | `#0D1C4A` | Primary text on light surfaces |
| `--color-text-secondary` | `#4F6BB5` | Secondary text, captions |
| `--color-text-muted` | `#7A93C9` | Placeholder, tertiary |
| `--color-text-inverse` | `#FFFFFF` | Text on dark navy surfaces |
| `--color-surface-white` | `#FFFFFF` | Primary light surface |
| `--color-surface-subtle` | `#F4F6FB` | Off-white with navy tint — cards on white bg |
| `--color-surface-dark` | `#0D1C4A` | Dark hero/section surface |
| `--color-border-light` | `rgba(13, 28, 74, 0.12)` | Subtle borders on light surfaces |
| `--color-border-dark` | `rgba(255, 255, 255, 0.12)` | Subtle borders on dark surfaces |

---

## 3. Typography Rules

### Font Families
```css
--font-display: 'Figtree', 'Inter', sans-serif;
--font-body:    'Inter', 'Helvetica', 'Arial', sans-serif;

/* Apply to all text */
font-feature-settings: "calt" 1;
```

> Import both fonts from Google Fonts:
> `@import url('https://fonts.googleapis.com/css2?family=Figtree:wght@300;400;500;600;700;800;900&family=Inter:wght@400;500;600;700&display=swap');`

### Hierarchy

| Role | Font | Size | Weight | Line Height | Letter Spacing | Notes |
|------|------|------|--------|-------------|----------------|-------|
| Display Mega | Figtree | 120px (7.5rem) | 900 | 0.88 | -0.04em | `"calt"`, hero only |
| Display Hero | Figtree | 88px (5.5rem) | 900 | 0.88 | -0.03em | `"calt"` |
| Section Heading | Figtree | 60px (3.75rem) | 900 | 0.90 | -0.02em | `"calt"` |
| Sub-heading | Figtree | 40px (2.5rem) | 800 | 0.92 | -0.02em | `"calt"` |
| Alt Heading | Inter | 72px (4.5rem) | 600 | 1.10 | -2px | `"calt"` |
| Card Title | Inter | 24px (1.5rem) | 600 | 1.25 | -0.36px | `"calt"` |
| Feature Title | Inter | 20px (1.25rem) | 600 | 1.28 | -0.36px | `"calt"` |
| Body | Inter | 18px (1.125rem) | 400 | 1.55 | 0.1px | `"calt"` |
| Body Semibold | Inter | 18px (1.125rem) | 600 | 1.55 | -0.1px | `"calt"` |
| Button | Inter | 16px–20px | 600 | 1.00–1.44 | -0.1px | `"calt"` |
| Caption | Inter | 14px (0.875rem) | 400–600 | 1.57 | -0.08px | `"calt"` |
| Small | Inter | 12px (0.75rem) | 400–600 | 1.60 | -0.06px | `"calt"` |
| Label / Tag | Inter | 11px (0.6875rem) | 600 | 1.45 | 0.04em | Uppercase |

### Principles
- **Figtree 900 as identity**: Weight 900 Black is display-only. The rounded geometry at extreme boldness creates text that feels energetic and modern — not harsh. Never use lighter weights for display.
- **0.88 line-height**: Ultra-tight but slightly more open than Wise's 0.85, accommodating Figtree's rounder letterforms. Still billboard-dense at large sizes.
- **`"calt"` everywhere**: Contextual alternates on all text, both Figtree and Inter.
- **Inter 600 as body default**: Semibold as the standard reading weight — confident, legible, modern.
- **Letter spacing scales with size**: Large display = negative tracking. Body = near-zero. Labels = slightly positive.

---

## 4. Component Stylings

### Buttons

**Primary Teal Pill** (Light Surface)
```css
background:    #00D4BC;
color:         #003730;
padding:       10px 24px;
border-radius: 9999px;
font:          600 18px/1 Inter;
letter-spacing: -0.1px;
transition:    transform 150ms ease;

:hover  { transform: scale(1.05); }
:active { transform: scale(0.95); }
:focus  { outline: 3px solid rgba(0, 212, 188, 0.4); outline-offset: 2px; }
```

**Primary Teal Pill** (Dark Surface / on Navy)
```css
/* Same as above — teal pops equally well on navy */
background:    #00D4BC;
color:         #003730;
/* Add subtle glow for dark contexts: */
box-shadow:    0 0 0 1px rgba(0, 212, 188, 0.3);
```

**Secondary Ghost Pill** (Light Surface)
```css
background:    rgba(13, 28, 74, 0.07);
color:         #0D1C4A;
border:        1px solid rgba(13, 28, 74, 0.18);
padding:       10px 20px;
border-radius: 9999px;
font:          600 18px/1 Inter;

:hover  { background: rgba(13, 28, 74, 0.12); transform: scale(1.05); }
:active { transform: scale(0.95); }
```

**Secondary Ghost Pill** (Dark Surface / on Navy)
```css
background:    rgba(255, 255, 255, 0.08);
color:         #FFFFFF;
border:        1px solid rgba(255, 255, 255, 0.20);
padding:       10px 20px;
border-radius: 9999px;
font:          600 18px/1 Inter;

:hover  { background: rgba(255, 255, 255, 0.14); transform: scale(1.05); }
:active { transform: scale(0.95); }
```

**Outline Teal Pill**
```css
background:    transparent;
color:         #00D4BC;
border:        1.5px solid #00D4BC;
padding:       10px 24px;
border-radius: 9999px;

:hover  { background: rgba(0, 212, 188, 0.08); transform: scale(1.05); }
```

---

### Cards & Containers

**Light Card** (on white / off-white surface)
```css
background:    #FFFFFF;
border:        1px solid rgba(13, 28, 74, 0.10);
border-radius: 24px;
box-shadow:    rgba(13, 28, 74, 0.06) 0px 2px 12px;
padding:       28px 32px;
```

**Navy Dark Card** (on dark navy section)
```css
background:    rgba(255, 255, 255, 0.06);
border:        1px solid rgba(255, 255, 255, 0.10);
border-radius: 24px;
backdrop-filter: blur(8px);
padding:       28px 32px;
```

**Teal Accent Card** (feature highlight)
```css
background:    #CCFAF6;
border:        1px solid rgba(0, 212, 188, 0.25);
border-radius: 24px;
padding:       28px 32px;
/* Text: #003730 */
```

**Stat / KPI Card**
```css
background:    #0D1C4A;
border-radius: 20px;
padding:       24px 28px;
/* Large number: Figtree 900, 56px, #00D4BC */
/* Label: Inter 400, 14px, rgba(255,255,255,0.65) */
```

**Radius Scale:**
- `4px` — Tags, chips, inline badges
- `8px` — Inputs, small UI elements
- `12px` — Small cards, dropdowns
- `16px` — Standard components
- `20px` — Feature tiles, stat cards
- `24px` — Content cards
- `32px` — Hero cards, large containers
- `40px` — Section wrappers, table containers
- `9999px` — All buttons, avatar images, pill badges

---

### Navigation

**Light Nav**
```css
background: #FFFFFF;
border-bottom: 1px solid rgba(13, 28, 74, 0.08);
/* Logo: Figtree 900, #0D1C4A */
/* Links: Inter 600, 16px, #0D1C4A */
/* Link hover: color #00D4BC, transition 150ms */
/* CTA: Primary Teal Pill */
```

**Dark Nav** (hero section context)
```css
background: transparent; /* overlays #0D1C4A hero */
/* Logo: Figtree 900, #FFFFFF */
/* Links: Inter 600, 16px, rgba(255,255,255,0.80) */
/* Link hover: color #00D4BC */
/* CTA: Primary Teal Pill */
```

---

### Inputs & Forms
```css
/* Base input */
background:    #F4F6FB;
border:        1.5px solid rgba(13, 28, 74, 0.15);
border-radius: 10px;
padding:       12px 16px;
font:          400 16px/1.5 Inter;
color:         #0D1C4A;

:focus {
  border-color: #00D4BC;
  box-shadow:   0 0 0 3px rgba(0, 212, 188, 0.15);
  outline:      none;
}

::placeholder { color: #7A93C9; }
```

---

### Badges / Tags
```css
/* Teal badge */
background: #CCFAF6;
color:      #003730;
padding:    4px 10px;
border-radius: 4px;
font:       600 12px/1.45 Inter;
letter-spacing: 0.04em;
text-transform: uppercase;

/* Navy badge */
background: #0D1C4A;
color:      #FFFFFF;
padding:    4px 10px;
border-radius: 4px;

/* Muted badge */
background: #EDF0F8;
color:      #2D4D9E;
```

---

## 5. Layout Principles

### Spacing System
Base unit: **8px**

| Token | Value | Use |
|-------|-------|-----|
| `--space-1` | 4px | Micro gaps |
| `--space-2` | 8px | Base unit |
| `--space-3` | 12px | Tight gaps |
| `--space-4` | 16px | Standard gap |
| `--space-5` | 20px | Component padding |
| `--space-6` | 24px | Section spacing inner |
| `--space-8` | 32px | Card padding |
| `--space-10` | 40px | Section padding |
| `--space-12` | 48px | Large section gaps |
| `--space-16` | 64px | Major section divisions |
| `--space-20` | 80px | Hero padding |
| `--space-24` | 96px | Max section padding |

### Max Width
```css
--max-width-content: 1200px;
--max-width-wide:    1440px;
--max-width-text:    680px;  /* readable prose max */
```

---

## 6. Depth & Elevation

| Level | Treatment | Use |
|-------|-----------|-----|
| Flat (0) | No shadow | Default, nav items |
| Ring (1) | `rgba(13,28,74,0.08) 0px 0px 0px 1px` | Subtle card border |
| Lift (2) | `rgba(13,28,74,0.06) 0px 2px 12px` | Cards on white |
| Float (3) | `rgba(13,28,74,0.10) 0px 8px 24px` | Modals, dropdowns |
| Glow (Teal) | `rgba(0,212,188,0.20) 0px 0px 24px` | Teal CTA on dark bg |

**Shadow Philosophy**: Prefer ring shadows and subtle lifts. On dark navy backgrounds, replace shadows with glow — a soft teal radiance around CTAs. Depth comes from the teal accent glowing against the deep navy, not from drop shadows.

---

## 7. Hero Section Pattern (Dark Canvas)

The signature Wowzi hero follows Lemfi's dark-navy-first approach:

```css
.hero {
  background:   #0D1C4A;
  min-height:   100vh;
  padding:      120px 0;
  position:     relative;
  overflow:     hidden;
}

/* Optional: subtle teal radial gradient behind headline */
.hero::before {
  content:  '';
  position: absolute;
  top:      -200px;
  right:    -200px;
  width:    600px;
  height:   600px;
  background: radial-gradient(circle, rgba(0, 212, 188, 0.12) 0%, transparent 70%);
  pointer-events: none;
}

.hero-eyebrow {
  /* Inter 600, 14px, #00D4BC, uppercase, tracked */
  color: #00D4BC;
  font:  600 14px/1.45 Inter;
  letter-spacing: 0.08em;
  text-transform: uppercase;
}

.hero-headline {
  /* Figtree Black, max 88px, white */
  font:   900 88px/0.88 Figtree;
  color:  #FFFFFF;
  letter-spacing: -0.03em;
  font-feature-settings: "calt" 1;
  /* Optional: teal word highlight */
}

.hero-headline .highlight {
  color: #00D4BC;
}

.hero-subtext {
  /* Inter 400, 18px, white at 70% */
  font:   400 18px/1.55 Inter;
  color:  rgba(255, 255, 255, 0.70);
  max-width: 560px;
}
```

---

## 8. Do's and Don'ts

### Do
- Use **Figtree weight 900** for all display text — the extreme boldness IS the brand voice
- Apply **line-height 0.88** on Figtree display — ultra-tight is intentional, Figtree's rounded forms handle it well
- Use **Teal (#00D4BC) for primary CTAs** with Dark Teal (#003730) text — vivid, accessible
- Apply **scale(1.05) hover** and **scale(0.95) active** on all buttons
- Enable **`"calt"` on all text** — both Figtree and Inter
- Use **Deep Navy (#0D1C4A) as background** for hero sections (dark canvas pattern)
- Use **Inter weight 600** as default body/UI weight
- Use **subtle teal glow** (`rgba(0,212,188,0.20)`) on CTA buttons in dark contexts
- Use **ring shadows on light surfaces**, **glow on dark surfaces** — never heavy drop shadows

### Don't
- Don't use Figtree at weights below 700 for display — only 800–900
- Don't relax the 0.88 line-height on display — the density is the identity
- Don't use Teal (#00D4BC) as a large background fill — it's for buttons, accents, and micro-highlights only
- Don't use traditional heavy drop shadows — ring shadows and glows only
- Don't skip the scale animation on interactive elements
- Don't use generic blue tones (e.g., #0066FF) as accent — the brand teal is distinct and owns this role
- Don't place teal text on white for long-form body copy — contrast is insufficient; use navy (#0D1C4A) for text
- Don't mix Figtree and Inter for display — Figtree owns display, Inter owns UI/body

---

## 9. Responsive Behavior

| Name | Width | Key Changes |
|------|-------|-------------|
| Mobile | < 576px | Single column, Display Mega → 52px, Hero → 40px |
| Tablet | 576–992px | 2-column, Display Mega → 72px, Hero → 60px |
| Desktop | 992–1440px | Full layout, Display Mega → 96px |
| Large | > 1440px | Expanded, Display Mega → 120px |

### Responsive Typography
```css
/* Display Hero — fluid scaling */
font-size: clamp(40px, 6vw, 88px);

/* Section Heading */
font-size: clamp(32px, 5vw, 60px);

/* Sub-heading */
font-size: clamp(24px, 3.5vw, 40px);
```

---

## 10. CSS Custom Properties (Full Token Sheet)

```css
:root {
  /* Brand */
  --color-brand-navy:       #0D1C4A;
  --color-brand-teal:       #00D4BC;
  --color-brand-teal-dark:  #003730;
  --color-brand-teal-light: #CCFAF6;
  --color-brand-teal-mid:   #00B5A0;

  /* Navy Scale */
  --color-navy-950: #060D20;
  --color-navy-900: #091535;
  --color-navy-800: #0D1C4A;
  --color-navy-700: #162966;
  --color-navy-600: #1E3680;
  --color-navy-500: #2D4D9E;
  --color-navy-400: #4F6BB5;
  --color-navy-300: #7A93C9;
  --color-navy-200: #B0BDE0;
  --color-navy-100: #D5DCEF;
  --color-navy-50:  #EDF0F8;

  /* Text */
  --color-text-primary:   #0D1C4A;
  --color-text-secondary: #4F6BB5;
  --color-text-muted:     #7A93C9;
  --color-text-inverse:   #FFFFFF;

  /* Surfaces */
  --color-surface-white:  #FFFFFF;
  --color-surface-subtle: #F4F6FB;
  --color-surface-dark:   #0D1C4A;

  /* Borders */
  --color-border-light: rgba(13, 28, 74, 0.12);
  --color-border-dark:  rgba(255, 255, 255, 0.12);
  --color-border-teal:  rgba(0, 212, 188, 0.30);

  /* Semantic */
  --color-positive:       #00875A;
  --color-positive-light: #E3FBF2;
  --color-negative:       #D03238;
  --color-negative-light: #FDECEA;
  --color-warning:        #F59E0B;
  --color-warning-light:  #FEF3C7;
  --color-info:           #3B82F6;
  --color-info-light:     #EFF6FF;

  /* Typography */
  --font-display: 'Figtree', 'Inter', sans-serif;
  --font-body:    'Inter', 'Helvetica', 'Arial', sans-serif;

  /* Spacing */
  --space-1:  4px;
  --space-2:  8px;
  --space-3:  12px;
  --space-4:  16px;
  --space-5:  20px;
  --space-6:  24px;
  --space-8:  32px;
  --space-10: 40px;
  --space-12: 48px;
  --space-16: 64px;
  --space-20: 80px;
  --space-24: 96px;

  /* Radius */
  --radius-xs:   4px;
  --radius-sm:   8px;
  --radius-md:   12px;
  --radius-lg:   16px;
  --radius-xl:   20px;
  --radius-2xl:  24px;
  --radius-3xl:  32px;
  --radius-4xl:  40px;
  --radius-pill: 9999px;

  /* Shadows */
  --shadow-ring:  rgba(13, 28, 74, 0.08) 0px 0px 0px 1px;
  --shadow-lift:  rgba(13, 28, 74, 0.06) 0px 2px 12px;
  --shadow-float: rgba(13, 28, 74, 0.10) 0px 8px 24px;
  --shadow-glow:  rgba(0, 212, 188, 0.20) 0px 0px 24px;

  /* Transitions */
  --transition-fast:   100ms ease;
  --transition-base:   150ms ease;
  --transition-slow:   250ms ease;
}
```

---

## 11. Agent Prompt Guide

### Quick Color Reference
| Role | Value |
|------|-------|
| Primary text (light bg) | Navy `#0D1C4A` |
| Background (light) | White `#FFFFFF` / Off-white `#F4F6FB` |
| Background (dark hero) | Navy `#0D1C4A` |
| Primary accent / CTA | Teal `#00D4BC` |
| CTA button text | Dark Teal `#003730` |
| Secondary text | `#4F6BB5` |
| Inverse text (on dark) | `#FFFFFF` |
| Teal light surface | `#CCFAF6` |

### Example Component Prompts

**Hero (Dark Canvas):**
> "Create hero: #0D1C4A background. Eyebrow label in Inter 600 14px #00D4BC uppercase. Headline at 88px Figtree weight 900, line-height 0.88, letter-spacing -0.03em, 'calt' enabled, #FFFFFF text with key word in #00D4BC. Subtext at 18px Inter 400, rgba(255,255,255,0.70). Two pill CTAs: primary teal (#00D4BC, #003730 text, 9999px radius, 10px 24px padding, scale 1.05 hover), secondary ghost (rgba(255,255,255,0.08) bg, white text, white border 20% opacity). Subtle teal radial glow top-right corner."

**Content Card (Light Canvas):**
> "Build a card: white background, 24px radius, 1px solid rgba(13,28,74,0.10), shadow rgba(13,28,74,0.06) 2px 12px. Title at 24px Inter weight 600 #0D1C4A, body at 18px Inter 400 #4F6BB5, teal tag badge #CCFAF6 bg #003730 text 12px 600 uppercase."

**Stat Card (Dark):**
> "Build stat card: #0D1C4A background, 20px radius. Large number: Figtree 900 56px #00D4BC. Label: Inter 400 14px rgba(255,255,255,0.65)."

### Iteration Guide
1. Figtree 900 at 0.88 line-height — extreme weight + rounded forms = the Wowzi brand voice
2. Teal (#00D4BC) for buttons only — dark teal text (#003730) on teal background
3. Scale animations (1.05 hover, 0.95 active) on all interactive elements
4. `"calt"` on everything — mandatory for both fonts
5. Inter 600 for body — confident reading weight
6. Dark navy hero sections with teal glow + white text — the Wowzi signature
7. Ring shadows on light, glow shadows on dark

---

## 12. Wise → Wowzi Mapping

| Wise Element | Wise Value | Wowzi Equivalent |
|-------------|-----------|-----------------|
| Near Black | `#0e0f0c` | Deep Navy `#0D1C4A` |
| Wise Green (CTA) | `#9fe870` | Wowzi Teal `#00D4BC` |
| Dark Green (btn text) | `#163300` | Dark Teal `#003730` |
| Light Mint (surface) | `#e2f6d5` | Light Teal `#CCFAF6` |
| Wise Sans | Proprietary 900 | Figtree 900 |
| Inter (body) | Inter 600 | Inter 600 (unchanged) |
| Line-height display | 0.85 | 0.88 (Figtree is rounder) |
| White canvas | Warm white | Cool off-white `#F4F6FB` |
| Green tint nav hover | `rgba(211,242,192,0.4)` | Teal tint `rgba(0,212,188,0.08)` |
