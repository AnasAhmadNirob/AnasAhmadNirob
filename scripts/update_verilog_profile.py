#!/usr/bin/env python3
"""Sync GitHub profile README and dual-theme SVGs with Verilog-HDL-Initial-Stage.

Pure Python standard library (no external dependencies). Fetches the live tree
and latest commit metadata from GitHub's REST API, categorizes every Verilog
design/testbench pair, regenerates the dark/light coverage-map SVGs, updates
counts in the header/roadmap SVGs, and refreshes marked sections in README.md.
"""

from __future__ import annotations

import argparse
import html
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from collections import defaultdict
from pathlib import Path

OWNER = "AnasAhmadNirob"
REPO = "Verilog-HDL-Initial-Stage"
BRANCH = "main"
API_BASE = f"https://api.github.com/repos/{OWNER}/{REPO}"
REPO_URL = f"https://github.com/{OWNER}/{REPO}"

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
README = ROOT / "README.md"

TB_PATTERN = re.compile(r"(tb|test|testbench)\.(s?v)$", re.IGNORECASE)
HDL_EXTS = (".v", ".sv")

# Category metadata (order breaks ties when counts are equal)
CATEGORIES = [
    {
        "id": "seq",
        "title": "Sequential Storage & Shift Regs",
        "short": "SEQ & SHIFT",
        "dark": {"bar": "#2DD4BF", "bar_text": "#082422", "accent": "#2DD4BF", "card": "#111720", "border": "#223042", "body": "#B8C5D6"},
        "light": {"bar": "#0F766E", "bar_text": "#FFFFFF", "accent": "#0F766E", "card": "#FFFDFA", "border": "#D7CEBD", "body": "#1E293B"},
    },
    {
        "id": "counter",
        "title": "Digital Counters",
        "short": "COUNTERS",
        "dark": {"bar": "#E5A93C", "bar_text": "#241804", "accent": "#E5A93C", "card": "#111720", "border": "#223042", "body": "#B8C5D6"},
        "light": {"bar": "#B45309", "bar_text": "#FFFFFF", "accent": "#B45309", "card": "#FFFDFA", "border": "#D7CEBD", "body": "#1E293B"},
    },
    {
        "id": "comb",
        "title": "Combinational Logic & Routing",
        "short": "COMB",
        "dark": {"bar": "#60A5FA", "bar_text": "#0A1F38", "accent": "#60A5FA", "card": "#111720", "border": "#223042", "body": "#B8C5D6"},
        "light": {"bar": "#1D4ED8", "bar_text": "#FFFFFF", "accent": "#1D4ED8", "card": "#FFFDFA", "border": "#D7CEBD", "body": "#1E293B"},
    },
    {
        "id": "arith",
        "title": "Arithmetic & Data Manipulation",
        "short": "ARITH",
        "dark": {"bar": "#34D399", "bar_text": "#06261B", "accent": "#34D399", "card": "#111720", "border": "#223042", "body": "#B8C5D6"},
        "light": {"bar": "#047857", "bar_text": "#FFFFFF", "accent": "#047857", "card": "#FFFDFA", "border": "#D7CEBD", "body": "#1E293B"},
    },
    {
        "id": "code",
        "title": "Code, Display & Error Checking",
        "short": "CODE",
        "dark": {"bar": "#F472B6", "bar_text": "#320A20", "accent": "#F472B6", "card": "#111720", "border": "#223042", "body": "#B8C5D6"},
        "light": {"bar": "#BE185D", "bar_text": "#FFFFFF", "accent": "#BE185D", "card": "#FFFDFA", "border": "#D7CEBD", "body": "#1E293B"},
    },
    {
        "id": "fsm",
        "title": "Finite State Machines",
        "short": "FSM",
        "dark": {"bar": "#A78BFA", "bar_text": "#1D123A", "accent": "#A78BFA", "card": "#151226", "border": "#3D3163", "body": "#CBD5E1"},
        "light": {"bar": "#6D28D9", "bar_text": "#FFFFFF", "accent": "#6D28D9", "card": "#F5F1FD", "border": "#CFC2EC", "body": "#1E293B"},
    },
]

# Known friendly labels for existing modules (new folders fall back cleanly)
CLEAN_LABELS = {
    "101 Detector Mealy": ("101 Sequence Detector", "Mealy FSM"),
    "Moor Sequence Detector 101 (Overlapping)": ("101 Sequence Detector", "Moore FSM (Overlapping)"),
    "1011 Moore detector (Non overlapping)": ("1011 Sequence Detector", "Moore FSM"),
    "Rising Edge Detector": ("Rising Edge Detector", "Mealy FSM"),
    "Traffic Light": ("Traffic Light Controller", "Moore FSM"),
    "Toggle FSM": ("Toggle FSM", "Moore FSM"),
}

SHORT_LABELS = {
    "8Bit ALU": "8-bit ALU",
    "CLA Logic": "4-bit CLA",
    "Ripple Carry Adder using full adder": "Ripple Adder",
    "BCD adder": "BCD Adder",
    "Substraction 2s Complement 8bit": "8b 2's Comp Sub",
    "Barrel Shifter 8 bit": "8-bit Barrel Shifters",
    "Universal Shift Register 8bit": "8-bit Universal Shift Reg",
    "8bit LFSR": "8-bit LFSR",
    "Mod_N Counter": "Mod-N Counter",
    "BCD to SEVEN Seg": "BCD to 7-Segment",
}

DEFAULT_LINES = {
    "seq": ("SR Latch · D, JK, SR, T Flip-Flops", "SISO/SIPO/PISO/PIPO · 8b USR · LFSR"),
    "counter": ("Sync & Async Up/Down · Up-Down", "Ripple · Ring · Johnson · Mod-N"),
    "comb": ("NAND/NOR/NOT/XNOR · 3b/4b Bus Gates", "4x1 MUX · 1x4 DEMUX · 2x4 DEC · 4x2 ENC"),
    "arith": ("8-bit ALU · 4-bit CLA · Ripple Adder", "BCD Adder · 8b 2's Comp · Barrel L/R"),
    "code": ("BCD to 7-Seg · Binary ↔ Gray", "Even & Odd Parity Gen / Checker"),
    "fsm": ("101 Mealy · 101 & 1011 Moore", "Rising Edge · Toggle · Traffic Light"),
}

KEY_ORDER = [
    "8Bit ALU",
    "CLA Logic",
    "Universal Shift Register 8bit",
    "8bit LFSR",
    "Barrel Shifter 8 bit",
    "Mod_N Counter",
    "BCD adder",
    "BCD to SEVEN Seg",
]


def gh_get(url: str) -> dict | list:
    headers = {
        "User-Agent": "AnasAhmadNirob-Profile-Sync",
        "Accept": "application/vnd.github+json",
    }
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def gh_quote(path: str) -> str:
    return "/".join(urllib.parse.quote(seg, safe="") for seg in path.split("/"))


def classify_path(rel_path: str) -> str:
    p = rel_path.lower()
    if any(k in p for k in ("fsm", "detector", "mealy", "moore", "moor", "traffic", "edge detector", "rising edge", "falling edge", "sequence")):
        return "fsm"
    if any(k in p for k in ("counter", "mod_n", "mod-n", "ripple counter", "ring", "jhonson", "johnson")):
        return "counter"
    if any(k in p for k in ("alu", "adder", "cla", "substract", "subtract", "barrel", "mult", "div", "mac")):
        return "arith"
    if any(k in p for k in ("flip flop", "latch", "shift", "lfsr", "register", "siso", "sipo", "piso", "pipo", "fifo", "ram", "rom", "memory")):
        return "seq"
    if any(k in p for k in ("bcd to", "seven seg", "7-seg", "7seg", "gray", "gary", "parity", "hamming", "crc", "display")):
        return "code"
    return "comb"


def clean_module_name(folder: str) -> str:
    if folder in SHORT_LABELS:
        return SHORT_LABELS[folder]
    name = folder.replace("_", " ").strip()
    name = name.replace("Moor ", "Moore ").replace("Jhonson", "Johnson")
    name = name.replace("Asynchonous", "Asynchronous").replace("Substraction", "Subtraction")
    name = name.replace("Gary", "Gray")
    return re.sub(r"\s+", " ", name)


def shorten(text: str, limit: int = 38) -> str:
    if len(text) <= limit:
        return text
    return text[: limit - 1].rstrip() + "…"


def wrap_two_lines(items: list[str], max_chars: int = 39) -> tuple[str, str]:
    line1, line2 = [], []
    cur = 0
    for item in items:
        sep = 3 if line1 else 0
        if not line2 and cur + sep + len(item) <= max_chars:
            line1.append(item)
            cur += sep + len(item)
        else:
            sep2 = 3 if line2 else 0
            if sum(len(x) for x in line2) + max(0, len(line2) - 1) * 3 + sep2 + len(item) <= max_chars:
                line2.append(item)
            else:
                if line2:
                    line2[-1] = shorten(line2[-1], max_chars)
                break
    l1 = " · ".join(line1) if line1 else shorten(items[0], max_chars)
    l2 = " · ".join(line2) if line2 else ""
    return l1, l2


def analyze_tree(tree: list[dict]) -> dict:
    blobs = [e for e in tree if e.get("type") == "blob"]
    top_dirs = sorted({e["path"].split("/")[0] for e in tree if e.get("type") == "tree" and "/" not in e["path"]})

    hdl_files = [b["path"] for b in blobs if b["path"].lower().endswith(HDL_EXTS)]
    png_files = [b["path"] for b in blobs if b["path"].lower().endswith(".png")]

    designs = []
    testbenches = []
    for path in hdl_files:
        fname = path.rsplit("/", 1)[-1]
        if TB_PATTERN.search(fname):
            testbenches.append(path)
        else:
            designs.append(path)

    # Pair count per category based on design files (fallback to all HDL // 2 if needed)
    cat_counts: dict[str, int] = defaultdict(int)
    cat_top_folders: dict[str, set[str]] = defaultdict(set)
    for path in designs:
        cid = classify_path(path)
        cat_counts[cid] += 1
        cat_top_folders[cid].add(path.split("/")[0])

    total_designs = len(designs)
    total_tbs = len(testbenches)
    total_pairs = min(total_designs, total_tbs) if total_tbs else total_designs
    total_hdl = len(hdl_files)
    total_pngs = len(png_files)

    # Detect FSM folders dynamically (any top-level folder classified as 'fsm')
    fsm_folders = sorted(cat_top_folders["fsm"])
    fsms = []
    for folder in fsm_folders:
        prefix = folder + "/"
        f_hdl = sorted(p for p in hdl_files if p.startswith(prefix))
        f_png = sorted(p for p in png_files if p.startswith(prefix))
        rtl = next((p for p in f_hdl if not TB_PATTERN.search(p.rsplit("/", 1)[-1])), None)
        tb = next((p for p in f_hdl if TB_PATTERN.search(p.rsplit("/", 1)[-1])), None)
        diagram = next((p for p in f_png if "state" in p.lower() or "diagram" in p.lower() or "designer" in p.lower()), None)
        wave = next((p for p in f_png if "wave" in p.lower() or "sim" in p.lower()), None)

        if folder in CLEAN_LABELS:
            name, kind = CLEAN_LABELS[folder]
        else:
            name = clean_module_name(folder)
            low = folder.lower()
            kind = "Mealy FSM" if "mealy" in low else ("Moore FSM" if ("moore" in low or "moor" in low) else "FSM")

        fsms.append({"folder": folder, "name": name, "kind": kind, "rtl": rtl, "tb": tb, "diagram": diagram, "wave": wave})

    # Key non-FSM modules (known featured order first, then ANY newly added HDL folder!)
    non_fsm_dirs = [d for d in top_dirs if d not in fsm_folders]
    featured = [d for d in KEY_ORDER if d in non_fsm_dirs]
    original_known = {
        "2x4 Decoder", "3_bit bus_and_gate", "4_bit bus_or_gate", "4x1 MUX", "4x2 Encoder",
        "8Bit ALU", "8bit LFSR", "BCD adder", "BCD to SEVEN Seg",
        "Binary To Gray And Gary to Binary Converter", "Barrel Shifter 8 bit", "CLA Logic",
        "Counter", "demux 1x4", "Flip Flop(s)", "Mod_N Counter",
        "NAND,NOR,NOT,XNOR gate", "Parity Generator & Checker",
        "Ripple Carry Adder using full adder", "SISO,PISO,SISO,PIPO Shift Register",
        "Substraction 2s Complement 8bit", "Universal Shift Register 8bit", "xorgate3bit bus",
    }
    new_dirs = [
        d for d in non_fsm_dirs
        if d not in original_known
        and d not in CLEAN_LABELS
        and any(p.startswith(d + "/") for p in hdl_files)
    ]
    key_modules = featured + new_dirs[:10]

    # Build card descriptions: keep curated lines when no new modules exist in that category;
    # when new folders are added, guarantee "+NewModule" is always visible within the 46-char card width.
    card_lines: dict[str, tuple[str, str]] = {}
    max_card_chars = 46
    for cat in CATEGORIES:
        cid = cat["id"]
        folders = sorted(cat_top_folders[cid])
        new_in_cat = [clean_module_name(f) for f in folders if f not in original_known and f not in CLEAN_LABELS]
        if cid in DEFAULT_LINES and not new_in_cat:
            card_lines[cid] = DEFAULT_LINES[cid]
        elif cid in DEFAULT_LINES and new_in_cat:
            l1, l2 = DEFAULT_LINES[cid]
            extra_str = shorten(new_in_cat[0], 24)
            if len(new_in_cat) > 1:
                extra_str = shorten(f"{new_in_cat[0]} +{len(new_in_cat) - 1}", 26)
            suffix = f" · +{extra_str}"
            if len(l2) + len(suffix) <= max_card_chars:
                card_lines[cid] = (l1, l2 + suffix)
            else:
                parts = [p.strip() for p in l2.split("·")]
                while parts and len(" · ".join(parts)) + len(suffix) > max_card_chars:
                    parts.pop()
                prefix = " · ".join(parts)
                card_lines[cid] = (l1, f"{prefix}{suffix}" if prefix else f"+{extra_str}")
        else:
            card_lines[cid] = wrap_two_lines([clean_module_name(f) for f in folders], max_chars=max_card_chars)

    # File extension summary (.v vs .sv)
    sv_count = sum(1 for p in hdl_files if p.lower().endswith(".sv"))
    ext_label = ".v/.sv" if sv_count else ".v"

    return {
        "pairs": total_pairs,
        "designs": total_designs,
        "testbenches": total_tbs,
        "total_hdl": total_hdl,
        "ext_label": ext_label,
        "top_dirs": len(top_dirs),
        "total_pngs": total_pngs,
        "cat_counts": dict(cat_counts),
        "fsms": fsms,
        "fsm_count": len(fsms),
        "fsm_png_count": sum(1 for p in png_files if p.split("/")[0] in fsm_folders),
        "key_modules": key_modules,
        "card_lines": card_lines,
        "new_dirs": sorted(new_dirs),
    }


def allocate_bar_widths(ordered_cats: list[dict], counts: dict[str, int], total_width: int = 1096, min_w: int = 72) -> list[int]:
    total = max(1, sum(counts.get(c["id"], 0) for c in ordered_cats))
    active = [c for c in ordered_cats if counts.get(c["id"], 0) > 0]
    if not active:
        return [0] * len(ordered_cats)

    raw = [total_width * counts[c["id"]] / total for c in active]
    widths = [max(min_w, int(round(w))) for w in raw]
    # Rebalance rounding/min-width delta onto the largest segments
    diff = total_width - sum(widths)
    order = sorted(range(len(widths)), key=lambda i: widths[i], reverse=True)
    idx = 0
    while diff != 0:
        i = order[idx % len(order)]
        if diff > 0:
            widths[i] += 1
            diff -= 1
        elif widths[i] > min_w:
            widths[i] -= 1
            diff += 1
        idx += 1

    out = []
    ai = 0
    for c in ordered_cats:
        if counts.get(c["id"], 0) > 0:
            out.append(widths[ai])
            ai += 1
        else:
            out.append(0)
    return out


def render_verilog_map_svg(stats: dict, theme: str, updated_date: str, license_name: str) -> str:
    is_dark = theme == "dark"
    bg = "#0B0F14" if is_dark else "#FBF9F4"
    stroke = "#263344" if is_dark else "#C6BBA6"
    rule = "#1E2A3A" if is_dark else "#E0D8C8"
    kicker = "#2DD4BF" if is_dark else "#0F766E"
    header_right = "#CBD5E1" if is_dark else "#334155"
    title_col = "#F1F5F9" if is_dark else "#0F172A"
    footer_muted = "#9BA9BC" if is_dark else "#475569"
    wf_main = "#F1F5F9" if is_dark else "#0F172A"
    wf_teal = "#2DD4BF" if is_dark else "#0F766E"
    wf_amber = "#E5A93C" if is_dark else "#B45309"
    wf_violet = "#A78BFA" if is_dark else "#6D28D9"
    png_badge = "#C4B5FD" if is_dark else "#6D28D9"

    counts = stats["cat_counts"]
    total = max(1, sum(counts.get(c["id"], 0) for c in CATEGORIES))
    # Sort descending by count, preserving natural order on ties
    ordered = sorted(CATEGORIES, key=lambda c: (-counts.get(c["id"], 0), CATEGORIES.index(c)))
    active = [c for c in ordered if counts.get(c["id"], 0) > 0]
    bar_span = 928
    gap = 5
    usable = bar_span - gap * max(0, len(active) - 1)
    widths = allocate_bar_widths(ordered, counts, total_width=usable, min_w=96)

    bar_parts = []
    x = 0
    for c, w in zip(ordered, widths):
        if w <= 0:
            continue
        cnt = counts.get(c["id"], 0)
        pct = round(100 * cnt / total)
        pal = c[theme]
        if w >= 195:
            label = f"{cnt} · {c['short']} ({pct}%)"
        elif w >= 145:
            label = f"{cnt} · {c['short']}"
        else:
            label = f"{cnt} · {c['short'].split()[0]}"
        bar_parts.append(
            f'    <rect x="{x}" y="0" width="{w}" height="46" rx="7" fill="{pal["bar"]}"/>\n'
            f'    <text x="{x + w / 2:.1f}" y="29" text-anchor="middle" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="13.5" font-weight="700" fill="{pal["bar_text"]}">{html.escape(label)}</text>'
        )
        x += w + gap

    # Spacious 2 x 3 grid inside 1000px viewBox for effortless reading at GitHub README width
    card_parts = []
    card_w, card_h = 454, 106
    positions = [
        (36, 150), (510, 150),
        (36, 274), (510, 274),
        (36, 398), (510, 398),
    ]
    for c, (cx, cy) in zip(ordered, positions):
        pal = c[theme]
        cnt = counts.get(c["id"], 0)
        l1, l2 = stats["card_lines"][c["id"]]
        title_svg = html.escape(c["title"])
        if c["id"] == "fsm" and stats["fsm_png_count"] > 0:
            title_svg += (
                f'  <tspan font-size="13.5" font-weight="600" fill="{png_badge}" '
                f'font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">'
                f'+{stats["fsm_png_count"]} PNGs</tspan>'
            )
        card_parts.append(
            f'  <g transform="translate({cx}, {cy})">\n'
            f'    <rect x="0" y="0" width="{card_w}" height="{card_h}" rx="10" fill="{pal["card"]}" stroke="{pal["border"]}" stroke-width="1.2"/>\n'
            f'    <rect x="0" y="0" width="5" height="{card_h}" rx="2.5" fill="{pal["accent"]}"/>\n'
            f'    <text x="22" y="34" font-family="system-ui, -apple-system, \'Segoe UI\', sans-serif" font-size="19.5" font-weight="700" fill="{title_col}">{title_svg}</text>\n'
            f'    <text x="{card_w - 20}" y="35" text-anchor="end" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="21" font-weight="700" fill="{pal["accent"]}">{cnt}</text>\n'
            f'    <text x="22" y="64" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="14.5" fill="{pal["body"]}">{html.escape(l1)}</text>\n'
            f'    <text x="22" y="87" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="14.5" fill="{pal["body"]}">{html.escape(l2)}</text>\n'
            f'  </g>'
        )

    right_summary = f'{stats["pairs"]} PAIRS · {stats["total_hdl"]} {stats["ext_label"]} FILES · {stats["total_pngs"]} PNGs'
    short_lic = license_name.replace(" License", "").upper()
    footer_right = f'{short_lic} · {stats["top_dirs"]} DIRS · SYNCED {updated_date}'

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="552" viewBox="0 0 1000 552" role="img" aria-labelledby="title desc">\n'
        f'  <title id="title">Verilog-HDL-Initial-Stage Architecture Coverage Map</title>\n'
        f'  <desc id="desc">Auto-synced proportional breakdown of {stats["pairs"]} Verilog HDL design and testbench pairs ({stats["total_hdl"]} {stats["ext_label"]} files and {stats["total_pngs"]} PNGs) across 6 digital design categories.</desc>\n\n'
        f'  <rect x="10" y="8" width="980" height="536" rx="14" fill="{bg}" stroke="{stroke}" stroke-width="1.5"/>\n\n'
        f'  <text x="36" y="48" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="15.5" font-weight="700" letter-spacing="1.1" fill="{kicker}">VERILOG-HDL-INITIAL-STAGE // LIVE RTL MAP</text>\n'
        f'  <text x="964" y="48" text-anchor="end" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="14" font-weight="600" letter-spacing="0.6" fill="{header_right}">{html.escape(right_summary)}</text>\n'
        f'  <line x1="36" y1="66" x2="964" y2="66" stroke="{rule}" stroke-width="1.2"/>\n\n'
        f'  <g transform="translate(36, 84)">\n' + "\n\n".join(bar_parts) + "\n  </g>\n\n"
        + "\n\n".join(card_parts) + "\n\n"
        f'  <text x="36" y="527" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="13.5" fill="{footer_muted}">FLOW: <tspan fill="{wf_main}" font-weight="600">RTL ({stats["ext_label"]})</tspan> → <tspan fill="{wf_teal}" font-weight="600">iverilog</tspan> → <tspan fill="{wf_main}" font-weight="600">vvp (.vcd)</tspan> → <tspan fill="{wf_amber}" font-weight="600">GTKWave</tspan> + <tspan fill="{wf_violet}" font-weight="600">Diagrams</tspan></text>\n'
        f'  <text x="964" y="527" text-anchor="end" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="13" fill="{footer_muted}">{html.escape(footer_right)}</text>\n'
        f'</svg>\n'
    )


def update_companion_svgs(stats: dict) -> None:
    p = stats["pairs"]
    h = stats["total_hdl"]
    f = stats["fsm_count"]
    ext = stats["ext_label"]

    for name in ("header-dark.svg", "header-light.svg"):
        path = ASSETS / name
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        text = re.sub(r">\d+ MODULES<", f">{p} MODULES<", text)
        text = re.sub(r">FSM · \d+<", f">FSM · {f}<", text)
        text = re.sub(r">\d+ RTL \+ TB Pairs<", f">{p} RTL + TB Pairs<", text)
        text = re.sub(r">\d+ (?:\.v|\.v/\.sv) Files<", f">{h} {ext} Files<", text)
        text = re.sub(r">\d+ Verified FSMs<", f">{f} Verified FSMs<", text)
        path.write_text(text, encoding="utf-8")

    for name in ("roadmap-dark.svg", "roadmap-light.svg"):
        path = ASSETS / name
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        text = re.sub(r">\d+ RTL \+ TB Pairs<", f">{p} RTL + TB Pairs<", text)
        text = re.sub(r">\d+ Verified FSMs<", f">{f} Verified FSMs<", text)
        path.write_text(text, encoding="utf-8")

    for name in ("technical-dark.svg", "technical-light.svg"):
        path = ASSETS / name
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        text = re.sub(r">\d+ Pairs<", f">{p} Pairs<", text)
        text = re.sub(r">\d+ FSMs<", f">{f} FSMs<", text)
        path.write_text(text, encoding="utf-8")

    for name in ("about-dark.svg", "about-light.svg"):
        path = ASSETS / name
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        text = re.sub(
            r">\d+ Verilog Pairs · \d+ (?:\.v|\.v/\.sv) Files · \d+ FSMs<",
            f">{p} Verilog Pairs · {h} {ext} Files · {f} FSMs<",
            text,
        )
        path.write_text(text, encoding="utf-8")

    for name in ("conn-2-dark.svg", "conn-2-light.svg"):
        path = ASSETS / name
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        text = re.sub(
            r"\[\s*\d+ PAIRS · \d+ (?:\.v|\.v/\.sv)\s*\]",
            f"[ {p} PAIRS · {h} {ext} ]",
            text,
        )
        path.write_text(text, encoding="utf-8")

    for name in ("link-verilog-dark.svg", "link-verilog-light.svg"):
        path = ASSETS / name
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        text = re.sub(
            r">\d+ Modules · \d+ (?:\.v|\.v/\.sv)<",
            f">{p} Modules · {h} {ext}<",
            text,
        )
        path.write_text(text, encoding="utf-8")


def replace_block(text: str, name: str, content: str) -> str:
    start = f"<!-- {name}:START -->"
    end = f"<!-- {name}:END -->"
    pattern = re.compile(re.escape(start) + r".*?" + re.escape(end), re.DOTALL)
    replacement = f"{start}\n{content}\n{end}"
    if pattern.search(text):
        return pattern.sub(replacement, text, count=1)
    return text


def build_verilog_section(stats: dict, updated_date: str, license_name: str) -> str:
    fsm_rows = []
    for item in stats["fsms"]:
        links = []
        if item["rtl"]:
            links.append(f'[RTL]({REPO_URL}/blob/{BRANCH}/{gh_quote(item["rtl"])})')
        if item["tb"]:
            links.append(f'[TB]({REPO_URL}/blob/{BRANCH}/{gh_quote(item["tb"])})')
        if item["diagram"]:
            links.append(f'[Diagram]({REPO_URL}/blob/{BRANCH}/{gh_quote(item["diagram"])})')
        if item["wave"]:
            links.append(f'[Wave]({REPO_URL}/blob/{BRANCH}/{gh_quote(item["wave"])})')
        fsm_rows.append(f'| {item["name"]} | {item["kind"]} | {" · ".join(links)} |')

    key_links = " · ".join(
        f'[{clean_module_name(d)}]({REPO_URL}/tree/{BRANCH}/{gh_quote(d)})'
        for d in stats["key_modules"]
    )

    ext = stats["ext_label"]
    return "\n".join([
        f'[**{REPO}**]({REPO_URL}) — **{stats["pairs"]} paired modules** ({stats["total_hdl"]} `{ext}` files) simulated with **Icarus Verilog & GTKWave** · *synced `{updated_date}`*.',
        "",
        '<picture>',
        '  <source media="(prefers-color-scheme: dark)" srcset="./assets/verilog-map-dark.svg" />',
        '  <source media="(prefers-color-scheme: light)" srcset="./assets/verilog-map-light.svg" />',
        f'  <img alt="Auto-synced architecture coverage map of {stats["pairs"]} Verilog HDL design and testbench pairs across 6 categories" src="./assets/verilog-map-dark.svg" width="100%" />',
        '</picture>',
        "",
        '**Style:** Two-always-block FSMs · parameterized states · async reset · VCD waveforms.',
        "",
        '<details>',
        f'<summary><strong>Browse All {stats["fsm_count"]} Verified FSMs &amp; Key RTL Modules</strong></summary>',
        "",
        '| Module | Type | Links |',
        '| :--- | :--- | :--- |',
        *fsm_rows,
        "",
        f'**More Key Modules:** {key_links}',
        "",
        '</details>',
    ])


def update_readme(stats: dict, updated_date: str, license_name: str) -> None:
    text = README.read_text(encoding="utf-8")
    badge = (
        f'[![Verilog](https://img.shields.io/badge/Verilog-{stats["pairs"]}-0F766E'
        f'?style=flat-square&labelColor=111720&logo=github&logoColor=2DD4BF)]({REPO_URL})'
    )
    highlights = (
        f'| **Highlights** | {stats["pairs"]} Verilog pairs ({stats["total_hdl"]} `{stats["ext_label"]}` files) · '
        f'{stats["fsm_count"]} FSMs with waveforms · 3 hardware designs |'
    )
    # Update inline Verilog badges everywhere (top + footer) without HTML comments breaking rows
    text = re.sub(r"badge/Verilog-\d+-0F766E", f'badge/Verilog-{stats["pairs"]}-0F766E', text)
    # Replace the Highlights table row in place (keeps GFM table unbroken — no HTML comments mid-table)
    text = re.sub(r"^\| \*\*Highlights\*\* \|.*\|$", highlights, text, count=1, flags=re.MULTILINE)
    text = replace_block(text, "VERILOG-SECTION", build_verilog_section(stats, updated_date, license_name))
    README.write_text(text, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tree-json", type=Path, help="Optional local Git tree JSON for offline testing")
    parser.add_argument("--updated-date", default=None, help="Override YYYY-MM-DD date when using --tree-json")
    parser.add_argument("--dry-run", action="store_true", help="Print computed stats without modifying files")
    args = parser.parse_args()

    if args.tree_json:
        raw = args.tree_json.read_text(encoding="utf-8")
        tree_data = json.loads(raw[raw.index("{"):])
        updated_date = args.updated_date or "2026-12-24"
        license_name = "MIT License"
    else:
        try:
            tree_data = gh_get(f"{API_BASE}/git/trees/{BRANCH}?recursive=1")
            repo_meta = gh_get(API_BASE)
            commits = gh_get(f"{API_BASE}/commits?sha={BRANCH}&per_page=1")
        except urllib.error.URLError as exc:
            print(f"ERROR: GitHub API request failed: {exc}", file=sys.stderr)
            return 1
        updated_date = commits[0]["commit"]["committer"]["date"][:10] if commits else "unknown"
        lic = repo_meta.get("license") or {}
        license_name = lic.get("name") or "MIT License"

    stats = analyze_tree(tree_data["tree"])
    print(json.dumps({
        "pairs": stats["pairs"],
        "designs": stats["designs"],
        "testbenches": stats["testbenches"],
        "total_hdl": stats["total_hdl"],
        "top_dirs": stats["top_dirs"],
        "total_pngs": stats["total_pngs"],
        "fsm_count": stats["fsm_count"],
        "cat_counts": stats["cat_counts"],
        "updated_date": updated_date,
        "license": license_name,
    }, indent=2))

    if args.dry_run:
        return 0

    (ASSETS / "verilog-map-dark.svg").write_text(
        render_verilog_map_svg(stats, "dark", updated_date, license_name), encoding="utf-8"
    )
    (ASSETS / "verilog-map-light.svg").write_text(
        render_verilog_map_svg(stats, "light", updated_date, license_name), encoding="utf-8"
    )
    update_companion_svgs(stats)
    update_readme(stats, updated_date, license_name)
    print("Updated README.md and all SVGs cleanly.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
