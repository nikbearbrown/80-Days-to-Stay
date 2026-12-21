# SmartRecruiters ATS Scraper

Scrapes open job listings from companies that use SmartRecruiters via the
public Company Jobs API (no API key required).

## How it works

SmartRecruiters exposes a public endpoint:

```
GET https://api.smartrecruiters.com/v1/companies/{slug}/postings
```

This scraper derives candidate slugs from each company name (PascalCase,
lowercase, hyphenated, domain prefix) and tries them in order until one resolves.
It then pages through all results (`limit=100`, `offset`-based) and writes a
flat CSV of every open role.

## Usage

```bash
# From ATS_Scripts/
pip install -r requirements.txt

# Run against the master CSV
python3 scrapers/smartrecruiters/scraper.py \
    --input 80_Days_CSV/mapped_student_employment_targets_v3.csv

# Limit to first 20 companies (useful for testing)
python3 scrapers/smartrecruiters/scraper.py \
    --input 80_Days_CSV/mapped_student_employment_targets_v3.csv \
    --limit 20

# Resume a previous run
python3 scrapers/smartrecruiters/scraper.py \
    --input 80_Days_CSV/mapped_student_employment_targets_v3.csv \
    --resume
```

## Output files

| File | Contents |
|------|----------|
| `sr_jobs.csv` | One row per open job posting |
| `sr_summary.csv` | One row per company (found / not found / empty board) |

### Jobs CSV columns

`company_name`, `sr_slug`, `job_id`, `job_title`, `department`, `location`,
`city`, `country`, `is_remote`, `employment_type`, `experience_level`,
`date_posted`, `apply_url`, `scraped_at`

## Slug derivation

SmartRecruiters company slugs are typically PascalCase (e.g. `"Scale AI"` →
`"ScaleAI"`). The scraper tries up to 5 variations per company before marking
it as not on SmartRecruiters:

1. PascalCase (`ScaleAI`)
2. Lowercase no-separator (`scaleai`)
3. Original stripped name (`Scale AI`)
4. Hyphenated lowercase (`scale-ai`)
5. Domain prefix capitalised (`Scale` from `scale.com`)

## Rate limiting

0.6 s between companies by default — well within SmartRecruiters' fair-use
threshold.
