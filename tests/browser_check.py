"""Run against the local preview with Chrome installed."""

from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    browser = pw.chromium.launch(channel="chrome", headless=True)
    page = browser.new_page(reduced_motion="reduce", base_url="http://127.0.0.1:8000")
    errors = []
    page.on("pageerror", lambda exc: errors.append(str(exc)))
    for width in (1440, 1366, 1024, 910, 768, 680, 390, 320, 1920):
        page.set_viewport_size({"width": width, "height": 920})
        for route in (
            "/",
            "/projects",
            "/projects/lexient",
            "/contact",
            "/experience",
            "/resume",
            "/skills",
            "/education",
            "/certifications",
            "/learning",
            "/about",
        ):
            page.goto(route)
            assert page.evaluate(
                "document.documentElement.scrollWidth <= innerWidth"
            ), (width, route)
            if route == "/":
                assert page.locator(".motion").is_hidden()
                if width in (1440, 390):
                    page.wait_for_timeout(150)
                    page.screenshot(path=f".local/home{width}.png")
                if width <= 900:
                    page.locator(".toggle").focus()
                    page.keyboard.press("Enter")
                    assert page.locator("nav").is_visible()
                    page.keyboard.press("Tab")
                    assert page.locator("nav a").first.evaluate(
                        "e=>document.activeElement===e"
                    )
                    page.keyboard.press("Escape")
                    assert page.locator("nav").is_hidden()
        print(width, flush=True)
    page.emulate_media(reduced_motion="no-preference")
    page.goto("/")
    page.get_by_label("Pause animation").click()
    page.get_by_label("Play animation").click()
    page.goto("/contact?subject=Resume%20request")
    assert page.locator("[name=subject]").input_value() == "Resume request"
    page.get_by_label("Name", exact=True).fill("   ")
    page.get_by_label("Email", exact=True).fill("qa@example.com")
    page.get_by_label("Message", exact=True).fill("Portfolio browser test")
    page.get_by_role("button", name="Send message").click()
    page.get_by_text("Please check the submitted fields.").wait_for(timeout=4000)
    assert not errors, errors
    browser.close()
