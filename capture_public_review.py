"""Capture actual public browser windows and printable evidence without API calls."""
from pathlib import Path
import argparse
import struct
import subprocess
from playwright.sync_api import sync_playwright

BASE = "https://sguzman.github.io/metricon/"

def verify(page, name):
    response = page.goto(BASE + name + ".html", wait_until="networkidle")
    assert response and response.ok and page.url.startswith(BASE), name
    assert page.title().endswith("Metricon")
    assert page.get_by_role("link", name="Privacy", exact=True).is_visible()
    if name == "index":
        logo = page.locator('img[alt="Developed with YouTube"]')
        assert logo.is_visible() and logo.evaluate("(el) => el.complete && el.naturalWidth > 0")
    if name == "privacy":
        assert "Google Privacy Policy" in page.locator("main").inner_text()
        assert "guzmansalv@gmail.com" in page.locator("main").inner_text()
    if name == "dashboard":
        assert "FICTIONAL DATA" in page.locator("main").inner_text()
        assert "+210" in page.locator("main").inner_text()

def main(out):
    out.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, args=[
            "--start-maximized", "--window-position=0,0", "--window-size=1440,1150",
            "--no-first-run", "--no-default-browser-check"])
        page = browser.new_page(no_viewport=True)
        for name in ("index", "dashboard", "privacy", "terms"):
            verify(page, name)
            page.bring_to_front()
            page.evaluate("window.scrollTo(0,0)")
            page.wait_for_timeout(500)
            # Actual desktop pixels, including Chromium's own address bar.
            path = out / (name + ".png")
            subprocess.run(["import", "-window", "root", str(path)], check=True)
            with path.open("rb") as png:
                header = png.read(24)
            w, h = struct.unpack(">II", header[16:24])
            assert w >= 1280 and h >= 720 and path.stat().st_size < 10_000_000
        browser.close()
        browser = p.chromium.launch()
        page = browser.new_page()
        verify(page, "terms")
        page.pdf(path=str(out / "terms.pdf"), format="A4", print_background=True)
        browser.close()
    subprocess.run(["dot", "-Tpdf", "docs/audit-architecture.dot", "-o", str(out / "architecture.pdf")], check=True)
    subprocess.run(["dot", "-Tpdf", "docs/audit-user-flow.dot", "-o", str(out / "user-flow.pdf")], check=True)
    for path in out.iterdir():
        assert path.stat().st_size < 10_000_000, path.name
    (out / "README.txt").write_text(
        "Public review evidence from actual Chromium browser windows at " + BASE +
        "\nFictional data only; no live API calls or production deployment.\n"
        "Architecture/user-flow diagrams explicitly separate implemented demo from gated future integration.\n"
        "Upload index.png, privacy.png, terms.pdf, dashboard.png, architecture.pdf, user-flow.pdf individually.\n"
        "Visual inspection of the browser chrome and image contents is required before use.\n"
    )

if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("output", type=Path)
    main(a.parse_args().output)
