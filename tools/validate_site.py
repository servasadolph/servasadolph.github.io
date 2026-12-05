#!/usr/bin/env python3
"""Validate the generated Jekyll site without network access."""

from __future__ import annotations

import os
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


SITE_ROOT = Path(__file__).resolve().parents[1]
BUILT = Path(os.environ.get("SITE_OUTPUT", SITE_ROOT / "_site"))
SITE_HOST = "servasadolph.github.io"


class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.links: list[str] = []
        self.images: list[str] = []
        self.buttons: list[dict[str, str]] = []
        self.ids: set[str] = set()
        self.h1_count = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attributes = {key.lower(): value or "" for key, value in attrs}
        if "id" in attributes and attributes["id"]:
            self.ids.add(attributes["id"])
        if tag.lower() == "a" and "href" in attributes:
            self.links.append(attributes["href"])
        elif tag.lower() == "img" and "src" in attributes:
            self.images.append(attributes["src"])
        elif tag.lower() == "button":
            self.buttons.append(attributes)
        if tag.lower() == "h1":
            self.h1_count += 1

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.handle_starttag(tag, attrs)


def parse_page(path: Path) -> PageParser:
    parser = PageParser()
    parser.feed(path.read_text(encoding="utf-8"))
    parser.close()
    return parser


def resolve_local_path(value: str, current_page: Path) -> tuple[Path | None, str]:
    """Resolve a same-site URL to a built path and return its fragment."""
    split = urlsplit(value)
    if split.scheme or split.netloc:
        if split.netloc.lower() != SITE_HOST or split.scheme.lower() not in {"http", "https"}:
            return None, ""
        path = split.path or "/"
    elif value.startswith("/"):
        path = split.path or "/"
    elif value.startswith("#"):
        path = "/" + str(current_page.relative_to(BUILT).parent).replace("\\", "/")
        if path == "/.":
            path = "/"
    else:
        return None, ""

    path = unquote(path)
    if path == "/":
        target = BUILT / "index.html"
    elif path.endswith("/"):
        target = BUILT / path.lstrip("/") / "index.html"
    elif Path(path).suffix:
        target = BUILT / path.lstrip("/")
    else:
        target = BUILT / path.lstrip("/") / "index.html"
    return target, unquote(split.fragment)


def main() -> int:
    failures: list[str] = []
    if not BUILT.is_dir():
        print("FAIL: no built _site directory found; run Jekyll first")
        return 1

    pages = sorted(BUILT.rglob("*.html"))
    if not pages:
        print("FAIL: no built HTML pages found under _site")
        return 1

    parsed: dict[Path, PageParser] = {}
    texts: dict[Path, str] = {}
    for page in pages:
        try:
            texts[page] = page.read_text(encoding="utf-8")
            parsed[page] = parse_page(page)
        except (OSError, UnicodeError) as exc:
            failures.append(f"{page.relative_to(BUILT)}: cannot parse page ({exc})")

    link_checks = 0
    image_checks = 0
    for page, parser in parsed.items():
        rel = page.relative_to(BUILT)
        if parser.h1_count != 1:
            failures.append(f"{rel}: expected exactly one <h1>, found {parser.h1_count}")

        for value in parser.links:
            target, fragment = resolve_local_path(value, page)
            if target is None:
                continue
            link_checks += 1
            if not target.is_file():
                failures.append(f"{rel}: broken internal link {value!r} -> {target}")
                continue
            if fragment:
                target_parser = parsed.get(target)
                if target_parser is None:
                    continue
                if fragment not in target_parser.ids:
                    failures.append(f"{rel}: missing anchor {value!r} -> id={fragment!r}")

        for value in parser.images:
            target, _ = resolve_local_path(value, page)
            if target is None:
                continue
            image_checks += 1
            if not target.is_file():
                failures.append(f"{rel}: missing image {value!r} -> {target}")

    index = BUILT / "index.html"
    index_parser = parsed.get(index)
    if index_parser is None:
        failures.append("index.html: representative homepage was not generated")
    else:
        required_controls = {
            "site-nav-hidden-links": "masthead navigation button",
            "author-profile-links": "profile links button",
        }
        for control_id, label in required_controls.items():
            matches = [
                button for button in index_parser.buttons
                if button.get("aria-controls") == control_id
            ]
            if len(matches) != 1:
                failures.append(f"index.html: expected one {label} with aria-controls={control_id!r}")
                continue
            button = matches[0]
            if button.get("type", "").lower() != "button":
                failures.append(f"index.html: {label} must have type=button")
            if not button.get("aria-label", "").strip():
                failures.append(f"index.html: {label} must have a non-empty aria-label")
            if button.get("aria-expanded", "").lower() not in {"true", "false"}:
                failures.append(f"index.html: {label} must have aria-expanded=true or false")
            if control_id not in index_parser.ids:
                failures.append(f"index.html: {label} target id={control_id!r} is missing")

    if failures:
        print(f"{len(failures)} validation failure(s):")
        for failure in failures:
            print(f"  FAIL: {failure}")
        return 1

    print(f"All checks passed across {len(pages)} HTML pages, {link_checks} internal links, and {image_checks} images.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
