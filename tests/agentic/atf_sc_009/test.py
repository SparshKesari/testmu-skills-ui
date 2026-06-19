import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="8c05d1cb-665c-4a01-ac8f-bec9f85bad84",
    name="Web || sparshktestmuai || TC-39",
    tc_id="TC-39",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"skills_listing_area_visible": "true", "skills_count_45_visible": "45 skills", "selenium_skill_card_visible": "Selenium Skill", "__cp_final": "true"},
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
    async with testmu.step('Navigate to https://testmu-skills-ui.vercel.app/', instruction_id='9cb37aee-bbd1-4769-aff9-a9bd187a8457'):
        await page.goto("https://testmu-skills-ui.vercel.app/")
    
    async with testmu.step('Clicking the Browse skills button', instruction_id='4a9d37d8-ff2e-499c-9084-b79765dd9295'):
        _loc_1 = page.locator("internal:role=button[name=\"Scroll to skills list\"i]")
        
        await _loc_1.click()
    
    async with testmu.step('PRIMARY: whether the Skills listing area is visible/present (the section under the “/ SKILLS” heading with the grid of skill cards); answer true or false', instruction_id='3815c457-085e-433b-9d62-6495b01a06c4'):
        set_var('skills_listing_area_visible', await testmu.vision_query(page, "PRIMARY: whether the Skills listing area is visible/present (the section under the \u201c/ SKILLS\u201d heading with the grid of skill cards); answer true or false", ""))
    
    async with testmu.step('PRIMARY: the text showing the skills count (should include "45 skills"); role=text | HINTS: in the Skills section under the search bar, left side above the skill cards', instruction_id='2edf6cad-e3b2-4d36-beb2-dec409c76d91'):
        set_var('skills_count_45_visible', await testmu.vision_query(page, "PRIMARY: the text showing the skills count (should include \"45 skills\"); role=text | HINTS: in the Skills section under the search bar, left side above the skill cards", ""))
    
    async with testmu.step('PRIMARY: the visible title text of the skill card labeled "Selenium Skill" (confirm the Selenium card is present) | HINTS: in the Skills section grid, top-left card under the "45 skills" count', instruction_id='97005bde-a3aa-44b3-96be-d27b19c35339'):
        set_var('selenium_skill_card_visible', await testmu.vision_query(page, "PRIMARY: the visible title text of the skill card labeled \"Selenium Skill\" (confirm the Selenium card is present) | HINTS: in the Skills section grid, top-left card under the \"45 skills\" count", ""))
    
    async with testmu.step('Assertion check', instruction_id='52deaa28-b21c-42b4-a7b5-3961e32f74f6'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Skills listing area is visible', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{skills_listing_area_visible}}', 'store_key': 'skills_listing_area_visible', 'variable_refs': {'{{skills_listing_area_visible}}': 'true'}}, {'description': '"45 skills" count is shown in the skills listing area', 'passed': True, 'operator': 'contains', 'transforms': ['strip'], 'expected': '45 skills', 'extracted_value': '{{skills_count_45_visible}}', 'store_key': 'skills_count_45_visible', 'variable_refs': {'{{skills_count_45_visible}}': '45 skills'}}, {'description': '"Selenium Skill" card is shown in the skills listing area', 'passed': True, 'operator': 'contains', 'transforms': ['strip'], 'expected': 'Selenium Skill', 'extracted_value': '{{selenium_skill_card_visible}}', 'store_key': 'selenium_skill_card_visible', 'variable_refs': {'{{selenium_skill_card_visible}}': 'Selenium Skill'}}], 'sub_checks': [{'description': 'Skills listing area is visible', 'store_key': 'skills_listing_area_visible', 'expected_value': 'true', 'extracted_value': '{{skills_listing_area_visible}}', 'operator': 'equals', 'transforms': []}, {'description': '"45 skills" count is shown in the skills listing area', 'store_key': 'skills_count_45_visible', 'expected_value': '45 skills', 'extracted_value': '{{skills_count_45_visible}}', 'operator': 'contains', 'transforms': ['strip']}, {'description': '"Selenium Skill" card is shown in the skills listing area', 'store_key': 'selenium_skill_card_visible', 'expected_value': 'Selenium Skill', 'extracted_value': '{{selenium_skill_card_visible}}', 'operator': 'contains', 'transforms': ['strip']}], 'composite_operator': 'and', 'claim': 'Verify the skills listing area is visible, showing the "45 skills" count and the "Selenium Skill" card.'})
    
    async with testmu.step('PRIMARY: a “Selenium Skill” listing card is visible | HINTS: skills grid/list area Always answer true/false, nothing else.', instruction_id='611ccdd5-4288-4376-896e-b86d678df271'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: a \u201cSelenium Skill\u201d listing card is visible | HINTS: skills grid/list area Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='6d2fc086-e048-4241-8ecf-5148a74376df'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': 'Click the "Browse skills" button. Verify the skills listing area is visible, showing the "45 skills" count and the "Selenium Skill" card. Do not browse elsewhere.'})


if __name__ == "__main__":
    testmu.run(test)