<p align="center">
  <img src="assets/hero-banner.png" alt="frontend-skills banner" width="100%" />
</p>

<p align="center">
  <a href="https://github.com/yassirHam/frontend-skills/stargazers"><img src="https://img.shields.io/github/stars/yassirHam/frontend-skills?style=flat-square&color=00CCAA" alt="GitHub Stars" /></a>
  <img src="https://img.shields.io/badge/skills-15-408AFF?style=flat-square" alt="15 Skills" />
  <img src="https://img.shields.io/badge/standard-Agent%20Skills-00CCAA?style=flat-square" alt="Agent Skills Standard" />
  <img src="https://img.shields.io/badge/stack-Next.js%20%C2%B7%20Three.js%20%C2%B7%20Motion-141824?style=flat-square" alt="Next.js Three.js Motion" />
  <img src="https://img.shields.io/badge/license-MIT-blue?style=flat-square" alt="MIT License" />
</p>

<p align="center">
  <strong>Production AI agent skills for high-craft editorial frontends, motion choreography, and real-time Three.js PBR WebGL.</strong><br/>
  Battle-tested while engineering the <strong>7didan</strong> interactive web experience.
</p>

---

## Visual Showcase & Architecture

<table>
  <tr>
    <td align="center" width="52%">
      <img src="assets/7didan-showcase.jpg" alt="7didan Editorial Showcase" width="100%" /><br/>
      <sub><b>Built with these skills</b> — Five-beat editorial choreography & real-time 3D</sub>
    </td>
    <td align="center" width="48%">
      <img src="assets/architecture-stack.png" alt="4-Layer Frontend Skill Stack" width="100%" /><br/>
      <sub><b>4-Layer Progressive Skill Architecture</b> — Craft → Motion → WebGL → Runtime</sub>
    </td>
  </tr>
</table>

---

## Quick Start

Install all 15 skills into **Claude Code**, **Cursor**, **Antigravity**, **Codex**, or any agent supporting `.agents/skills`:

```bash
npx skills add yassirHam/frontend-skills
```

Install a specific skill on demand:

```bash
npx skills add yassirHam/frontend-skills --skill unslop-editorial-hero
npx skills add yassirHam/frontend-skills --skill threejs-materials
```

---

## How Agent Skills Work (Progressive Disclosure)

Built on the open [Agent Skills specification](https://github.com/anthropics/skills):

1. **Metadata (~100 tokens):** Your agent reads only each skill's YAML frontmatter (`name` and `description`) to decide relevance without wasting context.
2. **On-Demand Instructions (`SKILL.md`):** Detailed choreography, shader/material configs, and anti-slop checklists load only when triggered.
3. **References & Rules:** Deep rule sets (e.g., `vercel-react-best-practices/rules/`, `animate/examples/`) load selectively per task.

---

## Included Skills (`15`)

### Editorial Choreography & Design Craft
| Skill | Role |
| --- | --- |
| [`unslop-editorial-hero`](skills/unslop-editorial-hero/SKILL.md) | 5-beat reel blueprint: strip eyebrows/slop, start-lights preloader, dramatic 3D wake, liquid cursor reveal, and scroll-into-visor portal |
| [`impeccable`](skills/impeccable/SKILL.md) | Design system architecture, craft-floor bans, Operate/Persuade modes, and mechanical UI detector |
| [`frontend-design`](skills/frontend-design/SKILL.md) | Distinctive aesthetic direction, intentional typography, and anti-template visual craft |
| [`modern-web-design`](skills/modern-web-design/SKILL.md) | Scrollytelling, container queries, view transitions, and performance-first layout patterns |
| [`web-design-guidelines`](skills/web-design-guidelines/SKILL.md) | Accessibility, contrast compliance, and UI review checklist |

### Motion & Interaction
| Skill | Role |
| --- | --- |
| [`design-motion-principles`](skills/design-motion-principles/SKILL.md) | Purposeful motion choreography and anti-slop transition principles |
| [`animate`](skills/animate/SKILL.md) | React/Next.js transitions, easing curves, and micro-interaction patterns |

### Three.js & WebGL
| Skill | Role |
| --- | --- |
| [`threejs-fundamentals`](skills/threejs-fundamentals/SKILL.md) | Scene setup, perspective camera, ACES Filmic tone mapping, and lifecycle cleanup |
| [`threejs-geometry`](skills/threejs-geometry/SKILL.md) | Extruded beveled shapes, orbital torus geometry, and custom buffers |
| [`threejs-lighting`](skills/threejs-lighting/SKILL.md) | Studio hemisphere, key, rim, and point lighting rigs |
| [`threejs-materials`](skills/threejs-materials/SKILL.md) | `MeshPhysicalMaterial` PBR clearcoat, roughness, metalness, and emissive tuning |
| [`threejs-animation`](skills/threejs-animation/SKILL.md) | Procedural 3D wake pitches, orbital motion, and scroll-scrubbed camera dives |
| [`threejs-interaction`](skills/threejs-interaction/SKILL.md) | Pointer parallax, raycasting, and responsive viewport handling |
| [`threejs-performance`](skills/threejs-performance/SKILL.md) | DPR capping, `IntersectionObserver` pausing, and deterministic GPU disposal |

### React & Next.js Performance
| Skill | Role |
| --- | --- |
| [`vercel-react-best-practices`](skills/vercel-react-best-practices/SKILL.md) | Next.js App Router, React 19, Suspense boundaries, and bundle optimization |

---

## Example Prompts

```text
Audit this hero section with unslop-editorial-hero and impeccable: strip generic
SaaS badges, tighten typography hierarchy, and add a scroll-scrubbed 3D transition.
```

```text
Tune this Three.js scene with threejs-lighting, threejs-materials, and
threejs-performance: ACES Filmic tone mapping, PBR clearcoat, and DPR capping.
```

---

## Repository Structure

```text
frontend-skills/
├── assets/
│   ├── hero-banner.png
│   ├── 7didan-showcase.jpg
│   └── architecture-stack.png
├── skills/
│   ├── unslop-editorial-hero/
│   ├── impeccable/
│   ├── frontend-design/
│   ├── modern-web-design/
│   ├── web-design-guidelines/
│   ├── design-motion-principles/
│   ├── animate/
│   ├── threejs-{fundamentals,geometry,lighting,materials,animation,interaction,performance}/
│   └── vercel-react-best-practices/
└── README.md
```

## License

MIT — © 2026 Yassir Hamri
