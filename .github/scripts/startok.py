#!/usr/bin/env python3
"""
StarTok — Turn your GitHub Stars into a self-updating, LLM-curated knowledge map.

Features:
- Zero third-party dependencies (Python 3.10+ standard library only).
- Cold-start auto-bootstrap: automatically analyzes all your starred repos and designs
  a multi-level Pillar -> Module -> Fine-Topic taxonomy + tailored research/engineering takeaways.
- Incremental sync: every 3 days (or on-demand), syncs new stars, removes unstarred repos,
  refreshes last push dates, re-checks README-only repos for newly released code, extracts
  project website & paper (arXiv/CVF/OpenReview/DOI) links, and classifies ONLY new stars.
- Works with ANY OpenAI-compatible Chat Completions API (Google AI Studio Gemini free tier,
  OpenAI, DeepSeek, SiliconFlow, OpenRouter, Ollama, campus gateways, etc.) — and degrades
  gracefully to Zero-Key Mode if no API key is configured.
- Compact, zero-wrap GitHub HTML table layout with vertically stacked Paper / Repo buttons.
"""

from __future__ import annotations

import argparse
import html
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CATALOG_PATH = ROOT / ".github" / "data" / "catalog.json"
DEFAULT_OUTPUT_PATH = ROOT / "README.md"

GITHUB_GRAPHQL_URL = "https://api.github.com/graphql"
DEFAULT_LLM_BASE = "https://generativelanguage.googleapis.com/v1beta/openai"
DEFAULT_LLM_MODEL = "gemini-3.8-flash,gemini-3.5-flash-lite"

PAPER_BADGE = "https://img.shields.io/badge/Paper-B31B1B?style=flat-square&logo=arxiv&logoColor=white"
REPO_BADGE = "https://img.shields.io/badge/Repo-24292F?style=flat-square&logo=github&logoColor=white"

PAPER_DOMAINS = (
    "arxiv.org/",
    "openreview.net/",
    "openaccess.thecvf.com/",
    "proceedings.neurips.cc/",
    "proceedings.mlr.press/",
    "ieeexplore.ieee.org/",
    "dl.acm.org/",
    "nature.com/articles/",
    "science.org/doi/",
    "sciencedirect.com/science/article/",
    "link.springer.com/",
    "aclanthology.org/",
    "doi.org/",
    "huggingface.co/papers/",
    "roboticsproceedings.org/",
    "researchgate.net/publication/",
)

BAD_WEB_DOMAINS = (
    "img.shields.io",
    "github.com",
    "raw.githubusercontent.com",
    "user-images.githubusercontent.com",
    "huggingface.co",
    "colab.research.google.com",
    "drive.google.com",
    "twitter.com",
    "x.com",
    "youtube.com",
    "youtu.be",
    "bilibili.com",
    "discord.gg",
    "discord.com",
    "scholar.google.com",
    "orcid.org",
    "linkedin.com",
    "mailto:",
    "shields.io",
    "pypi.org",
    "zenodo.org",
    "wandb.ai",
    "modelscope.cn",
    "pan.baidu.com",
    "1drv.ms",
    "onedrive.live.com",
    "opensource.org",
    "creativecommons.org",
    "apache.org/licenses",
)

NON_CODE_LANGS = {"HTML", "CSS", "SCSS", "TeX", "Markdown", "Dockerfile", "Makefile", "Batchfile"}
WEB_LANGS = {"HTML", "JavaScript", "TypeScript", "CSS", "SCSS", "Astro", "MDX"}

I18N = {
    "zh": {
        "default_title": "🧭 StarTok — 个人 GitHub 星标知识图谱与方法论启示",
        "intro_tpl": '持续记录与结构化复盘 <a href="https://github.com/{user}?tab=stars"><code>@{user}</code></a> 的 GitHub 星标项目，按技术本质划分多板块精细专题，并在每一核心领域沉淀<b>脉络观察与实践启示</b>。',
        "convention_pushed": (
            "<b>阅读约定</b>：全部表格严格按 <b>仓库最后更新时间</b>（上行 <code>YYYY.MM.DD</code>）倒序排列，下行 <code>藏</code> 为收藏日期；"
            "<b>项目名</b>直达项目官网 / 主页（无独立网站时回退至 GitHub 仓库），右侧提供 <b>Paper</b> 与 <b>Repo</b> 快捷按钮；"
            "状态区分为 <code>✅ 开源</code> / <code>⏳ 待开源</code> / <code>🚫 不开源</code> / <code>🌐 仅主页</code> / <code>📚 综述·文档</code> / <code>🧩 Skill</code> / <code>📄 模板</code>。"
            "由 <a href=\"https://github.com/Nova-chen151/StarTok\">StarTok</a> + GitHub Actions 自动维护。"
        ),
        "convention_starred": (
            "<b>阅读约定</b>：全部表格严格按 <b>收藏时间</b> 倒序排列，上行 <code>YYYY.MM.DD</code> 为仓库最后更新日期，下行 <code>藏</code> 为收藏日期；"
            "<b>项目名</b>直达项目官网 / 主页（无独立网站时回退至 GitHub 仓库），右侧提供 <b>Paper</b> 与 <b>Repo</b> 快捷按钮。"
            "由 <a href=\"https://github.com/Nova-chen151/StarTok\">StarTok</a> + GitHub Actions 自动维护。"
        ),
        "nav_title": "## 📊 全景导航",
        "nav_col_pillar": "板块",
        "nav_col_module": "核心领域（点击直达）",
        "nav_col_brief": "涵盖精细专题一览",
        "inbox_title": "## 🆕 近期新增待归类",
        "inbox_note": "以下为近期新增星标（尚未配置 LLM API Key 或本次调用暂不可用，下次联网 LLM 同步时将自动归入精细专题）：",
        "global_title": "## 🔭 全局洞察与核心启示",
        "takeaways_heading": "💡 领域启示（Takeaways）",
        "col_project": "项目",
        "col_summary": "核心亮点",
        "col_date": "更新 / 收藏",
        "col_status": "状态",
        "col_links": "链接",
        "col_topic": "所属专题",
        "col_desc": "定位",
        "starred_prefix": "藏",
        "appendix_title": "## 📎 附录：待开源追踪清单与自研项目速查",
        "pending_title": "### 1. ⏳ 仅 README / 待开源 / 仅主页仓库追踪清单",
        "pending_note": "以下仓库当前尚未释放算法源码（或仅含主页/暂撤），优先关注近期仍有提交动态的仓库；一旦作者释出代码，定时任务将自动翻转为 <code>✅ 开源</code> 并从此表移出：",
        "mine_title": "### 2. 已星标的自研项目速查",
        "unclassified_topic": "近期新增待归类",
        "no_desc_fallback": "（暂无仓库简介，待下次 LLM 同步自动补全）",
        "status_open": "✅ 开源",
        "status_pending": "⏳ 待开源",
        "status_stub": "⏳ 待开源",
        "status_removed": "⏳ 暂下架",
        "status_closed": "🚫 不开源",
        "status_web": "🌐 仅主页",
        "status_awesome": "📚 综述",
        "status_doc": "📚 文档",
        "status_skill": "🧩 Skill",
        "status_template": "📄 模板",
    },
    "en": {
        "default_title": "🧭 StarTok — Personal GitHub Stars Knowledge Map & Takeaways",
        "intro_tpl": 'A living, LLM-curated knowledge map of <a href="https://github.com/{user}?tab=stars"><code>@{user}</code></a>\'s GitHub Stars — organized into fine-grained technical topics with actionable domain takeaways.',
        "convention_pushed": (
            "<b>Reading Guide</b>: Tables are strictly sorted by <b>last repo push</b> (top <code>YYYY.MM.DD</code>), with <code>★</code> showing your star date; "
            "<b>Project name</b> links to the official website/project page (falling back to GitHub); right column provides <b>Paper</b> &amp; <b>Repo</b> quick buttons; "
            "status distinguishes <code>✅ Open</code> / <code>⏳ Pending</code> / <code>🚫 Closed</code> / <code>🌐 Web Only</code> / <code>📚 List·Docs</code> / <code>🧩 Skill</code> / <code>📄 Template</code>. "
            "Auto-maintained by <a href=\"https://github.com/Nova-chen151/StarTok\">StarTok</a>."
        ),
        "convention_starred": (
            "<b>Reading Guide</b>: Tables are strictly sorted by <b>star date</b>, with top <code>YYYY.MM.DD</code> showing last repo push and <code>★</code> showing your star date; "
            "<b>Project name</b> links to the official website/project page (falling back to GitHub); right column provides <b>Paper</b> &amp; <b>Repo</b> quick buttons. "
            "Auto-maintained by <a href=\"https://github.com/Nova-chen151/StarTok\">StarTok</a>."
        ),
        "nav_title": "## 📊 Knowledge Map Overview",
        "nav_col_pillar": "Pillar",
        "nav_col_module": "Domain Module",
        "nav_col_brief": "Fine-Grained Topics",
        "inbox_title": "## 🆕 Recently Starred Inbox",
        "inbox_note": "Newly starred repositories awaiting LLM classification (will be filed automatically on the next LLM-enabled run):",
        "global_title": "## 🔭 Macro Trends & Key Takeaways",
        "takeaways_heading": "💡 Domain Takeaways",
        "col_project": "Project",
        "col_summary": "Highlights",
        "col_date": "Updated / Starred",
        "col_status": "Status",
        "col_links": "Links",
        "col_topic": "Topic",
        "col_desc": "Summary",
        "starred_prefix": "★",
        "appendix_title": "## 📎 Appendix: Pending Code Releases & Own Starred Projects",
        "pending_title": "### 1. ⏳ README-Only / Pending Code Release Tracker",
        "pending_note": "Repositories that currently contain only a README, placeholder, or project page. Once code is pushed, scheduled sync automatically flips them to <code>✅ Open</code> and removes them from this watchlist:",
        "mine_title": "### 2. Own Starred Projects",
        "unclassified_topic": "Inbox",
        "no_desc_fallback": "(No description yet; will be summarized on next LLM sync)",
        "status_open": "✅ Open",
        "status_pending": "⏳ Pending",
        "status_stub": "⏳ Pending",
        "status_removed": "⏳ Removed",
        "status_closed": "🚫 Closed",
        "status_web": "🌐 Web Only",
        "status_awesome": "📚 Awesome",
        "status_doc": "📚 Docs",
        "status_skill": "🧩 Skill",
        "status_template": "📄 Template",
    },
}


def get_github_token() -> str:
    tok = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or ""
    if tok:
        return tok.strip()
    try:
        return subprocess.check_output(["gh", "auth", "token"], text=True).strip()
    except Exception as exc:
        raise RuntimeError("Missing GITHUB_TOKEN environment variable (and `gh auth token` failed).") from exc


def resolve_target_user(catalog: dict, cli_user: str | None) -> str:
    if cli_user:
        return cli_user.strip()
    env_user = (os.environ.get("TARGET_GITHUB_USER") or os.environ.get("GITHUB_REPOSITORY_OWNER") or "").strip()
    if env_user:
        return env_user
    meta_user = (catalog.get("meta") or {}).get("github_user", "").strip()
    if meta_user:
        return meta_user
    # Fallback: query authenticated viewer
    try:
        tok = get_github_token()
        data = gh_graphql(tok, "{ viewer { login } }")
        login = (data.get("viewer") or {}).get("login")
        if login:
            return login
    except Exception:
        pass
    raise RuntimeError("Could not determine GitHub username. Pass --user or set TARGET_GITHUB_USER.")


def http_json(url: str, payload: dict, headers: dict[str, str], timeout: int = 60, retries: int = 3) -> dict:
    body = json.dumps(payload).encode("utf-8")
    last_err: Exception | None = None
    for attempt in range(retries):
        req = urllib.request.Request(url, data=body, headers=headers, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            err_body = ""
            try:
                err_body = e.read().decode("utf-8", errors="ignore")[:350]
            except Exception:
                pass
            last_err = RuntimeError(f"HTTP {e.code} from {url}: {err_body}")
            if e.code in (429, 500, 502, 503, 504) and attempt + 1 < retries:
                time.sleep(2 ** (attempt + 1))
                continue
            raise last_err from e
        except Exception as e:
            last_err = e
            if attempt + 1 < retries:
                time.sleep(2 ** (attempt + 1))
                continue
            raise
    assert last_err is not None
    raise last_err


def gh_graphql(token: str, query: str, variables: dict | None = None) -> dict:
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
        "User-Agent": "StarTok/2.0",
    }
    data = http_json(GITHUB_GRAPHQL_URL, {"query": query, "variables": variables or {}}, headers, timeout=45)
    if "errors" in data and not data.get("data"):
        raise RuntimeError(f"GraphQL errors: {data['errors']}")
    return data.get("data") or {}


def fetch_all_starred(token: str, username: str) -> list[dict]:
    query = """
    query($login: String!, $after: String) {
      user(login: $login) {
        starredRepositories(first: 100, after: $after, orderBy: {field: STARRED_AT, direction: DESC}) {
          totalCount
          pageInfo { hasNextPage endCursor }
          edges {
            starredAt
            node {
              nameWithOwner
              url
              homepageUrl
              description
              pushedAt
              primaryLanguage { name }
              repositoryTopics(first: 12) {
                nodes { topic { name } }
              }
            }
          }
        }
      }
    }
    """
    out = []
    after = None
    while True:
        data = gh_graphql(token, query, {"login": username, "after": after})
        sr = (data.get("user") or {}).get("starredRepositories")
        if not sr:
            raise RuntimeError(f"Unable to fetch starred repositories for user @{username}")
        for edge in sr["edges"]:
            n = edge["node"]
            out.append({
                "nameWithOwner": n["nameWithOwner"],
                "url": n["url"],
                "homepageUrl": (n.get("homepageUrl") or "").strip(),
                "description": (n.get("description") or "").strip(),
                "starredAt": edge["starredAt"],
                "pushedAt": n.get("pushedAt") or edge["starredAt"],
                "language": (n.get("primaryLanguage") or {}).get("name") or "",
                "topics": [t["topic"]["name"] for t in (n.get("repositoryTopics") or {}).get("nodes", [])],
            })
        if sr["pageInfo"]["hasNextPage"]:
            after = sr["pageInfo"]["endCursor"]
        else:
            break
    return out


def inspect_repos_batch(token: str, repo_names: list[str]) -> dict[str, dict]:
    inspected: dict[str, dict] = {}
    batch_size = 20
    for start in range(0, len(repo_names), batch_size):
        chunk = repo_names[start : start + batch_size]
        parts = []
        for i, full in enumerate(chunk):
            owner, name = full.split("/", 1)
            parts.append(
                f'r{i}: repository(owner:"{owner}", name:"{name}") {{\n'
                f'  isEmpty\n'
                f'  homepageUrl\n'
                f'  languages(first: 10, orderBy: {{field: SIZE, direction: DESC}}) {{\n'
                f'    totalSize\n'
                f'    edges {{ size node {{ name }} }}\n'
                f'  }}\n'
                f'  defaultBranchRef {{\n'
                f'    target {{ ... on Commit {{ tree {{ entries {{ name type }} }} }} }}\n'
                f'  }}\n'
                f'  rm1: object(expression:"HEAD:README.md") {{ ... on Blob {{ text }} }}\n'
                f'  rm2: object(expression:"HEAD:readme.md") {{ ... on Blob {{ text }} }}\n'
                f'  rm3: object(expression:"HEAD:README.MD") {{ ... on Blob {{ text }} }}\n'
                f'  rm4: object(expression:"HEAD:README.rst") {{ ... on Blob {{ text }} }}\n'
                f'}}'
            )
        query = "{\n" + "\n".join(parts) + "\n}"
        try:
            data = gh_graphql(token, query)
        except Exception as e:
            print(f"[warn] batch inspect failed at {start}: {e}", file=sys.stderr)
            continue
        for i, full in enumerate(chunk):
            node = data.get(f"r{i}") or {}
            langs = {}
            for edge in ((node.get("languages") or {}).get("edges") or []):
                langs[edge["node"]["name"]] = edge["size"]
            entries = [
                f"{e['name']}/" if e["type"] == "tree" else e["name"]
                for e in ((((node.get("defaultBranchRef") or {}).get("target") or {}).get("tree") or {}).get("entries") or [])
            ]
            readme = ""
            for k in ("rm1", "rm2", "rm3", "rm4"):
                obj = node.get(k)
                if obj and obj.get("text"):
                    readme = obj["text"]
                    break
            inspected[full] = {
                "isEmpty": bool(node.get("isEmpty")),
                "homepageUrl": (node.get("homepageUrl") or "").strip(),
                "langs": langs,
                "totalLangBytes": (node.get("languages") or {}).get("totalSize", 0),
                "entries": entries,
                "readme": readme,
            }
    return inspected


def clean_url(u: str) -> str:
    if not u:
        return ""
    u = u.strip().rstrip(".,;)>]\"'")
    if u.startswith(("http://", "https://")):
        return u
    return ""


def is_paper_url(u: str) -> bool:
    low = u.lower()
    if any(d in low for d in PAPER_DOMAINS):
        return True
    if low.endswith(".pdf") and not any(b in low for b in ("license", "resume", "cv.pdf", "slide", "poster")):
        return True
    return False


def normalize_arxiv(u: str) -> str:
    m = re.search(r"arxiv\.org/(?:abs|pdf|html)/(\d{4}\.\d{4,5}(?:v\d+)?)", u)
    if m:
        aid = re.sub(r"v\d+$", "", m.group(1))
        return f"https://arxiv.org/abs/{aid}"
    return u


def is_valid_website(u: str) -> bool:
    u = clean_url(u)
    if not u:
        return False
    low = u.lower()
    if is_paper_url(low):
        return False
    if low.endswith((".pdf", ".zip", ".tar.gz", ".mp4", ".gif", ".md")) or "slides" in low:
        return False
    if any(b in low for b in BAD_WEB_DOMAINS):
        return False
    return True


def extract_links(full_name: str, readme: str, desc: str, homepage: str, skip_paper: bool = False) -> tuple[str, str]:
    website_url = ""
    paper_url = ""

    hp = clean_url(homepage)
    if hp:
        if is_paper_url(hp):
            if not skip_paper:
                paper_url = normalize_arxiv(hp)
        elif is_valid_website(hp):
            website_url = hp

    if not paper_url and desc and not skip_paper:
        for m in re.findall(r"https?://[^\s\)\]>\"']+", desc):
            cu = clean_url(m)
            if is_paper_url(cu):
                paper_url = normalize_arxiv(cu)
                break

    if not readme:
        return website_url, paper_url

    lines = readme.splitlines()
    header_lines = []
    for ln in lines[:90]:
        if re.match(r"^#{1,3}\s+.*(acknowledg|related|reference|installation|getting started|quick start|setup|dataset|usage)", ln, re.I):
            if len(header_lines) > 12:
                break
        header_lines.append(ln)
    header = "\n".join(header_lines)

    badge_links = re.findall(r"\[!\[([^\]]*)\]\([^\)]+\)\]\((https?://[^\s\)]+)\)", header)
    md_links = re.findall(r"(?<!!)\[([^\[\]]{0,160})\]\((https?://[^\s\)]+)\)", header)
    html_links = re.findall(r'<a[^>]+href=["\'](https?://[^"\']+)["\'][^>]*>(.*?)</a>', header, flags=re.I | re.S)
    labeled = (
        [(lbl, clean_url(u)) for lbl, u in badge_links]
        + [(lbl, clean_url(u)) for lbl, u in md_links]
        + [(lbl, clean_url(u)) for u, lbl in html_links]
    )

    if not website_url:
        for lbl, u in labeled:
            l = lbl.lower()
            if any(k in l for k in ["project page", "project website", "homepage", "website", "webpage", "project-page", "project_page", "project-web", "demo page", "project"]):
                if is_valid_website(u):
                    website_url = u
                    break
    if not website_url:
        repo_short = full_name.split("/")[1].lower().replace("_", "").replace("-", "")
        for _, u in labeled:
            if is_valid_website(u):
                ulow = u.lower().replace("_", "").replace("-", "")
                if ".github.io" in ulow and (repo_short[:6] in ulow or full_name.split("/")[0].lower() in ulow):
                    website_url = u
                    break

    if not skip_paper:
        if not paper_url:
            for lbl, u in labeled:
                l = lbl.lower()
                if any(k in l for k in ["paper", "arxiv", "pdf", "preprint", "technical report", "tech report", "manuscript", "article", "openreview", "cvf", "ieee", "iclr", "cvpr", "iccv", "eccv", "neurips", "icml", "corl", "icra", "aaai"]):
                    if is_paper_url(u):
                        paper_url = normalize_arxiv(u)
                        break
        if not paper_url:
            for _, u in labeled:
                if is_paper_url(u):
                    paper_url = normalize_arxiv(u)
                    break
        if not paper_url:
            for u in re.findall(r"https?://[^\s\)\]>\"'<]+", header):
                cu = clean_url(u)
                if is_paper_url(cu):
                    paper_url = normalize_arxiv(cu)
                    break
        if not paper_url:
            bibs = re.findall(r"@(?:article|inproceedings|misc|techreport)\{[^@]{20,1200}", readme, flags=re.I)
            if bibs:
                b0 = bibs[0]
                m_ep = re.search(r"eprint\s*=\s*[\{\"']?(\d{4}\.\d{4,5})", b0)
                if m_ep:
                    paper_url = f"https://arxiv.org/abs/{m_ep.group(1)}"
                else:
                    m_arx = re.search(r"arXiv[:\s]+(\d{4}\.\d{4,5})", b0, flags=re.I)
                    if m_arx:
                        paper_url = f"https://arxiv.org/abs/{m_arx.group(1)}"
                    else:
                        m_url = re.search(r"url\s*=\s*[\{\"'](https?://[^\}\"'\s]+)", b0)
                        if m_url and is_paper_url(m_url.group(1)):
                            paper_url = normalize_arxiv(clean_url(m_url.group(1)))

    return website_url, paper_url


def detect_status_code(full_name: str, info: dict, desc: str) -> str:
    """
    Returns language-neutral status code:
      open | pending | stub | removed | closed | web | awesome | doc | skill | template
    """
    langs = info.get("langs") or {}
    entries = info.get("entries") or []
    readme = info.get("readme") or ""
    low_name = full_name.lower()
    low_desc = desc.lower()
    low_rm = readme[:3000].lower()

    if info.get("isEmpty"):
        return "pending"
    if "暂时下架" in readme[:1000]:
        return "removed"

    code_bytes = sum(v for k, v in langs.items() if k not in NON_CODE_LANGS)
    non_web_code_bytes = sum(v for k, v in langs.items() if k not in (NON_CODE_LANGS | WEB_LANGS))

    if "awesome-" in low_name or "arxiv-daily" in low_name or "arxiv_daily" in low_name or ("curated list" in low_desc and code_bytes < 5000):
        return "awesome"

    if langs.get("TeX", 0) > 1000 and code_bytes < 2000:
        return "template"

    if "skill" in low_name and code_bytes < 2000:
        return "skill"

    if full_name.endswith(".github.io"):
        return "web"

    if ("project-page/" in entries or ("index.html" in entries and non_web_code_bytes < 10000)) and non_web_code_bytes < 10000:
        if any(k in low_rm for k in ["project page", "project preview", "arxiv", "bibtex", "release code", "coming soon", "temporarily unavailable"]):
            return "web"

    if code_bytes < 1000:
        if "do not have time for code release" in low_rm:
            return "closed"
        if code_bytes > 0:
            return "stub"
        return "pending"

    return "open"


def normalize_status_code(raw: str) -> str:
    """Backwards-compatible mapping from emoji labels or canonical codes to canonical codes."""
    r = (raw or "").strip()
    if r in {"open", "pending", "stub", "removed", "closed", "web", "awesome", "doc", "skill", "template"}:
        return r
    if r.startswith("✅"):
        return "open"
    if r.startswith("🚫"):
        return "closed"
    if "下架" in r or "Removed" in r:
        return "removed"
    if "空壳" in r:
        return "stub"
    if r.startswith("⏳"):
        return "pending"
    if r.startswith("🌐"):
        return "web"
    if r.startswith("📚"):
        return "awesome" if ("综述" in r or "索引" in r or "Awesome" in r) else "doc"
    if r.startswith("🧩"):
        return "skill"
    if r.startswith("📄"):
        return "template"
    return "open"


def get_llm_candidates() -> list[tuple[str, str, str]]:
    api_key = (os.environ.get("LLM_API_KEY") or "").strip()
    if not api_key:
        return []
    base_url = (os.environ.get("LLM_BASE_URL") or DEFAULT_LLM_BASE).strip().rstrip("/")
    model_raw = (os.environ.get("LLM_MODEL") or DEFAULT_LLM_MODEL).strip()
    models = [m.strip() for m in model_raw.split(",") if m.strip()]
    return [(base_url, m, api_key) for m in models]


def call_llm_json(system_prompt: str, user_prompt: str) -> dict | list | None:
    candidates = get_llm_candidates()
    if not candidates:
        print("[info] LLM_API_KEY not set; skipping LLM call.", file=sys.stderr)
        return None

    for base_url, model, api_key in candidates:
        endpoint = base_url if base_url.endswith("/chat/completions") else f"{base_url}/chat/completions"
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "User-Agent": "StarTok/2.0",
        }
        payload = {
            "model": model,
            "temperature": 0.15,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
        }
        try:
            resp = http_json(endpoint, payload, headers, timeout=90, retries=2)
            content = resp["choices"][0]["message"]["content"].strip()
            m = re.search(r"```(?:json)?\s*([\s\S]*?)```", content)
            raw_json = m.group(1).strip() if m else content
            parsed = json.loads(raw_json)
            print(f"[info] LLM call succeeded with model={model} via {base_url}", file=sys.stderr)
            return parsed
        except Exception as e:
            print(f"[warn] LLM call failed (model={model}, base={base_url}): {e}", file=sys.stderr)
            continue
    return None


def test_llm_connection() -> bool:
    res = call_llm_json("Return strict JSON only.", 'Respond with exactly: {"ok": true}')
    ok = isinstance(res, dict) and res.get("ok") is True
    print(f"[info] LLM connectivity test: {'PASS' if ok else 'FAIL'} ({res})", file=sys.stderr)
    return ok


def bootstrap_taxonomy_with_llm(live_stars: list[dict], lang: str, user_focus: str) -> dict | None:
    """Design a tailored Pillar -> Module -> Fine-Topic taxonomy + insights for a user's star collection."""
    n = len(live_stars)
    if n < 30:
        scale_hint = "2-3 pillars, 4-6 modules, 8-14 fine-grained topics"
    elif n < 120:
        scale_hint = "3-5 pillars, 8-14 modules, 18-32 fine-grained topics"
    elif n < 300:
        scale_hint = "5-7 pillars, 14-20 modules, 35-55 fine-grained topics"
    else:
        scale_hint = "6-8 pillars, 18-26 modules, 50-80 fine-grained topics"

    # Build compact digest of up to 450 repos (fits easily in modern LLM context)
    lines = []
    for r in live_stars[:450]:
        topics_s = ",".join(r["topics"][:5])
        desc_s = r["description"][:110]
        lines.append(f"- {r['nameWithOwner']} [{r['language'] or '-'} | {topics_s}]: {desc_s}")
    digest = "\n".join(lines)

    lang_instruction = (
        "All titles, descriptions, briefs, global insights, and module takeaways MUST be written in concise, sharp Chinese (natural English technical terms allowed)."
        if lang == "zh"
        else "All titles, descriptions, briefs, global insights, and module takeaways MUST be written in concise, sharp English."
    )
    focus_line = f"User's research / engineering focus: {user_focus}\n" if user_focus else ""

    system_prompt = (
        "You are an expert software architect and AI researcher designing a personal GitHub Stars Knowledge Map.\n"
        f"{lang_instruction}\n"
        f"Based on the starred repositories provided, design a clean, orthogonal, fine-grained 3-level taxonomy ({scale_hint}).\n"
        "Do NOT include numeric repo counts anywhere in titles or prose.\n"
        "Output STRICT JSON matching this exact schema:\n"
        "{\n"
        '  "global_insights": {\n'
        '    "intro": "1-2 sentence synthesis of the user\'s overall technology radar",\n'
        '    "waves": [\n'
        '      {"title": "🌊 Wave 1: ...", "body": "Concrete strategic takeaway referencing key repos"}\n'
        "    ]\n"
        "  },\n"
        '  "pillars": [\n'
        '    {"id": "1", "title": "Pillar 1: 🚗 ...", "short": "Pillar Short Name", "desc": "1-line scope", "modules": ["1.1", "1.2"]}\n'
        "  ],\n"
        '  "modules": {\n'
        '    "1.1": {\n'
        '      "title": "1.1 Module Title",\n'
        '      "brief": "Topic A · Topic B · Topic C",\n'
        '      "insights": ["Actionable takeaway 1 with **bold key point** and `RepoName`", "Actionable takeaway 2"],\n'
        '      "topics": [{"id": "1.1.1", "title": "Fine Topic 1"}, {"id": "1.1.2", "title": "Fine Topic 2"}]\n'
        "    }\n"
        "  }\n"
        "}\n"
        "Ensure every module referenced in pillars exists in modules, IDs are strictly '1', '1.1', '1.1.1', and there are 3-5 global waves and 2 concise insights per module."
    )
    user_prompt = f"{focus_line}Starred repositories ({len(live_stars)} total):\n{digest}"

    parsed = call_llm_json(system_prompt, user_prompt)
    if not isinstance(parsed, dict):
        return None
    if not parsed.get("pillars") or not parsed.get("modules"):
        return None
    # Validate referential integrity
    for p in parsed["pillars"]:
        if not p.get("id") or not p.get("modules"):
            return None
        for mid in p["modules"]:
            m = parsed["modules"].get(mid)
            if not m or not m.get("topics"):
                return None
    return parsed


def build_fallback_taxonomy(live_stars: list[dict], lang: str) -> dict:
    """Zero-LLM deterministic fallback taxonomy grouped by primary language."""
    lang_counts = Counter(r["language"] or "Other" for r in live_stars)
    top_langs = [lg for lg, _ in lang_counts.most_common(6)]
    if "Other" not in top_langs:
        top_langs.append("Other")

    topics = [{"id": f"1.1.{i}", "title": lg} for i, lg in enumerate(top_langs, 1)]
    if lang == "zh":
        return {
            "global_insights": {
                "intro": "当前运行在无 LLM Key 模式下，已按编程语言自动分组并完成开源状态检测、官网/论文链接提取与更新时间排序。配置任意 OpenAI 兼容 API Key 后可解锁全自动精细专题与领域启示。",
                "waves": [],
            },
            "pillars": [{"id": "1", "title": "板块一：⭐ 全部星标项目（按语言自动分组）", "short": "全部星标", "desc": "配置 LLM_API_KEY 后将自动重构为多板块精细技术专题", "modules": ["1.1"]}],
            "modules": {
                "1.1": {
                    "title": "1.1 按编程语言分组",
                    "brief": " · ".join(top_langs),
                    "insights": ["配置 `LLM_API_KEY`（如 Google AI Studio 免费 Gemini）并触发 `bootstrap=true`，即可自动按研究/技术方向细分专题并生成领域启示。"],
                    "topics": topics,
                }
            },
        }
    return {
        "global_insights": {
            "intro": "Running in Zero-Key mode: repositories are grouped by primary language with automatic open-source detection, website/paper link extraction, and last-updated sorting. Configure any OpenAI-compatible LLM_API_KEY to unlock automatic multi-level topic taxonomy & domain takeaways.",
            "waves": [],
        },
        "pillars": [{"id": "1", "title": "Pillar 1: ⭐ All Starred Repositories (Grouped by Language)", "short": "All Stars", "desc": "Set LLM_API_KEY and run bootstrap to unlock automatic fine-grained topics", "modules": ["1.1"]}],
        "modules": {
            "1.1": {
                "title": "1.1 By Primary Language",
                "brief": " · ".join(top_langs),
                "insights": ["Configure `LLM_API_KEY` (e.g., free Google AI Studio Gemini) and run workflow with `bootstrap=true` for automatic fine-grained taxonomy and takeaways."],
                "topics": topics,
            }
        },
    }


def classify_repos_with_llm(catalog: dict, items: list[dict], username: str, lang: str) -> dict[str, tuple[str, str]]:
    if not items:
        return {}

    valid_topics = {}
    topic_lines = []
    for p in catalog["pillars"]:
        for mid in p["modules"]:
            m = catalog["modules"][mid]
            for t in m["topics"]:
                valid_topics[t["id"]] = t["title"]
                topic_lines.append(f"- {t['id']}: {t['title']} ({m['title']})")
    taxonomy_text = "\n".join(topic_lines)

    if lang == "zh":
        system_prompt = (
            "你是资深技术与科研情报分析师。请将下列 GitHub 仓库精准归入下方既有精细专题之一，并撰写 1 句高信息密度的中文简介。\n"
            "严格要求：\n"
            "1. topic_id 必须是下方列表中的精确编号，禁止自造编号。\n"
            "2. summary_zh 控制在 20~55 个中文字符（可含英文模型名与顶会缩写如 [CVPR'26]），直击核心方法与亮点，不要废话。\n"
            f"3. 若仓库 owner 为 {username}，请在 summary_zh 开头加上 \"⭐自研｜\"。\n"
            "4. 只输出严格合法的 JSON 数组：[{\"repo\": \"owner/name\", \"topic_id\": \"x.y.z\", \"summary_zh\": \"...\"}]。\n\n"
            f"可选精细专题列表：\n{taxonomy_text}"
        )
    else:
        system_prompt = (
            "You are a senior technical researcher & engineer. Classify each GitHub repository into the single best-matching fine-grained topic below and write a crisp, high-signal 1-sentence summary (12-25 words).\n"
            "Strict requirements:\n"
            "1. topic_id MUST be an exact ID from the list below.\n"
            "2. Include venue tag like [CVPR'26] when known; highlight core method/value without fluff.\n"
            f"3. If repo owner is {username}, prefix summary_zh with \"⭐ Own | \".\n"
            "4. Return STRICT JSON array only: [{\"repo\": \"owner/name\", \"topic_id\": \"x.y.z\", \"summary_zh\": \"...\"}].\n\n"
            f"Valid topics:\n{taxonomy_text}"
        )

    results: dict[str, tuple[str, str]] = {}
    batch_size = 12
    for start in range(0, len(items), batch_size):
        chunk = items[start : start + batch_size]
        blocks = []
        for it in chunk:
            rm_clean = re.sub(r"<[^>]+>", " ", it.get("readme", "")[:2400])
            rm_clean = re.sub(r"!\[[^\]]*\]\([^\)]*\)", " ", rm_clean)
            rm_lines = [ln.strip() for ln in rm_clean.splitlines() if ln.strip()][:10]
            snippet = " | ".join(rm_lines)[:420]
            blocks.append(
                f"Repo: {it['nameWithOwner']}\n"
                f"Description: {it.get('description') or '(none)'}\n"
                f"Language: {it.get('language') or '-'} | Topics: {', '.join(it.get('topics') or [])}\n"
                f"README excerpt: {snippet}\n"
            )
        parsed = call_llm_json(system_prompt, "Classify these repositories:\n\n" + "\n---\n".join(blocks))
        if isinstance(parsed, list):
            for entry in parsed:
                if not isinstance(entry, dict):
                    continue
                rname = str(entry.get("repo", "")).strip()
                tid = str(entry.get("topic_id", "")).strip()
                summ = str(entry.get("summary_zh") or entry.get("summary") or "").strip()
                if rname and tid in valid_topics and summ:
                    results[rname] = (tid, summ)
    return results


def safe_url(u: str) -> str:
    return html.escape(u.strip().replace(" ", "%20"), quote=True)


def render_inline_md(text: str) -> str:
    esc = html.escape(text)
    esc = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", esc)
    esc = re.sub(r"`([^`]+)`", r"<code>\1</code>", esc)
    return esc


def status_label(code: str, t: dict[str, str]) -> str:
    return t.get(f"status_{normalize_status_code(code)}", t["status_open"])


def make_buttons_html(paper_url: str, repo_url: str) -> str:
    btns = []
    if paper_url:
        btns.append(f'<a href="{safe_url(paper_url)}"><img src="{PAPER_BADGE}" height="18" alt="Paper"></a>')
    btns.append(f'<a href="{safe_url(repo_url)}"><img src="{REPO_BADGE}" height="18" alt="Repo"></a>')
    return "<br>".join(btns)


def fmt_project_cell(it: dict) -> str:
    owner, repo = it["name"].split("/", 1)
    proj_url = safe_url(it["project_url"])
    star_tag = " ⭐" if it["is_mine"] else ""
    return f'<small><a href="{proj_url}"><b>{html.escape(repo)}</b></a>{star_tag}<br><sub>{html.escape(owner)}</sub></small>'


def fmt_date_cell(it: dict, t: dict[str, str]) -> str:
    upd = it["pushed_date"].replace("-", ".")
    st = it["starred_date"].replace("-", ".")
    return f"<small><code>{upd}</code><br><sub>{t['starred_prefix']} {st}</sub></small>"


def render_repo_table_html(items: list[dict], t: dict[str, str]) -> list[str]:
    lines = [
        '<table width="100%">',
        "<thead><tr>",
        f'<th align="left" width="20%" nowrap><small>{t["col_project"]}</small></th>',
        f'<th align="left" width="51%"><small>{t["col_summary"]}</small></th>',
        f'<th align="center" width="12%" nowrap><small>{t["col_date"]}</small></th>',
        f'<th align="center" width="8%" nowrap><small>{t["col_status"]}</small></th>',
        f'<th align="center" width="9%" nowrap><small>{t["col_links"]}</small></th>',
        "</tr></thead>",
        "<tbody>",
    ]
    for it in items:
        lines.append(
            f"<tr>"
            f'<td align="left">{fmt_project_cell(it)}</td>'
            f'<td align="left"><small>{render_inline_md(it["summary"])}</small></td>'
            f'<td align="center" nowrap>{fmt_date_cell(it, t)}</td>'
            f'<td align="center" nowrap><small>{html.escape(status_label(it["status"], t))}</small></td>'
            f'<td align="center" nowrap>{make_buttons_html(it["paper_url"], it["url"])}</td>'
            f"</tr>"
        )
    lines.extend(["</tbody>", "</table>", ""])
    return lines


def render_markdown(catalog: dict) -> str:
    meta = catalog["meta"]
    user = meta["github_user"]
    lang = meta.get("lang", "zh")
    if lang not in I18N:
        lang = "zh"
    t = I18N[lang]
    sort_by = meta.get("sort_by", "pushed")

    repos = catalog["repos"]
    pillars = catalog["pillars"]
    modules = catalog["modules"]

    by_topic: dict[str, list[dict]] = {}
    inbox_items: list[dict] = []
    all_flat: list[dict] = []

    for full, info in repos.items():
        st_code = normalize_status_code(info.get("status", "open"))
        item = {
            "name": full,
            "url": info.get("url") or f"https://github.com/{full}",
            "project_url": info.get("website") or info.get("url") or f"https://github.com/{full}",
            "paper_url": info.get("paper") or "",
            "starredAt": info["starredAt"],
            "pushedAt": info["pushedAt"],
            "starred_date": info["starredAt"][:10],
            "pushed_date": info["pushedAt"][:10],
            "is_mine": full.lower().startswith(f"{user.lower()}/"),
            "summary": info["summary_zh"],
            "status": st_code,
            "tid": info["topic_id"],
        }
        all_flat.append(item)
        if item["tid"] == "INBOX":
            inbox_items.append(item)
        else:
            by_topic.setdefault(item["tid"], []).append(item)

    sort_key = (
        (lambda x: (x["starredAt"], x["pushedAt"], x["name"]))
        if sort_by == "starred"
        else (lambda x: (x["pushedAt"], x["starredAt"], x["name"]))
    )
    for items in by_topic.values():
        items.sort(key=sort_key, reverse=True)
    inbox_items.sort(key=sort_key, reverse=True)

    title = meta.get("title") or t["default_title"]
    out = [f"# {title}\n"]
    out.append(f"> <small>{t['intro_tpl'].format(user=html.escape(user))}</small>\n")
    conv = t["convention_starred"] if sort_by == "starred" else t["convention_pushed"]
    out.append(f"<small>{conv}</small>\n")

    # Overview Navigation Table
    if pillars:
        out.append("---\n")
        out.append(f"{t['nav_title']}\n")
        out.append('<table width="100%">')
        out.append("<thead><tr>")
        out.append(f'<th align="left" width="18%" nowrap><small>{t["nav_col_pillar"]}</small></th>')
        out.append(f'<th align="left" width="32%" nowrap><small>{t["nav_col_module"]}</small></th>')
        out.append(f'<th align="left" width="50%"><small>{t["nav_col_brief"]}</small></th>')
        out.append("</tr></thead><tbody>")
        for p in pillars:
            ps_label = html.escape(p["short"].replace("**", ""))
            ps_html = f'<small><a href="#p{p["id"]}"><b>{ps_label}</b></a></small>'
            for i, mid in enumerate(p["modules"]):
                m = modules[mid]
                pcol = ps_html if i == 0 else ""
                anchor = f"m{mid.replace('.', '-')}"
                out.append(
                    f"<tr>"
                    f'<td align="left" nowrap>{pcol}</td>'
                    f'<td align="left" nowrap><small><a href="#{anchor}">{html.escape(m["title"])}</a></small></td>'
                    f'<td align="left"><small>{html.escape(m["brief"])}</small></td>'
                    f"</tr>"
                )
        out.append("</tbody></table>\n")

    # Inbox Table (only if any unclassified repos exist)
    if inbox_items:
        out.append("---\n")
        out.append(f"{t['inbox_title']}\n")
        out.append(f"<small>{t['inbox_note']}</small>\n")
        out.extend(render_repo_table_html(inbox_items, t))

    # Global Insights
    gi = catalog.get("global_insights") or {}
    if gi.get("intro") or gi.get("waves"):
        out.append("---\n")
        out.append(f"{t['global_title']}\n")
        if gi.get("intro"):
            out.append(f"<small>{render_inline_md(gi['intro'])}</small>\n")
        for w in gi.get("waves") or []:
            out.append(f"- <small><b>{html.escape(w['title'])}</b>：{render_inline_md(w['body'])}</small>" if lang == "zh" else f"- <small><b>{html.escape(w['title'])}</b>: {render_inline_md(w['body'])}</small>")
        out.append("")

    # Pillars -> Modules -> Topics
    topic_title_map: dict[str, str] = {}
    for p in pillars:
        out.append("---\n")
        out.append(f'<a id="p{p["id"]}"></a>\n')
        out.append(f"## {p['title']}\n")
        if p.get("desc"):
            out.append(f"<small><i>{html.escape(p['desc'])}</i></small>\n")

        for mid in p["modules"]:
            m = modules[mid]
            anchor = f"m{mid.replace('.', '-')}"
            out.append(f'<a id="{anchor}"></a>\n')
            out.append(f"### {m['title']}\n")
            if m.get("insights"):
                out.append(f"> <small><b>{t['takeaways_heading']}</b></small>")
                for ins in m["insights"]:
                    out.append(f"> - <small>{render_inline_md(ins)}</small>")
                out.append("")

            for topic in m["topics"]:
                tid, ttitle = topic["id"], topic["title"]
                topic_title_map[tid] = ttitle
                items = by_topic.get(tid, [])
                if not items:
                    continue
                out.append(f"#### {tid} {ttitle}\n")
                out.extend(render_repo_table_html(items, t))

    # Appendix
    unreleased = sorted(
        [
            x for x in all_flat
            if x["status"] in {"pending", "stub", "removed", "closed"}
            or (x["status"] == "web" and not x["is_mine"])
        ],
        key=sort_key,
        reverse=True,
    )
    mine_all = sorted([x for x in all_flat if x["is_mine"]], key=sort_key, reverse=True)

    if unreleased or mine_all:
        out.append("---\n")
        out.append(f"{t['appendix_title']}\n")

    if unreleased:
        out.append(f"{t['pending_title']}\n")
        out.append(f"<small>{t['pending_note']}</small>\n")
        out.append('<table width="100%"><thead><tr>')
        out.append(f'<th align="left" width="22%" nowrap><small>{t["col_project"]}</small></th>')
        out.append(f'<th align="left" width="46%"><small>{t["col_topic"]}</small></th>')
        out.append(f'<th align="center" width="13%" nowrap><small>{t["col_date"]}</small></th>')
        out.append(f'<th align="center" width="10%" nowrap><small>{t["col_status"]}</small></th>')
        out.append(f'<th align="center" width="9%" nowrap><small>{t["col_links"]}</small></th>')
        out.append("</tr></thead><tbody>")
        for it in unreleased:
            tlabel = f"<code>{it['tid']}</code> {html.escape(topic_title_map.get(it['tid'], t['unclassified_topic']))}"
            out.append(
                f"<tr>"
                f'<td align="left">{fmt_project_cell(it)}</td>'
                f'<td align="left"><small>{tlabel}</small></td>'
                f'<td align="center" nowrap>{fmt_date_cell(it, t)}</td>'
                f'<td align="center" nowrap><small>{html.escape(status_label(it["status"], t))}</small></td>'
                f'<td align="center" nowrap>{make_buttons_html(it["paper_url"], it["url"])}</td>'
                f"</tr>"
            )
        out.append("</tbody></table>\n")

    if mine_all:
        out.append(f"{t['mine_title']}\n")
        out.append('<table width="100%"><thead><tr>')
        out.append(f'<th align="left" width="21%" nowrap><small>{t["col_project"]}</small></th>')
        out.append(f'<th align="left" width="49%"><small>{t["col_desc"]}</small></th>')
        out.append(f'<th align="center" width="12%" nowrap><small>{t["col_date"]}</small></th>')
        out.append(f'<th align="center" width="9%" nowrap><small>{t["col_status"]}</small></th>')
        out.append(f'<th align="center" width="9%" nowrap><small>{t["col_links"]}</small></th>')
        out.append("</tr></thead><tbody>")
        for it in mine_all:
            summ_clean = re.sub(r"^(?:⭐自研｜|⭐ Own \| )", "", it["summary"])
            out.append(
                f"<tr>"
                f'<td align="left">{fmt_project_cell(it)}</td>'
                f'<td align="left"><small><code>{it["tid"]}</code> {render_inline_md(summ_clean)}</small></td>'
                f'<td align="center" nowrap>{fmt_date_cell(it, t)}</td>'
                f'<td align="center" nowrap><small>{html.escape(status_label(it["status"], t))}</small></td>'
                f'<td align="center" nowrap>{make_buttons_html(it["paper_url"], it["url"])}</td>'
                f"</tr>"
            )
        out.append("</tbody></table>\n")

    return "\n".join(out)


def main():
    parser = argparse.ArgumentParser(description="StarTok: sync GitHub Stars into a curated knowledge map.")
    parser.add_argument("--user", help="Target GitHub username (default: TARGET_GITHUB_USER / repo owner)")
    parser.add_argument("--lang", choices=["zh", "en"], help="Output language (default: README_LANG or zh)")
    parser.add_argument("--sort-by", choices=["pushed", "starred"], help="Table sort order (default: pushed)")
    parser.add_argument("--output", help="Output markdown path relative to repo root (default: OUTPUT_FILE or README.md)")
    parser.add_argument("--bootstrap", action="store_true", help="Force full taxonomy rebuild from scratch via LLM")
    parser.add_argument("--test-llm", action="store_true", help="Verify LLM API connectivity before syncing")
    parser.add_argument("--render-only", action="store_true", help="Re-render markdown from catalog.json without API calls")
    parser.add_argument("--dry-run", action="store_true", help="Run without writing catalog.json or output markdown")
    args = parser.parse_args()

    catalog = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
    meta = catalog.setdefault("meta", {})

    lang = args.lang or (os.environ.get("README_LANG") or meta.get("lang") or "zh").strip().lower()
    if lang not in ("zh", "en"):
        lang = "zh"
    sort_by = args.sort_by or (os.environ.get("SORT_BY") or meta.get("sort_by") or "pushed").strip().lower()
    if sort_by not in ("pushed", "starred"):
        sort_by = "pushed"
    user_focus = (os.environ.get("USER_FOCUS") or meta.get("user_focus") or "").strip()
    custom_title = (os.environ.get("README_TITLE") or meta.get("title") or "").strip()
    output_rel = args.output or (os.environ.get("OUTPUT_FILE") or "README.md").strip() or "README.md"
    output_path = ROOT / output_rel

    meta["lang"] = lang
    meta["sort_by"] = sort_by
    if user_focus:
        meta["user_focus"] = user_focus
    if custom_title:
        meta["title"] = custom_title

    if args.test_llm:
        test_llm_connection()

    if not args.render_only:
        token = get_github_token()
        username = resolve_target_user(catalog, args.user)
        meta["github_user"] = username

        live_stars = fetch_all_starred(token, username)
        live_map = {r["nameWithOwner"]: r for r in live_stars}
        print(f"[info] Fetched {len(live_stars)} starred repos for @{username}", file=sys.stderr)

        # Auto-bootstrap when taxonomy is empty or --bootstrap requested
        need_bootstrap = args.bootstrap or not catalog.get("pillars")
        if need_bootstrap:
            print("[info] Bootstrapping taxonomy from scratch...", file=sys.stderr)
            tax = bootstrap_taxonomy_with_llm(live_stars, lang=lang, user_focus=user_focus)
            used_fallback = False
            if not tax:
                print("[info] Falling back to zero-LLM language-based grouping.", file=sys.stderr)
                tax = build_fallback_taxonomy(live_stars, lang=lang)
                used_fallback = True
            catalog["global_insights"] = tax.get("global_insights") or {}
            catalog["pillars"] = tax["pillars"]
            catalog["modules"] = tax["modules"]
            catalog["repos"] = {}

            # Inspect all repos once during bootstrap for accurate status + website + paper links
            all_names = [r["nameWithOwner"] for r in live_stars]
            inspected = inspect_repos_batch(token, all_names)

            llm_map: dict[str, tuple[str, str]] = {}
            if not used_fallback:
                payload = [
                    {
                        "nameWithOwner": r["nameWithOwner"],
                        "description": r["description"],
                        "language": r["language"],
                        "topics": r["topics"],
                        "readme": (inspected.get(r["nameWithOwner"]) or {}).get("readme", ""),
                    }
                    for r in live_stars
                ]
                llm_map = classify_repos_with_llm(catalog, payload, username=username, lang=lang)

            # Map fallback language topic lookup
            fallback_lang_topic = {}
            if used_fallback:
                for topic in catalog["modules"]["1.1"]["topics"]:
                    fallback_lang_topic[topic["title"]] = topic["id"]

            for r in live_stars:
                full = r["nameWithOwner"]
                info = inspected.get(full) or {}
                st_code = detect_status_code(full, info, r["description"])
                skip_paper = st_code in {"awesome", "doc", "skill", "template"}
                web, pap = extract_links(full, info.get("readme", ""), r["description"], info.get("homepageUrl") or r["homepageUrl"], skip_paper=skip_paper)

                if full in llm_map:
                    tid, summ = llm_map[full]
                elif used_fallback:
                    lg = r["language"] or "Other"
                    tid = fallback_lang_topic.get(lg, fallback_lang_topic["Other"])
                    summ = r["description"] or I18N[lang]["no_desc_fallback"]
                else:
                    tid = "INBOX"
                    summ = r["description"] or I18N[lang]["no_desc_fallback"]

                catalog["repos"][full] = {
                    "topic_id": tid,
                    "summary_zh": summ,
                    "status": st_code,
                    "status_locked": st_code in {"awesome", "doc", "skill", "template"},
                    "website": web,
                    "paper": pap,
                    "starredAt": r["starredAt"],
                    "pushedAt": r["pushedAt"],
                    "url": r["url"],
                }
        else:
            # Incremental sync
            existing = catalog["repos"]
            removed = [k for k in list(existing.keys()) if k not in live_map]
            for k in removed:
                del existing[k]
            if removed:
                print(f"[info] Removed {len(removed)} unstarred repos", file=sys.stderr)

            new_names, recheck_names, inbox_names = [], [], []
            for full, r in live_map.items():
                if full not in existing:
                    new_names.append(full)
                else:
                    cur = existing[full]
                    old_pushed = cur.get("pushedAt", "")
                    cur["starredAt"] = r["starredAt"]
                    cur["pushedAt"] = r["pushedAt"]
                    cur["url"] = r["url"]
                    cur["status"] = normalize_status_code(cur.get("status", "open"))
                    if cur.get("topic_id") == "INBOX":
                        inbox_names.append(full)
                    is_pending = (not cur.get("status_locked")) and cur["status"] in {"pending", "stub", "removed", "closed", "web"}
                    if is_pending or (r["pushedAt"] > old_pushed and (not cur.get("website") or not cur.get("paper"))):
                        recheck_names.append(full)

            to_inspect = sorted(set(new_names + recheck_names + inbox_names))
            inspected = inspect_repos_batch(token, to_inspect) if to_inspect else {}
            print(f"[info] New={len(new_names)}, Recheck={len(recheck_names)}, Inbox={len(inbox_names)}, Inspected={len(inspected)}", file=sys.stderr)

            for full in recheck_names:
                info = inspected.get(full)
                if not info:
                    continue
                cur = existing[full]
                r = live_map[full]
                if not cur.get("status_locked"):
                    new_st = detect_status_code(full, info, r["description"])
                    if cur["status"] in {"pending", "stub", "removed", "closed", "web"} and new_st == "open":
                        print(f"[info] Flipped to open-source: {full}", file=sys.stderr)
                        cur["status"] = new_st
                skip_paper = cur["status"] in {"awesome", "doc", "skill", "template"}
                web, pap = extract_links(full, info["readme"], r["description"], info["homepageUrl"] or r["homepageUrl"], skip_paper=skip_paper)
                if not cur.get("website") and web:
                    cur["website"] = web
                if not cur.get("paper") and pap:
                    cur["paper"] = pap

            to_classify = new_names + [n for n in inbox_names if n not in new_names]
            payload = [
                {
                    "nameWithOwner": full,
                    "description": live_map[full]["description"],
                    "language": live_map[full]["language"],
                    "topics": live_map[full]["topics"],
                    "readme": (inspected.get(full) or {}).get("readme", ""),
                }
                for full in to_classify
            ]
            llm_map = classify_repos_with_llm(catalog, payload, username=username, lang=lang) if payload else {}

            for full in to_classify:
                r = live_map[full]
                info = inspected.get(full) or {}
                st_code = detect_status_code(full, info, r["description"])
                skip_paper = st_code in {"awesome", "doc", "skill", "template"}
                web, pap = extract_links(full, info.get("readme", ""), r["description"], info.get("homepageUrl") or r["homepageUrl"], skip_paper=skip_paper)

                if full in llm_map:
                    tid, summ = llm_map[full]
                else:
                    tid = "INBOX"
                    raw_desc = r["description"] or I18N[lang]["no_desc_fallback"]
                    summ = raw_desc

                existing[full] = {
                    "topic_id": tid,
                    "summary_zh": summ,
                    "status": st_code,
                    "status_locked": st_code in {"awesome", "doc", "skill", "template"},
                    "website": web,
                    "paper": pap,
                    "starredAt": r["starredAt"],
                    "pushedAt": r["pushedAt"],
                    "url": r["url"],
                }

        catalog["repos"] = dict(sorted(catalog["repos"].items()))

    md = render_markdown(catalog)
    if args.dry_run:
        print(f"[dry-run] Would write {output_path.name} ({len(md):,} chars, {len(md.splitlines())} lines)")
        return

    CATALOG_PATH.write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    output_path.write_text(md, encoding="utf-8")
    print(f"[ok] Updated {CATALOG_PATH.relative_to(ROOT)} ({len(catalog['repos'])} repos) and {output_path.relative_to(ROOT)} ({len(md.splitlines())} lines)")


if __name__ == "__main__":
    main()
