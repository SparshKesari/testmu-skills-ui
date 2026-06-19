import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="11526518-3d94-4468-aac9-3ae57804f799",
    name="Web || sparshktestmuai || TC-79",
    tc_id="TC-79",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"header_hot_badge_next_to_selenium_skill": "true", "__cp_final": "true"},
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
    async with testmu.step('Navigate to https://testmu-skills-ui.vercel.app/skills/selenium-skill', instruction_id='167c9c49-17bd-406a-a8d7-991258183a29'):
        await page.goto("https://testmu-skills-ui.vercel.app/skills/selenium-skill")
    
    async with testmu.step('PRIMARY: Whether a badge with the text "Hot" is visible next to the "Selenium Skill" title in the page header area; return only true or false | HINTS: look at the header section near the large "Selenium Skill" heading', instruction_id='2cd63e30-dc89-494d-8a44-1d9221cae41b'):
        set_var('header_hot_badge_next_to_selenium_skill', await testmu.vision_query(page, "PRIMARY: Whether a badge with the text \"Hot\" is visible next to the \"Selenium Skill\" title in the page header area; return only true or false | HINTS: look at the header section near the large \"Selenium Skill\" heading", ""))
    
    async with testmu.step('Assertion check', instruction_id='88bdeed6-570c-4005-81ff-f0814e2aaf52'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Page header displays a badge with text Hot positioned next to the Selenium Skill title', 'passed': True, 'operator': 'equals', 'transforms': ['strip', 'lowercase'], 'expected': 'true', 'extracted_value': '{{header_hot_badge_next_to_selenium_skill}}', 'store_key': 'header_hot_badge_next_to_selenium_skill', 'variable_refs': {'{{header_hot_badge_next_to_selenium_skill}}': 'true'}}], 'sub_checks': [{'description': 'Page header displays a badge with text Hot positioned next to the Selenium Skill title', 'store_key': 'header_hot_badge_next_to_selenium_skill', 'expected_value': 'true', 'extracted_value': '{{header_hot_badge_next_to_selenium_skill}}', 'operator': 'equals', 'transforms': ['strip', 'lowercase']}], 'composite_operator': 'and', 'claim': 'Verify the page header shows a badge with text Hot next to the Selenium Skill title.'})
    
    async with testmu.step('PRIMARY: a "Hot" badge is visible next to the "Selenium Skill" page title | HINTS: page header near the top-left Always answer true/false, nothing else.', instruction_id='62f8ba6d-fa7e-4085-a12b-a30cb5fe0a13'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: a \"Hot\" badge is visible next to the \"Selenium Skill\" page title | HINTS: page header near the top-left Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='21687000-ac66-4c1b-8c44-bc2b50b72e9c'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': 'Verify the page header shows a badge with text "Hot" next to the "Selenium Skill" title. Do not browse elsewhere.'})


if __name__ == "__main__":
    testmu.run(test)