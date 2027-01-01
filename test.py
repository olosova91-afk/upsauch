import os
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv("CHROME"))
    page = browser.new_page()
    page.goto(Path(__file__).with_name("index.html").resolve().as_uri())
    page.click("#demo")
    def check(field, expected):
        assert page.inner_text("#"+field).replace("\xa0"," ") == expected
    check("credits","280")
    check("total","3 500 ₽")
    check("price","4 550 ₽")
    check("profit","1 500 ₽")
    for width in [320,390,768,1280]:
        page.set_viewport_size({"width":width,"height":800})
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    page.fill("#sale","0")
    check("profit","-3 500 ₽")
    page.fill("#sale","")
    check("profit","1 050 ₽")
    page.reload()
    check("total","3 500 ₽")
    page.click("#copy")
    assert "3" in page.input_value("textarea")
    for bad in ["-3","1,5","abc"]:
        page.fill("#count",bad)
        assert page.is_disabled("#copy")
    page.click("#clear")
    check("total","—")
    browser.close()
    print("OK")
