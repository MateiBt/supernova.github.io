#!/usr/bin/env python3
"""
SAC 2026 Authoritative Post-Competition Statistics Generator & Verifier
=======================================================================
Builds `data/sac2026_stats.json` and programmatically cross-checks every
standing, candidate Bib code, score, tie-breaker, country count, regional sum,
mean, median, and standard deviation against `competitions.html` and the
verified sponsor assets in `assets/img/sponsors/`.

Public Privacy Rule:
  Stores ONLY Candidate Bib Codes (`SNG-2026-10XX`), official public team /
  callsign labels, country codes, and aggregate statistics — zero student
  legal names or email addresses.
"""

from __future__ import annotations

import json
import math
import re
import statistics
from collections import Counter
from pathlib import Path
from typing import Any, Dict, List

REPO_ROOT = Path(__file__).resolve().parent.parent
COMPETITIONS_HTML = REPO_ROOT / "competitions.html"
SPONSORS_DIR = REPO_ROOT / "assets" / "img" / "sponsors"
OUTPUT_JSON = REPO_ROOT / "data" / "sac2026_stats.json"


def _parse_competitions_html() -> Dict[str, Any]:
    """Extract OFFICIAL_FINAL_STANDINGS and student counts from competitions.html for cross-verification."""
    html_text = COMPETITIONS_HTML.read_text(encoding="utf-8")

    m_stand = re.search(
        r"const OFFICIAL_FINAL_STANDINGS = \[(.*?)\];", html_text, re.S
    )
    if not m_stand:
        raise RuntimeError("Could not locate OFFICIAL_FINAL_STANDINGS in competitions.html")

    standings = []
    for line in m_stand.group(1).strip().splitlines():
        line = line.strip().rstrip(",")
        if not line.startswith("{"):
            continue
        as_json = re.sub(r"(\b[A-Za-z_]\w*)\s*:", r'"\1":', line)
        standings.append(json.loads(as_json))

    m_reg = re.search(
        r"const REGISTERED_PARTICIPANTS = \[(.*?)\]\.map", html_text, re.S
    )
    if not m_reg:
        raise RuntimeError("Could not locate REGISTERED_PARTICIPANTS in competitions.html")

    participants = json.loads("[" + m_reg.group(1) + "]")
    students = [p for p in participants if not p.get("isAdmin")]
    return {
        "standings": standings,
        "students": students,
    }


def build_dataset() -> Dict[str, Any]:
    """Construct the authoritative SAC 2026 dataset with full computed summaries."""
    grand_final_standings: List[Dict[str, Any]] = [
        {
            "rank": 1,
            "bibs": ["SNG-2026-1039"],
            "bib_display": "SNG-2026-1039",
            "entry_type": "solo",
            "callsign": "Monoatomic Molecule",
            "country": "Romania",
            "country_codes": ["RO"],
            "score": 37.0,
            "max_score": 45.0,
            "score_pct": round(37.0 / 45.0 * 100.0, 1),
            "tie_breaker": 4.43,
            "medal": "Gold Medal",
            "tier": "gold",
            "note": "Won 37-37 tie for 1st by +0.12 TB",
        },
        {
            "rank": 2,
            "bibs": ["SNG-2026-1025", "SNG-2026-1030"],
            "bib_display": "SNG-2026-1025 & 1030",
            "bib_display_full": "SNG-2026-1025 & SNG-2026-1030",
            "entry_type": "duo",
            "callsign": "Team Tefla",
            "country": "Türkiye",
            "country_codes": ["TR"],
            "score": 37.0,
            "max_score": 45.0,
            "score_pct": round(37.0 / 45.0 * 100.0, 1),
            "tie_breaker": 4.31,
            "medal": "Silver Medal",
            "tier": "silver",
        },
        {
            "rank": 3,
            "bibs": ["SNG-2026-1001", "SNG-2026-1019"],
            "bib_display": "SNG-2026-1001 & 1019",
            "bib_display_full": "SNG-2026-1001 & SNG-2026-1019",
            "entry_type": "duo",
            "callsign": "Team λεμμα",
            "subtitle": "Eurasia Duo",
            "country": "Romania / Mongolia",
            "country_codes": ["RO", "MN"],
            "score": 35.0,
            "max_score": 45.0,
            "score_pct": round(35.0 / 45.0 * 100.0, 1),
            "tie_breaker": 4.50,
            "medal": "Silver Medal",
            "tier": "silver",
        },
        {
            "rank": 4,
            "bibs": ["SNG-2026-1010"],
            "bib_display": "SNG-2026-1010",
            "entry_type": "solo",
            "callsign": "Solo",
            "country": "Romania",
            "country_codes": ["RO"],
            "score": 34.0,
            "max_score": 45.0,
            "score_pct": round(34.0 / 45.0 * 100.0, 1),
            "tie_breaker": 4.28,
            "medal": "Silver Medal",
            "tier": "silver",
        },
        {
            "rank": 5,
            "bibs": ["SNG-2026-1013"],
            "bib_display": "SNG-2026-1013",
            "entry_type": "solo",
            "callsign": "Patei",
            "country": "Romania",
            "country_codes": ["RO"],
            "score": 33.0,
            "max_score": 45.0,
            "score_pct": round(33.0 / 45.0 * 100.0, 1),
            "tie_breaker": 4.55,
            "medal": "Silver Medal",
            "tier": "silver",
        },
        {
            "rank": 6,
            "bibs": ["SNG-2026-1008"],
            "bib_display": "SNG-2026-1008",
            "entry_type": "solo",
            "callsign": "Solo",
            "country": "Romania",
            "country_codes": ["RO"],
            "score": 33.0,
            "max_score": 45.0,
            "score_pct": round(33.0 / 45.0 * 100.0, 1),
            "tie_breaker": 4.08,
            "medal": "Bronze Medal",
            "tier": "bronze",
        },
        {
            "rank": 7,
            "bibs": ["SNG-2026-1003"],
            "bib_display": "SNG-2026-1003",
            "entry_type": "solo",
            "callsign": "Astrobros (Solo)",
            "country": "Romania",
            "country_codes": ["RO"],
            "score": 31.0,
            "max_score": 45.0,
            "score_pct": round(31.0 / 45.0 * 100.0, 1),
            "tie_breaker": 3.84,
            "medal": "Bronze Medal",
            "tier": "bronze",
        },
        {
            "rank": 8,
            "bibs": ["SNG-2026-1023"],
            "bib_display": "SNG-2026-1023",
            "entry_type": "solo",
            "callsign": "Solo",
            "country": "Türkiye",
            "country_codes": ["TR"],
            "score": 28.0,
            "max_score": 45.0,
            "score_pct": round(28.0 / 45.0 * 100.0, 1),
            "tie_breaker": 3.23,
            "medal": "Bronze Medal",
            "tier": "bronze",
        },
        {
            "rank": 9,
            "bibs": ["SNG-2026-1006"],
            "bib_display": "SNG-2026-1006",
            "entry_type": "solo",
            "callsign": "Solo",
            "country": "India",
            "country_codes": ["IN"],
            "score": 27.0,
            "max_score": 45.0,
            "score_pct": round(27.0 / 45.0 * 100.0, 1),
            "tie_breaker": 3.59,
            "medal": "Bronze Medal",
            "tier": "bronze",
        },
        {
            "rank": 10,
            "bibs": ["SNG-2026-1011"],
            "bib_display": "SNG-2026-1011",
            "entry_type": "solo",
            "callsign": "Solo",
            "country": "Indonesia",
            "country_codes": ["ID"],
            "score": 26.0,
            "max_score": 45.0,
            "score_pct": round(26.0 / 45.0 * 100.0, 1),
            "tie_breaker": 3.62,
            "medal": "Bronze Medal",
            "tier": "bronze",
        },
        {
            "rank": 11,
            "bibs": ["SNG-2026-1033"],
            "bib_display": "SNG-2026-1033",
            "entry_type": "solo",
            "callsign": "Solo",
            "country": "Indonesia",
            "country_codes": ["ID"],
            "score": 25.0,
            "max_score": 45.0,
            "score_pct": round(25.0 / 45.0 * 100.0, 1),
            "tie_breaker": 4.80,
            "medal": "Honorable Mention",
            "tier": "honorable",
            "highest_tb": True,
        },
        {
            "rank": 12,
            "bibs": ["SNG-2026-1038", "SNG-2026-1041"],
            "bib_display": "SNG-2026-1038 & 1041",
            "bib_display_full": "SNG-2026-1038 & SNG-2026-1041",
            "entry_type": "duo",
            "callsign": "Team Alternosteaua",
            "country": "Romania",
            "country_codes": ["RO"],
            "score": 25.0,
            "max_score": 45.0,
            "score_pct": round(25.0 / 45.0 * 100.0, 1),
            "tie_breaker": 4.58,
            "medal": "Honorable Mention",
            "tier": "honorable",
        },
        {
            "rank": 13,
            "bibs": ["SNG-2026-1029"],
            "bib_display": "SNG-2026-1029",
            "entry_type": "solo",
            "callsign": "Geltner",
            "country": "USA",
            "country_codes": ["US"],
            "score": 25.0,
            "max_score": 45.0,
            "score_pct": round(25.0 / 45.0 * 100.0, 1),
            "tie_breaker": 4.02,
            "medal": "Honorable Mention",
            "tier": "honorable",
        },
        {
            "rank": 14,
            "bibs": ["SNG-2026-1012"],
            "bib_display": "SNG-2026-1012",
            "entry_type": "solo",
            "callsign": "Amine",
            "country": "Algeria",
            "country_codes": ["DZ"],
            "score": 21.0,
            "max_score": 45.0,
            "score_pct": round(21.0 / 45.0 * 100.0, 1),
            "tie_breaker": 3.67,
            "medal": "Honorable Mention",
            "tier": "honorable",
        },
        {
            "rank": 15,
            "bibs": ["SNG-2026-1015"],
            "bib_display": "SNG-2026-1015",
            "entry_type": "solo",
            "callsign": "Solo",
            "country": "USA",
            "country_codes": ["US"],
            "score": 20.0,
            "max_score": 45.0,
            "score_pct": round(20.0 / 45.0 * 100.0, 1),
            "tie_breaker": 4.20,
            "medal": "Honorable Mention",
            "tier": "honorable",
        },
    ]

    countries_raw = [
        {"country": "Romania", "code": "RO", "region": "Europe", "count": 13},
        {"country": "Indonesia", "code": "ID", "region": "Asia", "count": 9},
        {"country": "India", "code": "IN", "region": "Asia", "count": 6},
        {"country": "USA", "code": "US", "region": "North America", "count": 3},
        {"country": "Türkiye", "code": "TR", "region": "Europe / West Asia (Türkiye)", "count": 3},
        {"country": "Australia", "code": "AU", "region": "Oceania", "count": 2},
        {"country": "Ethiopia", "code": "ET", "region": "Africa", "count": 2},
        {"country": "Moldova", "code": "MD", "region": "Europe", "count": 1},
        {"country": "Philippines", "code": "PH", "region": "Asia", "count": 1},
        {"country": "Algeria", "code": "DZ", "region": "Africa", "count": 1},
        {"country": "Mongolia", "code": "MN", "region": "Asia", "count": 1},
        {"country": "Brazil", "code": "BR", "region": "South America", "count": 1},
    ]

    total_competitors = sum(c["count"] for c in countries_raw)
    countries = [
        {**c, "share_pct": round(c["count"] / total_competitors * 100.0, 1)}
        for c in countries_raw
    ]

    region_order = [
        "Asia",
        "Europe",
        "Africa",
        "North America",
        "Europe / West Asia (Türkiye)",
        "Oceania",
        "South America",
    ]
    region_counts: Dict[str, int] = {r: 0 for r in region_order}
    for c in countries:
        region_counts[c["region"]] += c["count"]

    regions = [
        {
            "region": r,
            "count": region_counts[r],
            "share_pct": round(region_counts[r] / total_competitors * 100.0, 1),
        }
        for r in region_order
    ]

    country_counts_list = [c["count"] for c in countries]
    country_mean = round(statistics.mean(country_counts_list), 2)
    country_median = round(statistics.median(country_counts_list), 2)
    country_sd = round(statistics.stdev(country_counts_list), 2)

    gf_scores = [e["score"] for e in grand_final_standings]
    gf_mean = round(statistics.mean(gf_scores), 2)
    gf_median = round(statistics.median(gf_scores), 2)
    gf_sd = round(statistics.stdev(gf_scores), 2)
    gf_min = min(gf_scores)
    gf_max = max(gf_scores)
    gf_top_margin_tb = round(
        grand_final_standings[0]["tie_breaker"] - grand_final_standings[1]["tie_breaker"],
        2,
    )
    highest_tb_entry = max(grand_final_standings, key=lambda e: e["tie_breaker"])

    finalist_solo_count = sum(1 for e in grand_final_standings if e["entry_type"] == "solo")
    finalist_duo_count = sum(1 for e in grand_final_standings if e["entry_type"] == "duo")
    finalist_individual_bibs = sum(len(e["bibs"]) for e in grand_final_standings)
    finalist_country_codes = sorted({code for e in grand_final_standings for code in e["country_codes"]})

    sponsors = [
        {
            "id": "software_bisque",
            "name": "Software Bisque",
            "logo_files": ["assets/img/sponsors/software_bisque.png"],
            "prize_summary": "TheSky™ Imaging Bundle · $695",
        },
        {
            "id": "aries_productions",
            "name": "Aries Productions",
            "logo_files": ["assets/img/sponsors/aries_productions.png"],
            "prize_summary": "3× Astro Pixel Processor Lifetime Licenses",
        },
        {
            "id": "axilone_siril",
            "name": "Axilone & Siril",
            "logo_files": [
                "assets/img/sponsors/axilone.png",
                "assets/img/sponsors/siril.png",
            ],
            "prize_summary": "Mastering image processing with Siril Books",
        },
        {
            "id": "pavonis",
            "name": "Pavonis Interactive",
            "logo_files": ["assets/img/sponsors/pavonis.png"],
            "prize_summary": "Terra Invicta Steam Keys",
        },
        {
            "id": "universe_sandbox",
            "name": "Giant Army",
            "logo_files": ["assets/img/sponsors/universe_sandbox.png"],
            "prize_summary": "Universe Sandbox Steam Keys",
        },
        {
            "id": "ksp",
            "name": "Kerbal Space Program",
            "logo_files": ["assets/img/sponsors/ksp.png"],
            "prize_summary": "KSP Steam Keys",
        },
        {
            "id": "jundroo",
            "name": "Jundroo Games",
            "logo_files": ["assets/img/sponsors/jundroo.png"],
            "prize_summary": "Juno: New Origins Steam Keys",
        },
        {
            "id": "aops",
            "name": "Art of Problem Solving",
            "logo_files": ["assets/img/sponsors/aops.png"],
            "prize_summary": "AoPS $25 Vouchers",
        },
        {
            "id": "photopills",
            "name": "PhotoPills",
            "logo_files": ["assets/img/sponsors/photopills.png"],
            "prize_summary": "Podium iOS / Android Licenses",
            "icon_with_wordmark": True,
        },
    ]

    dataset: Dict[str, Any] = {
        "schema_version": "1.0.0",
        "privacy_policy": "Public Candidate Bib Codes, official callsigns, country codes, and aggregate statistics only. No student legal names or contact emails.",
        "event": {
            "id": "SAC-2026",
            "title": "Supernova Astrophysics Cup — Autumn 2026 (SAC 2026)",
            "short_title": "SAC 2026",
            "dates": "14–21 November 2026",
            "status": "Completed · Official Results Validated",
            "website": "supernovaguide.com/competitions.html",
            "prize_pool_usd_display": "$2,300+",
            "official_sponsors_count": len(sponsors),
            "next_season": {
                "title": "Supernova Winter Cup 2027",
                "date": "February 2027",
                "status": "Registration Opening Soon",
            },
            "structure": [
                {
                    "stage": "Phase 1: Open Qualifier",
                    "date": "14 Nov 2026",
                    "status": "Completed",
                    "questions": 30,
                    "format": "30 MCQs",
                    "duration_minutes": 60,
                    "windows": [
                        {"label": "Window A", "time_ut": "10:00–11:00 UT"},
                        {"label": "Window B", "time_ut": "18:00–19:00 UT"},
                    ],
                },
                {
                    "stage": "Phase 2: Semifinals",
                    "date": "Merged",
                    "status": "Skipped · Merged into Grand Final",
                },
                {
                    "stage": "Official Warm-Up Mock",
                    "date": "19 Nov 2026",
                    "status": "Completed",
                },
                {
                    "stage": "Grand Final: The POTD War",
                    "date": "21 Nov 2026",
                    "status": "Completed",
                    "questions": 45,
                    "breakdown": {"easy": 10, "medium": 20, "hard": 15},
                    "duration_minutes": 90,
                    "scoring": "+1.0 pt/correct, 0 negative marking",
                    "tie_breaker_rule": "Average difficulty weight (TB) of solved problems",
                },
            ],
        },
        "cohort": {
            "unique_verified_competitors": total_competitors,
            "raw_registrations": 52,
            "duplicates_merged": 9,
            "countries_count": len(countries),
            "inhabited_continents": 6,
            "cities_worldwide": 28,
            "country_distribution_stats": {
                "mean": country_mean,
                "median": country_median,
                "sd_sample": country_sd,
            },
            "countries": countries,
            "regions": regions,
            "largest_school_delegations": [
                {"school": 'C.N. "Ion C. Brătianu" Pitești', "country": "Romania", "code": "RO", "count": 4},
                {"school": "MAN 2 Pekanbaru", "country": "Indonesia", "code": "ID", "count": 3},
                {"school": "SMAN 1 Tanjungpinang", "country": "Indonesia", "code": "ID", "count": 3},
                {"school": "TÜBİTAK Science High School", "country": "Türkiye", "code": "TR", "count": 3},
                {"school": "DAV Public School Bhubaneswar", "country": "India", "code": "IN", "count": 2},
            ],
            "grade_breakdown": [
                {"label": "Grade 11", "count": 12},
                {"label": "Grade 10", "count": 12},
                {"label": "Grade 12", "count": 9},
                {"label": "Grade 9", "count": 4},
                {"label": "Middle School (5–8)", "count": 3},
                {"label": "University Undergrad", "count": 2},
                {"label": "Gap Year", "count": 1},
            ],
        },
        "funnel": {
            "registered_entries": 38,
            "registered_solo_entries": 33,
            "registered_duo_teams": 5,
            "registered_students": total_competitors,
            "qualified_grand_final_entries": 16,
            "qualified_grand_final_bibs": 20,
            "placed_grand_final_entries": len(grand_final_standings),
            "placed_grand_final_students": finalist_individual_bibs,
            "placed_grand_final_solo": finalist_solo_count,
            "placed_grand_final_duo": finalist_duo_count,
            "placed_grand_final_countries_count": len(finalist_country_codes),
            "placed_grand_final_country_codes": finalist_country_codes,
        },
        "exam_statistics": {
            "phase1": {
                "max_score": 30.0,
                "top_score": 30.0,
                "top_score_display": "30.0 / 30.0",
                "top_scorer_bib": "SNG-2026-1011",
                "top_scorer_tb": 4.52,
            },
            "grand_final": {
                "entries_count": len(grand_final_standings),
                "max_score": 45.0,
                "top_score": gf_max,
                "top_score_pct": round(gf_max / 45.0 * 100.0, 1),
                "top_score_tie_count": sum(1 for s in gf_scores if s == gf_max),
                "championship_tb_margin": gf_top_margin_tb,
                "mean_score": gf_mean,
                "mean_score_pct": round(gf_mean / 45.0 * 100.0, 1),
                "median_score": gf_median,
                "median_score_pct": round(gf_median / 45.0 * 100.0, 1),
                "sd_score": gf_sd,
                "min_score": gf_min,
                "max_score_achieved": gf_max,
                "score_range_display": f"{gf_min:.1f} – {gf_max:.1f} / 45",
                "highest_tie_breaker": {
                    "value": highest_tb_entry["tie_breaker"],
                    "bib": highest_tb_entry["bib_display"],
                    "rank": highest_tb_entry["rank"],
                    "country": highest_tb_entry["country"],
                },
                "medal_counts": {
                    "gold": sum(1 for e in grand_final_standings if e["tier"] == "gold"),
                    "silver": sum(1 for e in grand_final_standings if e["tier"] == "silver"),
                    "bronze": sum(1 for e in grand_final_standings if e["tier"] == "bronze"),
                    "honorable_mention": sum(1 for e in grand_final_standings if e["tier"] == "honorable"),
                },
            },
        },
        "grand_final_standings": grand_final_standings,
        "ambassador_challenge": [
            {
                "rank": 1,
                "handle": "@user_41612",
                "bib": "SNG-2026-1011",
                "verified_referrals": 5,
                "note": "5 verified referrals",
            },
            {
                "rank": 2,
                "handle": "@kerem_45.sjk_37712",
                "bib": "SNG-2026-1025",
                "note": "Verified referrer",
            },
            {
                "rank": 3,
                "handle": "@selmama.h",
                "bib": "SNG-2026-1032",
                "note": "Verified referrer",
            },
        ],
        "sponsors": sponsors,
    }
    return dataset


def verify_dataset(dataset: Dict[str, Any]) -> None:
    """Assert mathematical invariants and 100% consistency with competitions.html and sponsor assets."""
    repo_data = _parse_competitions_html()
    repo_standings = repo_data["standings"]
    repo_students = repo_data["students"]

    # 1. Cohort counts & sums
    cohort = dataset["cohort"]
    assert cohort["unique_verified_competitors"] == 43
    assert cohort["raw_registrations"] - cohort["duplicates_merged"] == 43
    assert len(repo_students) == 43, f"Expected 43 students in competitions.html, got {len(repo_students)}"

    country_sum = sum(c["count"] for c in cohort["countries"])
    assert country_sum == 43, f"Country sum mismatch: {country_sum}"
    assert len(cohort["countries"]) == 12

    # Cross-check every country count against competitions.html
    repo_country_counts = Counter(s["country"] for s in repo_students)
    dataset_country_counts = {c["country"]: c["count"] for c in cohort["countries"]}
    assert dict(repo_country_counts) == dataset_country_counts, (
        f"Country counts differ from competitions.html: {repo_country_counts} vs {dataset_country_counts}"
    )

    # Verify country summary stats
    c_stats = cohort["country_distribution_stats"]
    assert math.isclose(c_stats["mean"], 3.58, abs_tol=0.01)
    assert math.isclose(c_stats["median"], 2.00, abs_tol=0.01)
    assert math.isclose(c_stats["sd_sample"], 3.85, abs_tol=0.01)

    # Verify regional sums
    region_sum = sum(r["count"] for r in cohort["regions"])
    assert region_sum == 43, f"Region sum mismatch: {region_sum}"

    # Verify grade breakdown sum
    grade_sum = sum(g["count"] for g in cohort["grade_breakdown"])
    assert grade_sum == 43, f"Grade sum mismatch: {grade_sum}"

    # 2. Funnel checks
    funnel = dataset["funnel"]
    assert funnel["registered_solo_entries"] + funnel["registered_duo_teams"] == funnel["registered_entries"] == 38
    assert funnel["registered_solo_entries"] + 2 * funnel["registered_duo_teams"] == 43
    assert funnel["placed_grand_final_entries"] == 15
    assert funnel["placed_grand_final_solo"] == 12
    assert funnel["placed_grand_final_duo"] == 3
    assert funnel["placed_grand_final_students"] == 18
    assert funnel["placed_grand_final_countries_count"] == 7

    # 3. Cross-check all 15 Grand Final standings against competitions.html
    ds_standings = dataset["grand_final_standings"]
    assert len(ds_standings) == len(repo_standings) == 15
    for ds_row, repo_row in zip(ds_standings, repo_standings):
        assert ds_row["rank"] == repo_row["rank"], f"Rank mismatch: {ds_row} vs {repo_row}"
        assert ds_row["bibs"] == repo_row["bibs"], f"Bibs mismatch at #{ds_row['rank']}"
        assert ds_row["country"] == repo_row["country"], f"Country mismatch at #{ds_row['rank']}"
        assert math.isclose(ds_row["score"], repo_row["score"], abs_tol=1e-6), f"Score mismatch at #{ds_row['rank']}"
        assert math.isclose(ds_row["tie_breaker"], float(repo_row["tb"]), abs_tol=1e-6), f"TB mismatch at #{ds_row['rank']}"
        assert ds_row["medal"] == repo_row["medal"], f"Medal mismatch at #{ds_row['rank']}"

    # 4. Grand Final score stats checks
    gf = dataset["exam_statistics"]["grand_final"]
    assert math.isclose(gf["top_score"], 37.0, abs_tol=1e-6)
    assert math.isclose(gf["top_score_pct"], 82.2, abs_tol=0.05)
    assert math.isclose(gf["championship_tb_margin"], 0.12, abs_tol=1e-6)
    assert math.isclose(gf["mean_score"], 29.13, abs_tol=0.01)
    assert math.isclose(gf["mean_score_pct"], 64.7, abs_tol=0.05)
    assert math.isclose(gf["median_score"], 28.0, abs_tol=1e-6)
    assert math.isclose(gf["median_score_pct"], 62.2, abs_tol=0.05)
    assert math.isclose(gf["min_score"], 20.0, abs_tol=1e-6)
    assert math.isclose(gf["highest_tie_breaker"]["value"], 4.80, abs_tol=1e-6)
    assert gf["highest_tie_breaker"]["bib"] == "SNG-2026-1033"

    # 5. Verify all 9 official sponsors & logo files exist
    assert len(dataset["sponsors"]) == 9
    for sp in dataset["sponsors"]:
        for rel_path in sp["logo_files"]:
            full_path = REPO_ROOT / rel_path
            assert full_path.exists(), f"Missing sponsor logo: {rel_path}"

    # 6. Privacy guardrail check — confirm no student legal names from competitions.html leak into JSON
    serialized = json.dumps(dataset, ensure_ascii=False)
    for student in repo_students:
        legal_name = student.get("name", "").strip()
        if legal_name and len(legal_name) > 6:
            assert legal_name.lower() not in serialized.lower(), (
                f"Privacy violation: legal name '{legal_name}' leaked into sac2026_stats.json!"
            )


def main() -> None:
    dataset = build_dataset()
    verify_dataset(dataset)
    OUTPUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_JSON.write_text(
        json.dumps(dataset, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print(f"Verified and wrote {OUTPUT_JSON.relative_to(REPO_ROOT)}")
    print(
        f"  Competitors: {dataset['cohort']['unique_verified_competitors']} across "
        f"{dataset['cohort']['countries_count']} countries / "
        f"{dataset['cohort']['inhabited_continents']} continents / "
        f"{dataset['cohort']['cities_worldwide']} cities"
    )
    gf = dataset["exam_statistics"]["grand_final"]
    print(
        f"  Grand Final (N={gf['entries_count']}): Top {gf['top_score']:.1f}/45 "
        f"({gf['top_score_pct']}%), Mean {gf['mean_score']:.2f} ({gf['mean_score_pct']}%), "
        f"Median {gf['median_score']:.1f} ({gf['median_score_pct']}%), "
        f"Highest TB {gf['highest_tie_breaker']['value']:.2f} ({gf['highest_tie_breaker']['bib']})"
    )
    print(f"  Sponsors verified: {len(dataset['sponsors'])} official partners")


if __name__ == "__main__":
    main()
