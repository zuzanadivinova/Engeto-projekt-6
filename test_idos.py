import pytest

# Parametrizovaná fixture, která spustí browser podle parametru ("chromium" nebo "firefox")
@pytest.fixture(params=["chromium", "firefox"])
def page_browser_type(request, playwright):
    browser = playwright[request.param].launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    yield page
    browser.close()

# Test: cookie banner – kliknutí a ověření, že zmizel
def test_cookie_banner(page_browser_type):
    page = page_browser_type
    page.goto("https://idos.cz/vlakyautobusymhdvse/spojeni/")

    page.wait_for_selector("button:has-text('Souhlasím')", timeout=5000)
    page.click("button:has-text('Souhlasím')")

    cookie_banner = page.locator("#didomi-notice")  
    cookie_banner.wait_for(state="hidden", timeout=5000)
    assert not cookie_banner.is_visible(), "Cookie banner stále viditelný po kliknutí"

# Test: kontrola, že menu obsahuje všechny položky
@pytest.mark.parametrize("url", ["https://idos.cz/vlakyautobusymhdvse/spojeni/"])
def test_menu_all_items(page_browser_type, url):
    page = page_browser_type
    page.goto(url)

    menu_button = "#header .menu"
    assert page.locator(menu_button).is_visible()
    page.click(menu_button)

    menu_items_text = [
        "Jízdenky",
        "Zákaznická podpora",
        "Smluvní podmínky",
        "Nápověda",
        "Vymazat uložené údaje",
        "O aplikaci",
        "Deutsch",
        "English"
    ]
    
    for text in menu_items_text:
        locator = page.locator(f'a:has-text("{text}")')
        assert locator.is_visible(), f"Položka menu '{text}' není viditelná"

# Test: vyhledání spojení mezi městy
@pytest.mark.parametrize("from_city,to_city", [
    ("Brno", "Praha"),
    ("Ostrava", "Brno"),
])
def test_find_connection(page_browser_type, from_city, to_city):
    page = page_browser_type
    page.goto("https://idos.cz/vlakyautobusymhdvse/spojeni/")

    page.fill("#From", from_city)
    page.press("#From", "Enter")  
    page.fill("#To", to_city)
    page.press("#To", "Enter")    

    page.click("#connection-filter > div.submit > button")

    page.wait_for_selector(".connection")

    assert page.locator(".connection").count() > 0, f"Žádné spojení pro {from_city} → {to_city}"

















