#!/usr/bin/env python3
"""
Live Repository Telemetry Extractor (ZERO Guessed Stats)
========================================================
Parses the live repository directly at render time:
  - `js/data/usaaao_index.js` + `js/data/rotations_data.js` + `js/data/modules.js`
    (via Node ESM import for exact canonical counts)
  - `docs/archive_audit_report.md` (cross-check)
  - `assets/img/figures/` (`usaaao_fr/`, `usaaao_nao/`, `potd/`, `rotations/`)
  - `handouts/` (live handout pages & T1 first-principles chapters)
"""

from __future__ import annotations

import json
import subprocess
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Dict

REPO_ROOT = Path(__file__).resolve().parent.parent.parent


@dataclass
class RepoTelemetry:
    total_problems: int
    usaaao_total: int
    usaaao_practice: int
    usaaao_first_round: int
    usaaao_nao: int
    total_potds: int
    potd_start_date: str
    potd_end_date: str
    total_potws: int
    total_potms: int
    total_rotations: int
    total_svgs: int
    svg_breakdown: Dict[str, int]
    total_modules: int
    theory_modules: int
    data_modules: int
    obs_modules: int
    handout_module_pages: int
    handout_t1_published_chapters: int

    def to_dict(self) -> Dict[str, object]:
        return asdict(self)


def collect_telemetry(repo_root: Path = REPO_ROOT) -> RepoTelemetry:
    """Compute exact live telemetry directly from repository source files."""
    node_script = """
    import * as idx from './js/data/usaaao_index.js';
    import * as rot from './js/data/rotations_data.js';
    import * as mod from './js/data/modules.js';

    const byRound = {};
    const uniqueIds = new Set();
    for (const p of idx.USAAAO_PROBLEMS) {
      byRound[p.round] = (byRound[p.round] || 0) + 1;
      uniqueIds.add(p.uniqueId || p.id);
    }
    for (const p of rot.potdProblems) uniqueIds.add(p.uniqueId);
    for (const p of rot.potwProblems) uniqueIds.add(p.uniqueId);
    for (const p of rot.potmProblems) uniqueIds.add(p.uniqueId);

    const potdDates = rot.potdProblems.map(p => p.date).filter(Boolean).sort();
    const byTrack = { T: 0, D: 0, O: 0 };
    for (const m of mod.MODULES) {
      const k = m.code[0];
      if (k in byTrack) byTrack[k] += 1;
    }

    console.log(JSON.stringify({
      total_problems: uniqueIds.size,
      usaaao_total: idx.USAAAO_PROBLEMS.length,
      usaaao_practice: byRound['Practice Round'] || 0,
      usaaao_first_round: byRound['First Round'] || 0,
      usaaao_nao: byRound['NAO / Second Round'] || 0,
      total_potds: rot.potdProblems.length,
      potd_start_date: potdDates[0] || '',
      potd_end_date: potdDates[potdDates.length - 1] || '',
      total_potws: rot.potwProblems.length,
      total_potms: rot.potmProblems.length,
      total_rotations: rot.potdProblems.length + rot.potwProblems.length + rot.potmProblems.length,
      total_modules: mod.MODULES.length,
      theory_modules: byTrack.T,
      data_modules: byTrack.D,
      obs_modules: byTrack.O,
    }));
    """
    proc = subprocess.run(
        ["node", "--input-type=module", "-e", node_script],
        cwd=str(repo_root),
        capture_output=True,
        text=True,
        check=True,
    )
    js_data = json.loads(proc.stdout.strip().splitlines()[-1])

    # Count tracked SVGs across assets/img/figures/
    fig_root = repo_root / "assets" / "img" / "figures"
    svg_breakdown: Dict[str, int] = {}
    for sub in ("usaaao_fr", "usaaao_nao", "potd", "rotations"):
        sub_dir = fig_root / sub
        svg_breakdown[sub] = len(list(sub_dir.glob("*.svg"))) if sub_dir.exists() else 0
    total_svgs = sum(svg_breakdown.values())

    # Cross-check tracked SVGs against all *.svg recursively under assets/img/figures/
    all_svgs_recursive = len(list(fig_root.rglob("*.svg")))
    assert total_svgs == all_svgs_recursive, (
        f"SVG subdir sum ({total_svgs}) != recursive count ({all_svgs_recursive})"
    )

    # Count live handouts
    handouts_dir = repo_root / "handouts"
    handout_module_pages = len(
        [p for p in handouts_dir.glob("*.html") if p.stat().st_size > 1000]
    )
    t1_dir = handouts_dir / "t1_chapters"
    handout_t1_published_chapters = (
        len([p for p in t1_dir.glob("*.html") if p.stat().st_size > 1000])
        if t1_dir.exists()
        else 0
    )

    # Cross-check archive_audit_report.md
    audit_md = (repo_root / "docs" / "archive_audit_report.md").read_text(encoding="utf-8")
    assert f"**{js_data['total_problems']}**" in audit_md, (
        f"Audit report mismatch: expected **{js_data['total_problems']}** in docs/archive_audit_report.md"
    )

    return RepoTelemetry(
        total_problems=js_data["total_problems"],
        usaaao_total=js_data["usaaao_total"],
        usaaao_practice=js_data["usaaao_practice"],
        usaaao_first_round=js_data["usaaao_first_round"],
        usaaao_nao=js_data["usaaao_nao"],
        total_potds=js_data["total_potds"],
        potd_start_date=js_data["potd_start_date"],
        potd_end_date=js_data["potd_end_date"],
        total_potws=js_data["total_potws"],
        total_potms=js_data["total_potms"],
        total_rotations=js_data["total_rotations"],
        total_svgs=total_svgs,
        svg_breakdown=svg_breakdown,
        total_modules=js_data["total_modules"],
        theory_modules=js_data["theory_modules"],
        data_modules=js_data["data_modules"],
        obs_modules=js_data["obs_modules"],
        handout_module_pages=handout_module_pages,
        handout_t1_published_chapters=handout_t1_published_chapters,
    )


if __name__ == "__main__":
    t = collect_telemetry()
    print("=== VERIFIED LIVE REPO TELEMETRY ===")
    print(json.dumps(t.to_dict(), indent=2))
