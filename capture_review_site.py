"""Actual local browser renders; not screenshots of a deployed public site."""
import argparse
from pathlib import Path
from playwright.sync_api import sync_playwright
def capture(site,out):
    out.mkdir(parents=True,exist_ok=True)
    with sync_playwright() as p:
        browser=p.chromium.launch(headless=True)
        page=browser.new_page(viewport={"width":1440,"height":1000},device_scale_factor=1)
        for name in ("index","dashboard","privacy","terms"):
            page.goto((site/(name+".html")).resolve().as_uri())
            assert page.title().endswith("Metricon")
            assert page.locator("main").is_visible()
            assert page.get_by_role("link",name="Privacy",exact=True).is_visible()
            if name=="dashboard":
                assert "FICTIONAL DATA" in page.locator("main").inner_text()
                assert "+210" in page.locator("main").inner_text()
            page.screenshot(path=str(out/(name+"-local-draft.png")),full_page=True)
        browser.close()
if __name__=="__main__":
    a=argparse.ArgumentParser();a.add_argument("site",type=Path);a.add_argument("out",type=Path);p=a.parse_args();capture(p.site,p.out)
