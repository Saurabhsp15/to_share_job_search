#!/usr/bin/env python3
"""Scan public Greenhouse, Ashby, and Lever company portals for fresh matching jobs."""

import argparse
import concurrent.futures
import datetime
import json
import urllib.request
from pathlib import Path

DEFAULT_CONFIG = Path.home() / ".gemini/antigravity/scratch/job-search/profile/company_portals.json"

INCLUDE_TITLE_KEYWORDS = [
    "linux",
    "system engineer",
    "systems engineer",
    "system admin",
    "systems admin",
    "production support",
    "application support",
    "technical support",
    "support engineer",
    "support analyst",
    "hpc",
    "slurm",
    "ai platform",
    "ai infrastructure",
    "platform operation",
    "infrastructure engineer",
    "gpu",
    "cluster",
]

EXCLUDE_TITLE_KEYWORDS = [
    "devops",
    "intern",
    "director",
    "vp ",
    "vice president",
    "sales",
    "account executive",
    "marketing",
    "recruiter",
    "frontend",
    "android",
    "ios",
]

INDIA_LOC_KEYWORDS = [
    "india",
    "pune",
    "bengaluru",
    "bangalore",
    "mumbai",
    "hyderabad",
    "chennai",
    "noida",
    "gurgaon",
    "gurugram",
    "delhi",
]

NON_INDIA_MARKERS = [
    "united states",
    "usa",
    "u.s.",
    "us ",
    "us-",
    "canada",
    "uk",
    "united kingdom",
    "london",
    "germany",
    "berlin",
    "munich",
    "france",
    "paris",
    "emea",
    "europe",
    "latam",
    "brazil",
    "mexico",
    "japan",
    "tokyo",
    "singapore",
    "australia",
    "sydney",
    "ireland",
    "dublin",
    "poland",
    "netherlands",
    "israel",
    "california",
    "new york",
    "san francisco",
    "seattle",
    "austin",
    "boston",
    "toronto",
    "vancouver",
]


def is_title_match(title: str) -> bool:
    tl = title.lower()
    if any(ex in tl for ex in EXCLUDE_TITLE_KEYWORDS):
        return False
    return any(inc in tl for inc in INCLUDE_TITLE_KEYWORDS)


def is_location_match(loc: str) -> bool:
    ll = (loc or "").lower()
    if not ll:
        return False
    if any(ind in ll for ind in INDIA_LOC_KEYWORDS):
        return True
    if "remote" in ll or "apac" in ll or "anywhere" in ll or "global" in ll:
        if any(non in ll for non in NON_INDIA_MARKERS):
            return False
        import re
        if re.search(r"\b(us|u\.s\.a?\.|usa|uk|eu)\b", ll):
            return False
        return True
    return False


def fetch_json(url: str):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=8) as resp:
        return json.load(resp)


def parse_iso(ts: str):
    if not ts:
        return None
    return datetime.datetime.fromisoformat(ts.replace("Z", "+00:00"))


def scan_greenhouse(slug: str, now: datetime.datetime, max_hours: float):
    results = []
    try:
        data = fetch_json(f"https://boards-api.greenhouse.io/v1/boards/{slug}/jobs?content=false")
        for job in data.get("jobs", []):
            title = job.get("title", "")
            loc = (job.get("location") or {}).get("name", "")
            if not (is_title_match(title) and is_location_match(loc)):
                continue
            dt = parse_iso(job.get("first_published") or job.get("updated_at") or "")
            if not dt:
                continue
            age_h = (now - dt).total_seconds() / 3600.0
            if age_h <= max_hours:
                results.append({
                    "source": "Greenhouse",
                    "company": slug,
                    "title": title,
                    "location": loc,
                    "age_hours": round(age_h, 1),
                    "published_at": dt.isoformat(),
                    "url": job.get("absolute_url", ""),
                })
    except Exception:
        pass
    return results


def scan_ashby(slug: str, now: datetime.datetime, max_hours: float):
    results = []
    try:
        data = fetch_json(f"https://api.ashbyhq.com/posting-api/job-board/{slug}")
        for job in data.get("jobs", []):
            title = job.get("title", "")
            loc = str(job.get("location") or "")
            if not (is_title_match(title) and is_location_match(loc)):
                continue
            dt = parse_iso(job.get("publishedAt") or "")
            if not dt:
                continue
            age_h = (now - dt).total_seconds() / 3600.0
            if age_h <= max_hours:
                results.append({
                    "source": "Ashby",
                    "company": slug,
                    "title": title,
                    "location": loc,
                    "age_hours": round(age_h, 1),
                    "published_at": dt.isoformat(),
                    "url": job.get("jobUrl", ""),
                })
    except Exception:
        pass
    return results


def scan_lever(slug: str, now: datetime.datetime, max_hours: float):
    results = []
    try:
        data = fetch_json(f"https://api.lever.co/v0/postings/{slug}?mode=json")
        if not isinstance(data, list):
            return results
        for job in data:
            title = job.get("text", "")
            loc = str((job.get("categories") or {}).get("location") or "")
            if not (is_title_match(title) and is_location_match(loc)):
                continue
            created = job.get("createdAt")
            if not created:
                continue
            dt = datetime.datetime.fromtimestamp(created / 1000.0, tz=datetime.timezone.utc)
            age_h = (now - dt).total_seconds() / 3600.0
            if age_h <= max_hours:
                results.append({
                    "source": "Lever",
                    "company": slug,
                    "title": title,
                    "location": loc,
                    "age_hours": round(age_h, 1),
                    "published_at": dt.isoformat(),
                    "url": job.get("hostedUrl", ""),
                })
    except Exception:
        pass
    return results


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--hours", type=float, default=72.0, help="Max posting age in hours")
    parser.add_argument("--config", type=Path, default=DEFAULT_CONFIG)
    args = parser.parse_args()

    cfg = json.loads(args.config.read_text())
    now = datetime.datetime.now(datetime.timezone.utc)

    tasks = []
    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=20) as ex:
        for s in cfg.get("greenhouse", []):
            tasks.append(ex.submit(scan_greenhouse, s, now, args.hours))
        for s in cfg.get("ashby", []):
            tasks.append(ex.submit(scan_ashby, s, now, args.hours))
        for s in cfg.get("lever", []):
            tasks.append(ex.submit(scan_lever, s, now, args.hours))
        for fut in concurrent.futures.as_completed(tasks):
            results.extend(fut.result())

    results.sort(key=lambda x: x["age_hours"])
    print(json.dumps({"scanned_at": now.isoformat(), "max_hours": args.hours, "count": len(results), "jobs": results}, indent=2))


if __name__ == "__main__":
    main()
