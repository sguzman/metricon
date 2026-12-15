"""Capture deployed review pages; never simulate the public URL."""
from pathlib import Path
import argparse
from playwright.sync_api import sync_playwright
BASE="https://sguzman.github.io/metricon/"
def main(out):
    out.mkdir(parents=True,exist_ok=True)
    with sync_playwright() as p:
        browser=p.chromium.launch()
        page=browser.new_page(viewport={"width":1440,"height":1000},device_scale_factor=1)
        for name in ("index","dashboard","privacy","terms"):
            response=page.goto(BASE+name+".html",wait_until="networkidle")
            assert response and response.ok, name
            assert page.url.startswith(BASE)
            assert page.title().endswith("Metricon")
            assert page.get_by_role("link",name="Privacy",exact=True).is_visible()
            if name=="privacy":
                assert "guzmansalv@gmail.com" in page.locator("main").inner_text()
                assert "Google Privacy Policy" in page.locator("main").inner_text()
                assert "DRAFT / OWNER REVIEW REQUIRED" not in page.locator("main").inner_text()
            if name=="dashboard":
                assert "FICTIONAL DATA" in page.locator("main").inner_text()
                assert "+210" in page.locator("main").inner_text()
            page.screenshot(path=str(out/(name+".png")),full_page=True)
            if name=="terms":
                page.pdf(path=str(out/"terms.pdf"),format="A4",print_background=True)
        browser.close()
    (out/"README.txt").write_text("Actual Chromium content screenshots of "+BASE+"; fictional review prototype only. Browser chrome/address bar is not captured by Playwright. Terms PDF is printed from deployed page. No live API operation demonstrated.\n")
if __name__=="__main__":
    a=argparse.ArgumentParser();a.add_argument("output",type=Path);main(a.parse_args().output)
