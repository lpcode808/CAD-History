#!/usr/bin/env python3
"""Automated Playwright and WCAG 2.1 AA contrast verification for CAD-History.

Starts an ephemeral local HTTP server on 127.0.0.1:0, checks key CSS token
contrast ratios, and exercises all three interactives at desktop (800x900)
and mobile (375x800, touch enabled) viewports.

Optional env var: CHROMIUM_EXECUTABLE=/path/to/chrome
"""

import http.server
import os
import pathlib
import re
import socketserver
import threading

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent


def hex_to_rgb(h: str):
    h = h.lstrip("#")
    return tuple(int(h[i : i + 2], 16) / 255.0 for i in (0, 2, 4))


def luminance(hex_color: str) -> float:
    def lin(c: float) -> float:
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4

    r, g, b = (lin(c) for c in hex_to_rgb(hex_color))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(c1: str, c2: str) -> float:
    l1, l2 = luminance(c1), luminance(c2)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def check_contrast_tokens():
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    tokens = {}
    for name, val in re.findall(r"(--[a-z0-9-]+)\s*:\s*(#[0-9a-fA-F]{6})", html):
        tokens[name] = val

    pairs = [
        ("--ink", "--paper", 4.5, "body text"),
        ("--accent", "--paper", 4.5, "accent text/links"),
        ("--accent-ink", "--accent-soft", 4.5, "play button text"),
        ("#7b7467", "#f3f0ea", 3.0, "SVG dial path and Bezier polygon strokes"),
    ]
    for fg, bg, minimum, label in pairs:
        fg_hex = fg if fg.startswith("#") else tokens[fg]
        bg_hex = bg if bg.startswith("#") else tokens[bg]
        ratio = contrast_ratio(fg_hex, bg_hex)
        assert ratio >= minimum, f"Contrast fail for {label} ({fg_hex} on {bg_hex}): {ratio:.2f} < {minimum}"
        print(f"PASS contrast {label}: {ratio:.2f}:1 (>= {minimum}:1)")


def run_browser_checks():
    class QuietHandler(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, directory=str(ROOT), **kwargs)

        def log_message(self, *args):
            pass

    httpd = socketserver.TCPServer(("127.0.0.1", 0), QuietHandler)
    port = httpd.server_address[1]
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()

    launch_kwargs = {}
    exe = os.environ.get("CHROMIUM_EXECUTABLE")
    if exe:
        launch_kwargs["executable_path"] = exe

    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(**launch_kwargs)
            for name, viewport, has_touch in [
                ("desktop", {"width": 800, "height": 900}, False),
                ("mobile", {"width": 375, "height": 800}, True),
            ]:
                ctx = browser.new_context(viewport=viewport, has_touch=has_touch)
                page = ctx.new_page()
                errors = []
                page.on("pageerror", lambda e: errors.append(f"pageerror: {e}"))
                page.on(
                    "console",
                    lambda m: errors.append(f"console: {m.text}")
                    if m.type == "error"
                    and "fonts.googleapis" not in ((m.location or {}).get("url") or "")
                    and "fonts.gstatic" not in ((m.location or {}).get("url") or "")
                    else None,
                )

                page.goto(f"http://127.0.0.1:{port}/", wait_until="domcontentloaded")
                page.wait_for_timeout(200)

                overflow = page.evaluate("document.documentElement.scrollWidth > window.innerWidth")
                assert not overflow, f"{name}: horizontal overflow detected"

                # Part 1: Zoom slider updates readout and caption
                zoom_before = page.locator("#zoomCaption").inner_text()
                page.locator("#zoomSlider").fill("6")
                page.locator("#zoomSlider").dispatch_event("input")
                assert page.locator("#zoomReadout").inner_text().startswith("6.0"), f"{name}: zoom readout did not update"
                assert page.locator("#zoomCaption").inner_text() != zoom_before, f"{name}: zoom caption did not update"

                # Part 2: Dial play button toggles aria-pressed; slider updates readout
                play_btn = page.locator("#dialPlayBtn")
                assert play_btn.get_attribute("aria-pressed") == "false"
                play_btn.click()
                assert play_btn.get_attribute("aria-pressed") == "true"
                play_btn.click()
                assert play_btn.get_attribute("aria-pressed") == "false"
                readout_before = page.locator("#dialReadout").inner_text()
                page.locator("#dialSlider").fill("0.5")
                page.locator("#dialSlider").dispatch_event("input")
                assert page.locator("#dialReadout").inner_text() != readout_before, f"{name}: dial readout did not update"

                # Part 3: Bezier keyboard nudge populates ghost curve and reveals global caption
                handle = page.locator("#bezierHandles .handle").nth(1)
                handle.focus()
                page.keyboard.press("Shift+ArrowDown")
                ghost_d = page.locator("#bezierGhost").get_attribute("d")
                live_d = page.locator("#bezierCurve").get_attribute("d")
                assert ghost_d and ghost_d.startswith("M") and ghost_d != live_d, f"{name}: ghost curve missing or unchanged"
                assert "global modification" in page.locator("#bezierGlobalCaption").inner_text()

                # Part 3: Raising count to 7 clears ghost and reveals oscillation caption
                page.locator("#bezierCount").fill("7")
                page.locator("#bezierCount").dispatch_event("input")
                assert page.locator("#bezierGhost").get_attribute("d") == "", f"{name}: ghost curve did not clear on count change"
                assert "wiggles" in page.locator("#bezierOscCaption").inner_text()

                box = page.locator("#bezierSvg").bounding_box()
                assert box and box["width"] > 200 and box["height"] > 130, f"{name}: #bezierSvg collapsed ({box})"

                assert not errors, f"{name}: errors found: {errors}"
                print(
                    f"PASS {name}: overflow=False, svg={int(box['width'])}x{int(box['height'])}, "
                    f"zoom+dial+ghost+global+osc ok, 0 errors"
                )
                ctx.close()
            browser.close()
    finally:
        httpd.shutdown()


if __name__ == "__main__":
    check_contrast_tokens()
    run_browser_checks()
