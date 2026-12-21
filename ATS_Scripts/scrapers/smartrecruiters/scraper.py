#!/usr/bin/env python3
"""
SmartRecruiters ATS Scraper — 80 Days to Stay
Finds open job listings at funded startups that use SmartRecruiters
via its public Company Jobs API (no auth required).

SmartRecruiters exposes job boards at:
  https://api.smartrecruiters.com/v1/companies/{slug}/postings

The slug is the company's registered name on SmartRecruiters, usually
PascalCase (e.g., "Scale AI" → "ScaleAI", "Figma" → "Figma").

Usage:
    python3 scraper.py --input ../../../80_Days_CSV/mapped_student_employment_targets_v3.csv
    python3 scraper.py --input companies.csv --output sr_jobs.csv --limit 20
    python3 scraper.py --input companies.csv --resume
"""

import argparse
import csv
import json
import re
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

import requests

# ── Configuration ──────────────────────────────────────────────────────────────

SR_API_BASE = "https://api.smartrecruiters.com/v1/companies"
PAGE_SIZE = 100               # max allowed by SmartRecruiters API
REQUEST_TIMEOUT = 10
DELAY_BETWEEN_COMPANIES = 0.6   # seconds — polite to the API

OUTPUT_COLUMNS = [
    "company_name",
    "sr_slug",
    "job_id",
    "job_title",
    "department",
    "location",
    "city",
    "country",
    "is_remote",
    "employment_type",
    "experience_level",
    "date_posted",
    "apply_url",
    "scraped_at",
]

SUMMARY_COLUMNS = [
    "company_name",
    "sr_slug",
    "jobs_found",
    "status",
    "scraped_at",
]


# ── Slug derivation ────────────────────────────────────────────────────────────

def _strip_legal(name: str) -> str:
    """Remove common legal suffixes (Inc., LLC, Corp., etc.)."""
    suffixes = [
        r",?\s+Ltd\s+Liability\s+Co\.?$",
        r",?\s+Corporation$", r",?\s+Corp\.?$",
        r",?\s+Company$",    r",?\s+Co\.?$",
        r",?\s+Limited$",    r",?\s+Ltd\.?$",
        r",?\s+LLC\.?$",    r",?\s+Inc\.?$",
        r",?\s+LP\.?$",     r",?\s+PLC\.?$",
    ]
    cleaned = name.strip()
    changed = True
    while changed:
        changed = False
        for s in suffixes:
            result = re.sub(s, "", cleaned, flags=re.IGNORECASE)
            if result != cleaned:
                cleaned = result.strip()
                changed = True
    return cleaned


def _to_pascal(text: str) -> str:
    """Convert 'some words here' → 'SomeWordsHere'."""
    return "".join(w.capitalize() for w in re.split(r"[\s\-_]+", text) if w)


def candidate_slugs(company_name: str, website: str | None = None) -> list[str]:
    """
    Return SmartRecruiters slugs to try in priority order.
    SR slugs are typically PascalCase with no separator, though some
    companies use their exact registered display name.
    """
    slugs: list[str] = []
    base = _strip_legal(company_name)

    # 1. PascalCase (most common: "Scale AI" → "ScaleAI")
    pascal = _to_pascal(base)
    if pascal:
        slugs.append(pascal)

    # 2. Lowercase no-separator variant
    lower_nospace = re.sub(r"[^a-z0-9]", "", base.lower())
    if lower_nospace and lower_nospace != pascal.lower():
        slugs.append(lower_nospace)

    # 3. Original stripped name (a few companies registered with spaces)
    stripped = base.strip()
    if stripped and stripped not in slugs:
        slugs.append(stripped)

    # 4. Hyphenated lowercase (less common but seen in some boards)
    hyphen = re.sub(r"\s+", "-", base.lower())
    hyphen = re.sub(r"[^a-z0-9\-]", "", hyphen)
    if hyphen and hyphen not in slugs:
        slugs.append(hyphen)

    # 5. Domain prefix from website (e.g., "stripe.com" → "Stripe")
    if website:
        try:
            netloc = urlparse(
                website if "://" in website else "https://" + website
            ).netloc
            prefix = netloc.split(".")[0]
            prefix_pascal = prefix.capitalize()
            if prefix_pascal and prefix_pascal not in slugs and len(prefix) > 2:
                slugs.append(prefix_pascal)
        except Exception:
            pass

    return slugs


# ── API helpers ────────────────────────────────────────────────────────────────

_session = requests.Session()
_session.headers.update({
    "Accept": "application/json",
    "User-Agent": (
        "80DaysToStay-JobScraper/1.0 "
        "(+https://github.com/nikbearbrown/80-Days-to-Stay; "
        "research project; respectful scraping)"
    ),
})


def fetch_postings_page(slug: str, offset: int = 0) -> dict | None:
    """
    Fetch one page of postings from SmartRecruiters' public API.
    Returns parsed JSON dict, or None if the slug is not found.
    """
    url = f"{SR_API_BASE}/{slug}/postings"
    params = {"limit": PAGE_SIZE, "offset": offset}
    try:
        resp = _session.get(url, params=params, timeout=REQUEST_TIMEOUT)
        if resp.status_code in (404, 422):
            return None
        if resp.status_code != 200:
            return None
        return resp.json()
    except (requests.RequestException, json.JSONDecodeError, ValueError):
        return None


def fetch_all_jobs(slug: str) -> list[dict] | None:
    """
    Page through all postings for a SmartRecruiters slug.
    Returns list of job dicts, or None if slug not found.
    """
    first = fetch_postings_page(slug, offset=0)
    if first is None:
        return None

    jobs = list(first.get("content") or [])
    total = first.get("totalFound", 0)

    offset = len(jobs)
    while offset < total:
        page = fetch_postings_page(slug, offset=offset)
        if page is None:
            break
        batch = page.get("content") or []
        if not batch:
            break
        jobs.extend(batch)
        offset += len(batch)

    return jobs


def flatten_job(company_name: str, slug: str, job: dict, ts: str) -> dict:
    """Turn one SmartRecruiters posting dict into a flat output row."""
    loc = job.get("location") or {}
    city = loc.get("city") or ""
    country = loc.get("country") or ""
    remote = loc.get("remote", False)
    location_str = ", ".join(filter(None, [city, country]))

    dept = (job.get("department") or {}).get("label") or ""
    emp_type = (job.get("typeOfEmployment") or {}).get("label") or ""
    exp_level = (job.get("experienceLevel") or {}).get("label") or ""

    apply_url = (
        job.get("applyUrl")
        or job.get("ref")
        or f"https://jobs.smartrecruiters.com/{slug}/{job.get('id', '')}".rstrip("/")
    )

    return {
        "company_name": company_name,
        "sr_slug": slug,
        "job_id": job.get("id", ""),
        "job_title": job.get("name", ""),
        "department": dept,
        "location": location_str,
        "city": city,
        "country": country,
        "is_remote": str(remote),
        "employment_type": emp_type,
        "experience_level": exp_level,
        "date_posted": job.get("postingDate", ""),
        "apply_url": apply_url,
        "scraped_at": ts,
    }


# ── CSV helpers ────────────────────────────────────────────────────────────────

def load_companies(csv_path: Path) -> list[dict]:
    with open(csv_path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def load_done_companies(summary_path: Path) -> set[str]:
    if not summary_path.exists():
        return set()
    with open(summary_path, newline="", encoding="utf-8") as f:
        return {row["company_name"] for row in csv.DictReader(f)}


# ── Main ───────────────────────────────────────────────────────────────────────

def main() -> None:
    parser = argparse.ArgumentParser(
        description="SmartRecruiters ATS scraper — 80 Days to Stay"
    )
    parser.add_argument("--input", required=True, help="Master company CSV")
    parser.add_argument("--output", default="sr_jobs.csv", help="Jobs output CSV")
    parser.add_argument("--summary", default="sr_summary.csv", help="Per-company summary CSV")
    parser.add_argument("--limit", type=int, default=0, help="Stop after N companies (0 = all)")
    parser.add_argument("--resume", action="store_true", help="Skip companies already in summary CSV")
    args = parser.parse_args()

    input_path = Path(args.input)
    jobs_path = Path(args.output)
    summary_path = Path(args.summary)

    if not input_path.exists():
        print(f"Error: input file not found: {input_path}", file=sys.stderr)
        sys.exit(1)

    companies = load_companies(input_path)
    done = load_done_companies(summary_path) if args.resume else set()

    jobs_exists = jobs_path.exists() and args.resume
    summary_exists = summary_path.exists() and args.resume

    jobs_file = open(jobs_path, "a" if jobs_exists else "w", newline="", encoding="utf-8")
    summary_file = open(summary_path, "a" if summary_exists else "w", newline="", encoding="utf-8")

    jobs_writer = csv.DictWriter(jobs_file, fieldnames=OUTPUT_COLUMNS)
    summary_writer = csv.DictWriter(summary_file, fieldnames=SUMMARY_COLUMNS)

    if not jobs_exists:
        jobs_writer.writeheader()
    if not summary_exists:
        summary_writer.writeheader()

    total = 0
    found = 0

    try:
        for company in companies:
            name = company.get("company_name", "").strip()
            website = company.get("website", "").strip()

            if not name:
                continue
            if name in done:
                continue
            if args.limit and total >= args.limit:
                break

            total += 1
            ts = datetime.now(timezone.utc).isoformat()
            matched_slug: str | None = None
            jobs: list[dict] = []

            for slug in candidate_slugs(name, website):
                result = fetch_all_jobs(slug)
                if result is not None:
                    matched_slug = slug
                    jobs = result
                    break

            if matched_slug is not None:
                status = "found" if jobs else "found_empty_board"
                found += 1
                for job in jobs:
                    jobs_writer.writerow(flatten_job(name, matched_slug, job, ts))
                jobs_file.flush()
                print(f"  [{total}] {name} → {matched_slug} ({len(jobs)} jobs)")
            else:
                status = "not_on_smartrecruiters"
                print(f"  [{total}] {name} → not on SmartRecruiters")

            summary_writer.writerow({
                "company_name": name,
                "sr_slug": matched_slug or "",
                "jobs_found": len(jobs),
                "status": status,
                "scraped_at": ts,
            })
            summary_file.flush()

            time.sleep(DELAY_BETWEEN_COMPANIES)

    finally:
        jobs_file.close()
        summary_file.close()

    print(f"\nDone. {total} companies checked, {found} on SmartRecruiters.")
    print(f"Jobs: {jobs_path}")
    print(f"Summary: {summary_path}")


if __name__ == "__main__":
    main()
