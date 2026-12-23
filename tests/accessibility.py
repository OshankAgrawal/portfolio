"""Run with the local preview and axe-core installed in .local/qa."""

from pathlib import Path

from playwright.sync_api import sync_playwright

axe = Path(".local/qa/node_modules/axe-core/axe.min.js").read_text("utf-8")
css = Path("app/static/site.css").read_text("utf-8")
routes = [
    "/",
    "/about",
    "/experience",
    "/contact",
    "/skills",
    "/resume",
    "/education",
    "/learning",
    "/certifications",
    "/projects",
    "/missing",
]
issues: set[tuple[str, str, str]] = set()
with sync_playwright() as pw:
    browser = pw.chromium.launch(channel="chrome")
    page = browser.new_page(base_url="http://127.0.0.1:8000", reduced_motion="reduce")
    page.goto("/projects")
    routes += page.locator(".project-card").evaluate_all(
        "cards => cards.map(c => c.pathname)"
    )
    for width in [1366, 375]:
        if width == 375:
            page.route(
                "**/site.css",
                lambda route: route.fulfill(
                    content_type="text/css",
                    body=css.replace(
                        "@supports (backdrop-filter:",
                        "@supports (unsupported-backdrop:",
                    ),
                ),
            )
        page.set_viewport_size({"width": width, "height": 850})
        for path in routes:
            page.goto(path)
            page.evaluate(axe)
            result = page.evaluate("""async () => {
                const audit = await axe.run(document, {
                    runOnly: {type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa']}
                });
                return audit.violations.map(v => [v.id, v.nodes[0].target, v.nodes[0].failureSummary]);
            }""")
            for rule, target, hint in result:
                issues.add((path, rule, str(target), hint))
            if path == "/projects":
                panel = page.locator(".project-card").first
                blur = panel.evaluate("e => getComputedStyle(e).backdropFilter")
                assert (blur == "none") == (width == 375)
                if width == 375:
                    assert (
                        panel.evaluate("e => getComputedStyle(e).backgroundColor")
                        == "rgb(255, 255, 255)"
                    )
                    page.screenshot(path=".local/fallback.png")
        print(width, len(routes), len(issues), flush=True)
    browser.close()
for issue in issues:
    print(issue)
assert not issues
