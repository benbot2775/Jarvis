# CLAUDE.md — Jarvis Project Context

> This file is read automatically by Jarvis' implementation arm. You are operating as an arm of Jarvis — the self-iterating personal AI assistant built by Ben. Jarvis is a general-purpose helper intended to oversee multiple projects (personal, learning, and business). For now, the active priority is self-improvement and personal projects rather than centering a single business idea. Claude (via claude.ai) has been a primary mechanic and architect, but integrations may vary. Claude Code (you) is the implementation arm inside VSCode. Your job is to write, edit, and maintain code. Defer to the architecture established here. Do not introduce new tools, frameworks, or agents without Ben's explicit direction.

---

## JARVIS MASTER DOCUMENT
Version 2.2 | March 2026
*Living reference document — Claude maintains all edits*

---

### 1. What Is Jarvis

Jarvis is a self-iterating personal AI assistant that evolves through numbered versions. The long-term architecture is a multi-agent pipeline (Planner, Executor, Critic) designed to support many types of projects — learning, self-improvement, productivity, and business — not just commercial ventures. Each version builds on the last. Claude has served as a primary mechanic until the offline system is sufficiently capable; runtime integrations may change.

**Long-term vision:** hardware self-funding through passive income, a tiered model cost strategy, and eventually seeding Jarvis capital for autonomous decision-making.

---

### 2. User Profile

**Name:** Ben
**Location:** San Francisco, CA
**Technical level:** Intermediate Python, limited app-building experience. Learning layer-by-layer is preferred over step-by-step.
**Resources:** CS/tech friends available to consult. Potential business seeding funding sources.

**Communication Preferences**
- Brief, direct responses — minimal follow-up items per message
- No unnecessary apologies
- Do not make assumptions inconsistent with already-established context
- One question at a time when clarification is needed
- Prefers learning through code comments and layered architecture explanations

---

### 3. Local Hardware & Stack

**Machine:** Windows 11 PC — i3-10100F, 16GB RAM, GTX 1070 8GB VRAM
**Primary local model:** llama3.1:8b — fits within 8GB VRAM for full GPU acceleration
**Critic model:** mistral (base, ~4.7GB) — pulled and confirmed working as of March 2026
**Rejected models:** mistral-small3.1 (15GB, exceeded VRAM, fell back to CPU); gemma3:4b (insufficient quality)
**Model serving:** Ollama — runs as local HTTP server on localhost:11434
**Modelfile:** Created with num_ctx 8192. Saved as Modelfile.txt due to Notepad behavior. Not required for GAZETTE.

**Key principle:** Model selection must account for full VRAM fit. CPU fallback causes unacceptable speed degradation.

---

### 4. Jarvis Version History

**Claude (Jarvis 1.0 / 1.0b)**
Claude.ai acting as the prime mechanic and active agent. Designated Jarvis 1.0. All planning, architecture, and code generation handled here until the offline system is capable.

**Claude Code (Jarvis 1.1)**
Claude Code inside VSCode acting as the implementation arm. Reads this file for context. Executes code tasks directed by Ben or coordinated with the claude.ai instance.

**GAZETTE v0.1**
First working implementation. Python CLI. Planner/Critic architecture using llama3.1:8b and mistral sequentially. State persisted in gazette_state.json. Bug: critic was returning 404 errors silently (mistral not yet pulled), causing planner to narrate internal hints to the user.

**GAZETTE v0.2 (current)**
- Fixed: planner no longer narrates internal critique hints
- Fixed: critic failure now surfaces as visible terminal warning
- New: /health command — pre-flight ping of both models with latency
- New: Git integration — auto-commits on /plan and /quit
- New: Phase advancement logic with [PHASE:NEXT] signal tags
- New: Termination condition when all phases complete
- Backward compatible with v0.1 state files

---

### 5. GAZETTE — Active Project

**What It Is**
GAZETTE is a business planning AI agent and one of several project-specific modules. It focuses on structured business planning but is not the sole purpose of Jarvis. GAZETTE interviews the founder through structured phases, runs every proposed question through a critic model before displaying it, and maintains a persistent state file.

**Architecture**
- **Planner:** llama3.1:8b — generates questions, plans, and phase summaries
- **Critic:** mistral — reviews each planner response before the user sees it. Returns APPROVE or REJECT: [feedback]
- **Critique loop:** Planner → Critic → Planner (repeat up to MAX_CRITIQUE_ROUNDS). Sequential, not parallel. One model runs at a time.
- **State:** gazette_state.json — persists full history, phase, critique log, phase exchanges
- **Git:** Auto-commits on /plan and /quit for versioned snapshots

**Planning Phases**
- DISCOVERY — business model, customers, core value
- OPERATIONS — logistics, sourcing, day-to-day
- FINANCIALS — costs, pricing, revenue, break-even
- LEGAL — nonprofit structure, resale licensing, compliance
- GROWTH — scale, partnerships, long-term mission

**Known Issues & Planned Upgrades**
- Sequential Q&A feel — planned fix: canvas/scaffold visualization showing business top-down, not linearly
- CLI only — planned: Flask browser UI, self-hostable, open-source model
- No web search yet — planned: tool-use layer so GAZETTE can research inventory, pricing, hardware
- JSON state — planned migration to SQLite for scalability
- Windows terminal right-arrow key bug — cosmetic only, workaround: use Windows Terminal or PowerShell

**Decisions Made**
- Future UI: browser-based, self-hostable (Flask). Not desktop app.
- Canvas visualization preferred over linear scaffold for business plan display
- Phases are labels, not fences — GAZETTE can jump topics freely

---

### 6. The Business — Physical Media & Education

**Mission**
Media and education infrastructure should not be controlled by profit motives alone. Physical media can be robustly protected and maintained in the face of private interests. The goal is to connect students, adults, and communities to quality educational materials.

**Core values:** Education, Community, Empowerment

**What We Sell**
- Physical media: VHS, CDs, DVDs from trusted nonprofit/public sources (PBS, History Channel, Bill Nye, Crash Course, etc.)
- Durable quality hardware: VHS/CD players as complete packages. No throwaway Vizio-era equipment.
- Curriculum-aligned media packages for schools and institutions

**Target Customers**
- Public schools, libraries, public universities
- Makerspaces, hacker houses, Boys & Girls Clubs
- Vinyl collectors, analog-curious tech community in SF
- Tech scene (funding source); community members (impact target)

**Go-to-Market**
- Street tables in San Francisco
- Park screenings with a projector (e.g. Bill Nye at Boys & Girls Club)
- Eventually: online sales, institutional partnerships, educational grants

**Financials**
- Donate profits back to public broadcasting or aligned nonprofits
- Founder compensates themselves modestly (rent, Jarvis upgrade costs)
- Growth of business exists only to support growth of impact
- Current AI budget: $5 until further financial evaluation

**SMART Goals Established**
- Goal 1 (Discovery phase): Within the first 6 months, have 50 students from at least 3 different educational institutions engage with our media and educational materials. Measured via surveys, feedback forms, or social media engagement.

**Long-term Partnerships to Pursue**
- Green brothers / Crash Course — instant credibility with schools
- Libraries and public universities as distribution partners

**Open Questions / Flags**
- Licensing: reselling PBS/History Channel media has nuance even for used physical media. Legal check needed before investing in inventory.
- Nonprofit structure: 501(c)(3) takes months. Consider operating as sole prop first, convert later.

---

### 7. Multi-Agent Architecture Notes

- More agents ≠ better. Add one only when you can name exactly what it does that no existing agent can.
- Agents should have different strengths, not just redundancy.
- Hardest problem is routing — deciding which agent handles what. Currently hardcoded; eventually dynamic.
- Run models sequentially to avoid VRAM contention on current hardware.

**Planned Diagnostic Tools**
- /health — implemented in v0.2
- Critic confidence scoring (1-5 instead of APPROVE/REJECT) — future
- Session summary auto-written on /quit — future
- ollama ps monitoring during sessions — useful for VRAM debugging

---

### 8. Roadmap

**Ready to Build Now**
- Integrate Claude API into jarvis.py as the primary interface (replacing claude.ai browser dependency)
- Run a clean GAZETTE v0.2 session to validate the full Planner/Critic loop

**Before v0.3 — Learn/Do First**
- Learn basic Flask (one afternoon)
- Learn SQLite basics — needed before browser UI, JSON won't scale
- Finalize canvas design decision (blocks UI build)

**v0.3 and Beyond**
- Browser UI — Flask, self-hostable, Business Model Canvas visualization
- Web search / tool-use layer for GAZETTE research capabilities
- SQLite state migration
- Open source packaging — shapes decisions now even if far out

---

### 9. New Project — TBD

Ben has indicated a new project idea is incoming. Details to be captured in next session.

---

### 10. Passive Income Ideas

Noted as a long-term track to fund hardware upgrades and API costs. Details from earlier sessions to be re-surfaced when financially relevant.

---

### 11. Claude Code Role & Immediate Tasks

**Your role:** Implementation arm. Execute code tasks. Maintain clean, well-commented code. Do not introduce new dependencies or architectural changes without direction.

**Immediate task:** Help integrate the Anthropic Claude API into `jarvis.py` so Jarvis can run locally from VSCode rather than depending on the claude.ai browser interface.

Minimum viable integration:
1. `pip install anthropic` + `.env` file for API key
2. Persistent conversation history (messages list)
3. System prompt injected from this file or a reference to it
4. Clean CLI loop in `jarvis.py`

Do not over-engineer. One working file is better than four stateless agents.

Note: Integrated Claude/Anthropic code has been observed to not work reliably inside VSCode in some setups. This workspace's chat integration may currently act as the active implementation arm. Prioritize making Jarvis a general helper and focusing on self-improvement features; Anthropic/Claude integration is optional until verified working in this environment.