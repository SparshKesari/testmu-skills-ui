import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="984e1d01-33ad-4af6-990f-08b83d0d253a",
    name="Web || sparshktestmuai || TC-48",
    tc_id="TC-48",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"title_contains_agent_skills_for_all": "Agent Skills for All by TestMu AI"},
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
    async with testmu.step('Navigate to https://testmu-skills-ui.vercel.app/', instruction_id='d18d0f5e-4883-414d-9cba-23cef45f0f59'):
        await page.goto("https://testmu-skills-ui.vercel.app/")
    
    async with testmu.step('Extracting the browser tab/page title text (document.title)', instruction_id='f9ed8274-00c9-4727-8584-67e1b804dbd0'):
        set_var('title_contains_agent_skills_for_all', await page.title())
    
    async with testmu.step('Assertion check', instruction_id='930b6aa4-6308-4ae4-af43-c491db970a86'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Browser document title contains Agent Skills for All', 'passed': True, 'operator': 'contains', 'transforms': ['strip'], 'expected': 'Agent Skills for All', 'extracted_value': '{{title_contains_agent_skills_for_all}}', 'store_key': 'title_contains_agent_skills_for_all', 'variable_refs': {'{{title_contains_agent_skills_for_all}}': 'Agent Skills for All by TestMu AI'}}], 'sub_checks': [{'description': 'Browser document title contains Agent Skills for All', 'store_key': 'title_contains_agent_skills_for_all', 'expected_value': 'Agent Skills for All', 'extracted_value': '{{title_contains_agent_skills_for_all}}', 'operator': 'contains', 'transforms': ['strip']}], 'composite_operator': 'and', 'claim': 'Verify the browser document title contains "Agent Skills for All".'})


if __name__ == "__main__":
    testmu.run(test)