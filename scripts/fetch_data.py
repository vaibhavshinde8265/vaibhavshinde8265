"""Fetch live GitHub profile, repo, and contribution stats using Python stdlib only."""

from __future__ import annotations

import datetime as dt
import html
import json
import os
import re
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"


def _http_get(url: str, headers: dict[str, str] | None = None) -> str:
    req = urllib.request.Request(url, headers=headers or {})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return resp.read().decode("utf-8")


def _http_post_json(url: str, payload: dict, headers: dict[str, str]) -> dict:
    body = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=body, headers=headers, method="POST")
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _github_headers(token: str) -> dict[str, str]:
    headers = {
        "User-Agent": "vaibhavshinde8265-profile-bot",
        "Accept": "application/vnd.github+json",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    return headers


def fetch_user_and_repos(username: str, token: str) -> dict:
    headers = _github_headers(token)
    user = json.loads(_http_get(f"https://api.github.com/users/{username}", headers))
    repos: list[dict] = []
    page = 1
    while True:
        chunk = json.loads(
            _http_get(
                f"https://api.github.com/users/{username}/repos?per_page=100&page={page}&sort=updated",
                headers,
            )
        )
        if not chunk:
            break
        repos.extend(chunk)
        if len(chunk) < 100:
            break
        page += 1

    total_stars = sum(int(r.get("stargazers_count", 0)) for r in repos)
    total_forks = sum(int(r.get("forks_count", 0)) for r in repos)
    languages: dict[str, int] = {}
    repo_summaries = []
    for r in repos:
        lang = r.get("language")
        if lang:
            languages[lang] = languages.get(lang, 0) + 1
        repo_summaries.append(
            {
                "name": r.get("name"),
                "description": r.get("description") or "",
                "language": lang or "Code",
                "stars": int(r.get("stargazers_count", 0)),
                "forks": int(r.get("forks_count", 0)),
                "updated_at": r.get("updated_at", ""),
            }
        )

    return {
        "username": username,
        "name": user.get("name") or username,
        "public_repos": int(user.get("public_repos", len(repos))),
        "followers": int(user.get("followers", 0)),
        "following": int(user.get("following", 0)),
        "total_stars": total_stars,
        "total_forks": total_forks,
        "languages": languages,
        "repos": repo_summaries,
        "fetched_at": dt.datetime.now(dt.timezone.utc).isoformat(),
    }


def fetch_contributions_graphql(username: str, token: str) -> dict | None:
    if not token:
        return None
    query = """
    query($login: String!) {
      user(login: $login) {
        contributionsCollection {
          totalCommitContributions
          totalPullRequestContributions
          totalIssueContributions
          totalPullRequestReviewContributions
          contributionCalendar {
            totalContributions
            weeks {
              contributionDays {
                date
                contributionCount
                contributionLevel
              }
            }
          }
        }
      }
    }
    """
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
        "User-Agent": "vaibhavshinde8265-profile-bot",
    }
    try:
        res = _http_post_json(
            "https://api.github.com/graphql",
            {"query": query, "variables": {"login": username}},
            headers,
        )
        cc = res["data"]["user"]["contributionsCollection"]
        cal = cc["contributionCalendar"]
        days = []
        for week in cal["weeks"]:
            for day in week["contributionDays"]:
                days.append(
                    {
                        "date": day["date"],
                        "count": int(day["contributionCount"]),
                    }
                )
        return {
            "total": int(cal["totalContributions"]),
            "commits": int(cc["totalCommitContributions"]),
            "prs": int(cc["totalPullRequestContributions"]),
            "issues_reviews": int(cc["totalIssueContributions"])
            + int(cc["totalPullRequestReviewContributions"]),
            "days": days,
        }
    except Exception:
        return None


def fetch_contributions_html(username: str) -> dict:
    raw = _http_get(
        f"https://github.com/users/{username}/contributions",
        {"User-Agent": "Mozilla/5.0"},
    )
    # Parse <td ... data-date="YYYY-MM-DD" id="contribution-day-component-..." ...>
    # and matching <tool-tip for="contribution-day-component-...">N contributions on ...</tool-tip>
    id_to_date: dict[str, str] = {}
    for m in re.finditer(
        r'data-date="(\d{4}-\d{2}-\d{2})"[^>]*id="(contribution-day-component-[^"]+)"'
        r'|id="(contribution-day-component-[^"]+)"[^>]*data-date="(\d{4}-\d{2}-\d{2})"',
        raw,
    ):
        date_val = m.group(1) or m.group(4)
        comp_id = m.group(2) or m.group(3)
        if date_val and comp_id:
            id_to_date[comp_id] = date_val

    counts: dict[str, int] = {}
    for m in re.finditer(
        r'<tool-tip[^>]*for="(contribution-day-component-[^"]+)"[^>]*>(.*?)</tool-tip>',
        raw,
        re.S,
    ):
        comp_id = m.group(1)
        tip = html.unescape(m.group(2)).strip()
        date_val = id_to_date.get(comp_id)
        if not date_val:
            continue
        num_m = re.match(r"(\d+)\s+contribution", tip)
        counts[date_val] = int(num_m.group(1)) if num_m else 0

    days = [{"date": d, "count": counts[d]} for d in sorted(counts)]
    total = sum(d["count"] for d in days)
    return {
        "total": total,
        "commits": total,
        "prs": 0,
        "issues_reviews": 0,
        "days": days,
    }


def compute_streaks_and_weeks(contrib: dict) -> dict:
    days = sorted(contrib.get("days", []), key=lambda d: d["date"])
    if not days:
        today = dt.date.today()
        days = [
            {"date": (today - dt.timedelta(days=i)).isoformat(), "count": 0}
            for i in range(364, -1, -1)
        ]

    longest = 0
    run = 0
    best_day = {"date": days[-1]["date"], "count": 0}
    active_days = 0
    weekday_totals = [0] * 7  # 0=Mon..6=Sun

    for d in days:
        c = int(d["count"])
        if c > 0:
            active_days += 1
            run += 1
            longest = max(longest, run)
            if c > best_day["count"]:
                best_day = {"date": d["date"], "count": c}
            wd = dt.date.fromisoformat(d["date"]).weekday()
            weekday_totals[wd] += c
        else:
            run = 0

    # Current streak: walk backwards from most recent day (allow today to be 0 if yesterday > 0)
    current = 0
    idx = len(days) - 1
    if idx >= 0 and days[idx]["count"] == 0:
        idx -= 1
    while idx >= 0 and days[idx]["count"] > 0:
        current += 1
        idx -= 1

    weekday_names = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    busiest_wd = weekday_names[weekday_totals.index(max(weekday_totals))] if any(weekday_totals) else "Monday"

    # Weekly buckets (up to 53 weeks)
    weeks: list[list[dict]] = []
    cur_week: list[dict] = []
    for d in days:
        cur_week.append(d)
        if len(cur_week) == 7:
            weeks.append(cur_week)
            cur_week = []
    if cur_week:
        weeks.append(cur_week)

    return {
        **contrib,
        "current_streak": current,
        "longest_streak": longest,
        "active_days": active_days,
        "total_days": len(days),
        "best_day": best_day,
        "busiest_weekday": busiest_wd,
        "weekly_totals": [sum(x["count"] for x in w) for w in weeks],
    }


def main() -> None:
    profile = json.loads((DATA_DIR / "profile.json").read_text(encoding="utf-8"))
    username = os.environ.get("GITHUB_USERNAME") or profile["username"]
    token = os.environ.get("PROFILE_TOKEN") or os.environ.get("GITHUB_TOKEN") or ""

    github_data = fetch_user_and_repos(username, token)
    (DATA_DIR / "github.json").write_text(
        json.dumps(github_data, indent=2), encoding="utf-8"
    )

    contrib = fetch_contributions_graphql(username, token)
    if contrib is None:
        contrib = fetch_contributions_html(username)
    contrib_stats = compute_streaks_and_weeks(contrib)
    (DATA_DIR / "contributions.json").write_text(
        json.dumps(contrib_stats, indent=2), encoding="utf-8"
    )
    print(
        f"Updated stats for {username}: {github_data['public_repos']} repos, "
        f"{contrib_stats['total']} contributions, {contrib_stats['longest_streak']}d best streak."
    )


if __name__ == "__main__":
    main()
