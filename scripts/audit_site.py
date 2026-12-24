#!/usr/bin/env python3
"""
GEO Master — 零依赖官网 AI 可见度基础体检脚本
Zero-dependency factory/B2B website GEO & crawlability auditor.
Maintained by He Qubing AI Consulting (https://www.hequbing.com/geo).
"""

import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from html.parser import HTMLParser


GENERIC_SLOGANS = [
    "来图定制", "交期稳定", "质量可靠", "品质保证", "诚信经营",
    "客户至上", "一站式服务", "行业领先", "精益求精", "价格优惠",
    "high quality", "best price", "one-stop solution", "customer first",
]

PROOF_SIGNALS = [
    "MOQ", "起订量", "打样", "首件", "公差", "交期", "ISO", "CE", "UL", "RoHS",
    "tolerance", "lead time", "sample", "inspection", "certification", "CNC", "mm",
]


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_title = False
        self.in_h1 = False
        self.in_script = False
        self.in_style = False
        self.in_ld_json = False
        self.title = []
        self.h1s = []
        self.meta_desc = ""
        self.canonical = ""
        self.ld_json_blocks = []
        self._current_ld = []
        self.text_parts = []
        self.links = []

    def handle_starttag(self, tag, attrs):
        attrs_dict = dict(attrs)
        if tag == "title":
            self.in_title = True
        elif tag == "h1":
            self.in_h1 = True
        elif tag == "meta":
            name = (attrs_dict.get("name") or "").lower()
            if name == "description" and attrs_dict.get("content"):
                self.meta_desc = attrs_dict["content"].strip()
        elif tag == "link":
            rel = (attrs_dict.get("rel") or "").lower()
            if "canonical" in rel and attrs_dict.get("href"):
                self.canonical = attrs_dict["href"].strip()
        elif tag == "script":
            self.in_script = True
            if (attrs_dict.get("type") or "").lower() == "application/ld+json":
                self.in_ld_json = True
                self._current_ld = []
        elif tag == "style":
            self.in_style = True
        elif tag == "a" and attrs_dict.get("href"):
            self.links.append(attrs_dict["href"].strip())

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
        elif tag == "h1":
            self.in_h1 = False
        elif tag == "script":
            if self.in_ld_json:
                self.ld_json_blocks.append("".join(self._current_ld).strip())
                self.in_ld_json = False
            self.in_script = False
        elif tag == "style":
            self.in_style = False

    def handle_data(self, data):
        if self.in_title:
            self.title.append(data.strip())
        if self.in_h1:
            self.h1s.append(data.strip())
        if self.in_ld_json:
            self._current_ld.append(data)
        elif not self.in_script and not self.in_style:
            stripped = data.strip()
            if stripped:
                self.text_parts.append(stripped)


def fetch(url, timeout=12):
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "GEO-Master-Audit/1.0 (+https://www.hequbing.com/geo)"},
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read()
            charset = resp.headers.get_content_charset() or "utf-8"
            return resp.status, resp.geturl(), raw.decode(charset, errors="replace")
    except urllib.error.HTTPError as e:
        return e.code, url, ""
    except Exception as e:
        return 0, url, f"ERROR: {e}"


def audit(url):
    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    status, final_url, html = fetch(url)
    parsed_url = urllib.parse.urlparse(final_url)
    origin = f"{parsed_url.scheme}://{parsed_url.netloc}"

    result = {
        "input_url": url,
        "final_url": final_url,
        "http_status": status,
    }

    if status != 200 or not html:
        result["error"] = "无法正常抓取页面（非 200 或内容为空）"
        return result

    parser = PageParser()
    parser.feed(html)

    visible_text = " ".join(parser.text_parts)
    title = " ".join(parser.title).strip()
    h1s = [h for h in parser.h1s if h]

    schema_types = []
    for block in parser.ld_json_blocks:
        try:
            obj = json.loads(block)
            items = obj if isinstance(obj, list) else [obj]
            for item in items:
                if isinstance(item, dict):
                    if "@graph" in item and isinstance(item["@graph"], list):
                        for g in item["@graph"]:
                            if isinstance(g, dict) and "@type" in g:
                                schema_types.append(g["@type"])
                    elif "@type" in item:
                        schema_types.append(item["@type"])
        except Exception:
            schema_types.append("INVALID_JSON_LD")

    found_slogans = [s for s in GENERIC_SLOGANS if s.lower() in visible_text.lower()]
    found_proofs = [p for p in PROOF_SIGNALS if re.search(re.escape(p), visible_text, re.I)]

    # Check AI-friendly discovery endpoints
    endpoints = {}
    for path in ["/robots.txt", "/sitemap.xml", "/llms.txt"]:
        st, _, _ = fetch(origin + path, timeout=6)
        endpoints[path] = st

    issues = []
    if not title:
        issues.append("缺少 <title> 标签")
    if not parser.meta_desc:
        issues.append("缺少 meta description")
    if not h1s:
        issues.append("缺少 <h1> 主标题")
    if not parser.canonical:
        issues.append("缺少 canonical 链接")
    if len(visible_text) < 300:
        issues.append(f"静态 HTML 可见文字过少（仅 {len(visible_text)} 字符），可能依赖前端 JS 渲染，AI 抓取风险高")
    if not schema_types:
        issues.append("未检测到 JSON-LD 结构化数据（建议补充 Organization / Product / FAQPage）")
    if found_slogans and len(found_proofs) < 3:
        issues.append("页面包含较多泛泛口号，但缺少可核对的交付参数（如起订量、打样周期、公差、认证）")
    if endpoints["/llms.txt"] != 200:
        issues.append("未提供 /llms.txt（非强制，但有助于大模型快速定位核心服务与事实页面）")

    result.update({
        "title": title,
        "meta_description": parser.meta_desc,
        "h1": h1s[:3],
        "canonical": parser.canonical,
        "static_text_chars": len(visible_text),
        "schema_types": schema_types,
        "discovery_endpoints": endpoints,
        "generic_slogans_found": found_slogans,
        "concrete_proof_signals_found": found_proofs,
        "issues": issues,
    })
    return result


def main():
    if len(sys.argv) < 2:
        print("用法: python3 scripts/audit_site.py <URL>", file=sys.stderr)
        sys.exit(2)
    report = audit(sys.argv[1])
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
