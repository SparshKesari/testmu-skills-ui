import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="4fd4ad01-a933-4c6d-9dd6-d15e87433cad",
    name="Web || sparshktestmuai || TC-64",
    tc_id="TC-64",
    network=os.getenv("NETWORK", "false").lower() == "true",
    default_action_timeout_ms=10000,
    default_navigation_timeout_ms=30000,
    kane_run_v4=True,
)

async def _resolve_ranked_locator(page, locators, description=""):
    """Return the first locator in *locators* that matches at least one element.

    Mirrors Selenium's ranked-selector iteration: tries each locator in the
    order supplied and stops at the first match, preserving selector rank
    priority rather than DOM order (which .or_().first would use).

    When no locator resolves:
      - description provided (V3 path): returns ``testmu.locator(page,
        description=description)`` — a VisionLocator that triggers the heal
        cascade when its action method is awaited.
      - description omitted (V4 path): raises ``TimeoutError``.
    """
    for _loc in locators:
        if await _loc.count() > 0:
            return _loc
    if description:
        import testmu
        return testmu.locator(page, description=description)
    raise TimeoutError("ranked locator resolution exhausted — no selector matched")


@testmu.test
async def test(page: Page):
    async with testmu.step('Navigate to https://testmu-skills-ui.vercel.app/', instruction_id='8bba2096-94a4-4a4f-925b-822eecb88e86'):
        await page.goto("https://testmu-skills-ui.vercel.app/")


if __name__ == "__main__":
    testmu.run(test)