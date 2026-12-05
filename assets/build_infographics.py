"""Build the README infographics (SVG) from the study proof files.

Per-vendor verdict counts come from studies/01-vendor-skill-scans/proof/audit.json.
Other figures are quoted from the generated study pages, which compute them from proof.
Run: python3 assets/build_infographics.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"
AUDIT = json.loads((ROOT / "studies/01-vendor-skill-scans/proof/audit.json").read_text())

BG, PANEL, LINE, INK, MUTED = "#1E1C27", "#2A2836", "#45425A", "#F4F1EC", "#ABA5C0"
LAV, MINT, PEACH, SLATE, DARK = "#D9CCFF", "#C8F0DC", "#FFD9C7", "#8E89A3", "#1C1830"
FONT = 'font-family="Avenir Next, Avenir, Segoe UI, Helvetica, Arial, sans-serif"'


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def svg(w, h, title, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-label="{esc(title)}"><title>{esc(title)}</title>'
            f'<rect width="{w}" height="{h}" rx="24" fill="{BG}"/><g {FONT}>{body}</g></svg>\n')


def t(x, y, s, size=18, fill=INK, weight=400, anchor="start"):
    return f'<text x="{x}" y="{y}" fill="{fill}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{esc(s)}</text>'


def box(x, y, w, h, fill=PANEL, stroke=LINE, r=18):
    s = f' stroke="{stroke}"' if stroke else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"{s}/>'


def header(kicker, title):
    return t(48, 60, kicker.upper(), 16, MUTED, 600) + t(48, 98, title, 30, INK, 700)


# 1. How it works ---------------------------------------------------------------
def how_it_works():
    steps = [
        ("1", "The files", ["SKILL.md, AGENTS.md,", "CLAUDE.md, rules"]),
        ("2", "Free checks", ["6 Dokimi commands,", "no AI model, offline"]),
        ("3", "A person judges", ["every flag: real, false", "alarm or unclear"]),
        ("4", "Proof", ["raw output + link to the", "file at the scanned commit"]),
    ]
    b = header("How it works", "From instruction files to proof")
    x0, w, gap = 48, 255, 26
    for i, (n, head, lines) in enumerate(steps):
        x = x0 + i * (w + gap)
        fill, ink, sub = (LAV, DARK, "#4A4466") if i == 2 else (PANEL, INK, MUTED)
        b += box(x, 130, w, 150, fill, None if i == 2 else LINE)
        b += f'<circle cx="{x + 34}" cy="{166}" r="16" fill="{MINT}"/>' + t(x + 34, 172, n, 16, DARK, 700, "middle")
        b += t(x + 62, 173, head, 21, ink, 700)
        for j, ln in enumerate(lines):
            b += t(x + 24, 222 + j * 26, ln, 17, sub)
        if i < 3:
            b += t(x + w + gap / 2, 212, "→", 22, MUTED, 700, "middle")
    b += box(48, 304, 1104, 76, PANEL, LINE)
    b += t(72, 337, "Optional, paid: measure with a real assistant", 19, INK, 700)
    b += t(72, 364, "Does the guidance reach it? Does the right skill load? Do the docs improve its answers?", 17, MUTED)
    return svg(1200, 410, "How Dokimi works: files, free checks, a person judges each flag, proof; optional paid measurement with a real assistant", b)


# 2. Verdicts per vendor -----------------------------------------------------------
NAMES = {
    "NVIDIA__skills": "NVIDIA", "openai__plugins": "OpenAI plugins", "vercel-labs__agent-skills": "Vercel",
    "openai__skills": "OpenAI skills", "stripe__ai": "Stripe", "amd__skills": "AMD", "anthropics__skills": "Anthropic",
    "cursor__plugins": "Cursor", "huggingface__skills": "Hugging Face", "google-gemini__gemini-skills": "Google Gemini",
    "microsoft__typescript-skills": "Microsoft", "cloudflare__skills": "Cloudflare", "supabase__agent-skills": "Supabase",
    "github__lever": "GitHub lever",
}


def vendor_verdicts():
    rows = []
    for key, v in AUDIT.items():
        r = v["review"]
        rows.append((NAMES.get(key, key), r.get("real", 0), r.get("false", 0), r.get("unclear", 0)))
    rows.sort(key=lambda x: (-x[1], x[0]))
    tot = [sum(r[i] for r in rows) for i in (1, 2, 3)]
    rh, top = 34, 170
    h = top + rh * len(rows) + 60
    b = header("Study 1 · Vendor skill scans", "What a person found behind each flag, per vendor")
    lx = 48
    for i, (lab, col) in enumerate((("Real", MINT), ("False alarm", SLATE), ("Unclear", PEACH))):
        x = lx + i * 170
        b += f'<rect x="{x}" y="124" width="18" height="18" rx="4" fill="{col}"/>' + t(x + 28, 139, lab, 16, MUTED)
    bx, bw = 250, 720
    for i, (name, real, false, unclear) in enumerate(rows):
        y = top + i * rh
        total = real + false + unclear or 1
        b += t(48, y + 20, name, 17, INK, 600)
        x = bx
        for val, col in ((real, MINT), (false, SLATE), (unclear, PEACH)):
            w = bw * val / total
            if w > 0:
                b += f'<rect x="{x:.1f}" y="{y + 4}" width="{w:.1f}" height="22" fill="{col}"/>'
            x += w
        b += t(bx + bw + 24, y + 20, f"{real} real", 17, INK, 700)
        b += t(bx + bw + 120, y + 20, f"of {total}", 16, MUTED)
    y = top + rh * len(rows) + 30
    b += t(48, y, f"Total: {tot[0]:,} real · {tot[1]:,} false alarms · {tot[2]:,} unclear. Bars show each vendor's mix; counts are occurrences, not a ranking.", 16, MUTED)
    return svg(1200, h, f"Verdicts per vendor: {tot[0]} real, {tot[1]} false alarms, {tot[2]} unclear", b)


# 3. Kinds of problem ---------------------------------------------------------------
def finding_types():
    cards = [
        ("Broken links", "4 of 14", "repositories", ["NVIDIA: 240 missing targets", "Vercel: 30 broken links"]),
        ("Installs that can change", "12 of 14", "repositories", ["244 installs with no version", "39 downloads piped into a shell"]),
        ("Retired AI models", "4 of 14", "repositories", ["50 occurrences", "Anthropic, OpenAI defaults"]),
        ("Broken skill format", "6 of 14", "repositories", ["98 name / folder mismatches", "1 Cursor skill can't load"]),
    ]
    b = header("Study 1 · Vendor skill scans", "Four kinds of real problem")
    w, gap = 255, 26
    for i, (head, big, unit, lines) in enumerate(cards):
        x = 48 + i * (w + gap)
        fill, ink, sub = (LAV, DARK, "#4A4466") if i == 0 else (PANEL, INK, MUTED)
        b += box(x, 130, w, 250, fill, None if i == 0 else LINE)
        b += t(x + 24, 168, head, 17, ink, 700)
        b += t(x + 24, 232, big, 46, ink, 700)
        b += t(x + 24, 260, unit, 16, sub)
        for j, ln in enumerate(lines):
            b += t(x + 24, 312 + j * 28, ln, 16, sub)
    return svg(1200, 410, "Four kinds of real problem: broken links in 4 repos, unpinned installs in 12, retired models in 4, broken skill format in 6", b)


# 4. Signal and noise ----------------------------------------------------------------
def signal_noise():
    real, false, unclear = (sum(v["review"].get(k, 0) for v in AUDIT.values()) for k in ("real", "false", "unclear"))
    tot = real + false + unclear
    b = header("Study 1 · Vendor skill scans", "Dokimi was right about half the time")
    x, bw = 48, 1104
    for val, col, lab, ink in ((real, MINT, f"{real} real", DARK), (false, SLATE, f"{false} false alarm", DARK), (unclear, PEACH, str(unclear), DARK)):
        w = bw * val / tot
        b += f'<rect x="{x:.1f}" y="126" width="{w:.1f}" height="54" fill="{col}"/>'
        b += t(x + w / 2, 160, lab, 18, ink, 700, "middle")
        x += w
    cards = [
        ("765 of 943", "false alarms came from two rules:", "\"unused file\" 512, \"trigger wording\" 253"),
        ("5,036 → 4,502", "flags on the same files after Dokimi fixes", "(draft pull request, not yet released)"),
        ("A person still judges", "a flag is a lead, not a verdict: the top false", "alarm advised deleting files vendors need"),
    ]
    for i, (big, l1, l2) in enumerate(cards):
        cx = 48 + i * 376
        fill, ink, sub = (LAV, DARK, "#4A4466") if i == 0 else (PANEL, INK, MUTED)
        b += box(cx, 210, 352, 150, fill, None if i == 0 else LINE)
        b += t(cx + 24, 258, big, 30, ink, 700)
        b += t(cx + 24, 298, l1, 15, sub)
        b += t(cx + 24, 322, l2, 15, sub)
    return svg(1200, 390, f"{real} real, {false} false alarms, {unclear} unclear; two rules caused 765 false alarms; fixes cut flags 5,036 to 4,502", b)


# 5. External repos ----------------------------------------------------------------
def external():
    b = header("Study 2 · 15 external repos", "Does guidance reach the assistant, and does it help?")
    pw, gap, top, ph = 352, 24, 130, 300
    # panel 1 reach
    x = 48
    b += box(x, top, pw, ph)
    b += t(x + 24, top + 38, "Guidance reach", 20, INK, 700)
    b += t(x + 24, top + 100, "7 repos", 40, MINT, 700)
    b += t(x + 24, top + 128, "nested AGENTS.md loaded where", 16, MUTED)
    b += t(x + 24, top + 150, "intended (267 of 267 expected)", 16, MUTED)
    b += t(x + 24, top + 210, "0 of 5", 40, PEACH, 700)
    b += t(x + 24, top + 238, "start folders where uxl-skills'", 16, MUTED)
    b += t(x + 24, top + 260, "main AGENTS.md loaded · 1-line fix", 16, MUTED)
    # panel 2 skills
    x = 48 + pw + gap
    b += box(x, top, pw, ph)
    b += t(x + 24, top + 38, "Skills load on their own", 20, INK, 700)
    bars = [("uxl-skills · Haiku", 9, 33), ("uxl-skills · Sonnet", 25, 33), ("intel/skills · Sonnet", 31, 44)]
    for i, (lab, n, d) in enumerate(bars):
        y = top + 80 + i * 70
        b += t(x + 24, y, lab, 16, MUTED)
        b += f'<rect x="{x + 24}" y="{y + 10}" width="230" height="20" rx="5" fill="{LINE}"/>'
        b += f'<rect x="{x + 24}" y="{y + 10}" width="{230 * n / d:.1f}" height="20" rx="5" fill="{LAV}"/>'
        b += t(x + 268, y + 26, f"{n}/{d}", 17, INK, 700)
    # panel 3 docs
    x = 48 + 2 * (pw + gap)
    b += box(x, top, pw, ph)
    b += t(x + 24, top + 38, "Docs as context (Haiku)", 20, INK, 700)
    b += f'<rect x="{x + 24}" y="{top + 56}" width="14" height="14" rx="3" fill="{SLATE}"/>' + t(x + 44, top + 68, "no docs", 14, MUTED)
    b += f'<rect x="{x + 120}" y="{top + 56}" width="14" height="14" rx="3" fill="{LAV}"/>' + t(x + 140, top + 68, "with docs", 14, MUTED)
    docs = [("optimization-zone", 77.8, 77.3), ("oneDNN", 71.0, 68.4), ("oneTBB", 74.1, 76.4)]
    for i, (lab, a, d) in enumerate(docs):
        y = top + 102 + i * 62
        b += t(x + 24, y, lab, 15, MUTED)
        for j, (v, col) in enumerate(((a, SLATE), (d, LAV))):
            b += f'<rect x="{x + 24}" y="{y + 8 + j * 18}" width="{2.4 * v:.1f}" height="14" rx="3" fill="{col}"/>'
            b += t(x + 34 + 2.4 * v, y + 20 + j * 18, f"{v}", 14, INK, 600)
    b += t(x + 24, top + ph - 16, "No set improved significantly (score /100)", 14, MUTED)
    return svg(1200, 460, "External repos: guidance reached Claude Code in 7 repos; uxl-skills main AGENTS.md 0 of 5; skills loaded on their own 9/33 Haiku, 25/33 Sonnet, 31/44 intel/skills; docs did not significantly improve answers", b)


if __name__ == "__main__":
    for name, fn in (("how-it-works", how_it_works), ("vendor-verdicts", vendor_verdicts),
                     ("finding-types", finding_types), ("signal-noise", signal_noise), ("external-repos", external)):
        (OUT / f"{name}.svg").write_text(fn())
        print("wrote", name)
