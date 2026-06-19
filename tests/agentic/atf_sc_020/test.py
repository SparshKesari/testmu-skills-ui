import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="5539dcd5-d547-4960-839a-6146466690ea",
    name="Web || sparshktestmuai || TC-78",
    tc_id="TC-78",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"skills_count_text_after_clear": "45 skills", "selenium_skill_card_visible_after_clear": "true", "__cp_final": "true"},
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
    async with testmu.step('Navigate to https://testmu-skills-ui.vercel.app/', instruction_id='4fe34f60-6153-4a71-9eeb-70b3bae8ea7e'):
        await page.goto("https://testmu-skills-ui.vercel.app/")
    
    async with testmu.step('Clicking Scroll to skills list', instruction_id='bfc669bb-c577-4fd9-ba66-e32d2ec4c7b1'):
        _loc_1 = page.locator("internal:role=button[name=\"Scroll to skills list\"i]")
        
        await _loc_1.click()
    
    async with testmu.step('Typing Cypress into the Search skills input', instruction_id='bf4f0197-a745-4a54-80ec-cf890e6088d1'):
        element_0 = page.locator("internal:role=searchbox[name=\"Search skills...\"i]")
        
        await element_0.click()
        await element_0.fill("Cypress")
    
    async with testmu.step('PRIMARY: Clear (X) button inside the "Search skills..." input; role=button; text="×" | HINTS: inside the search field to the right of the word "Cypress"', instruction_id='1eef3ffd-1c91-48ea-90b6-e72d14d0d7f1'):
        coords = await testmu.get_vision_coordinates(page, 'PRIMARY: Clear (X) button inside the "Search skills..." input; role=button; text="×" | HINTS: inside the search field to the right of the word "Cypress"', "click", 564, 471)
        await page.mouse.click(coords['x'], coords['y'])
        
    
    async with testmu.step('PRIMARY: Clear (X) icon inside Search skills input; role=button; text="×" | HINTS: inside the search field at the right end next to the text "Cypress"', instruction_id='ecd4cded-1cfc-4904-8509-7b69396000f7'):
        coords = await testmu.get_vision_coordinates(page, 'PRIMARY: Clear (X) icon inside Search skills input; role=button; text="×" | HINTS: inside the search field at the right end next to the text "Cypress"', "click", 566, 472)
        await page.mouse.click(coords['x'], coords['y'])
        
    
    async with testmu.step('PRIMARY: the exact skills count text displayed under the "Search skills..." search box in the /SKILLS section (include the number and the word "skills", e.g., "45 skills")', instruction_id='82945c0d-6a6b-43b8-87db-f07b71e70a0a'):
        set_var('skills_count_text_after_clear', await testmu.vision_query(page, "PRIMARY: the exact skills count text displayed under the \"Search skills...\" search box in the /SKILLS section (include the number and the word \"skills\", e.g., \"45 skills\")", ""))
    
    async with testmu.step('Typing Cypress in the Search skills field', instruction_id='2ba1eca7-f175-4ccf-9c65-e7741ac263fd'):
        element_1 = page.locator("internal:role=searchbox[name=\"Search skills...\"i]")
        
        await element_1.click()
        await element_1.fill("Cypress")
    
    async with testmu.step('PRIMARY: Clear (X) icon inside the "Search skills..." input; role=button; text="×" | HINTS: inside the search field to the right of the word "Cypress"', instruction_id='9403ba81-554f-464e-82f4-9c542fe88a68'):
        coords = await testmu.get_vision_coordinates(page, 'PRIMARY: Clear (X) icon inside the "Search skills..." input; role=button; text="×" | HINTS: inside the search field to the right of the word "Cypress"', "click", 566, 470)
        await page.mouse.click(coords['x'], coords['y'])
        
    
    async with testmu.step('PRIMARY: Is the "Selenium Skill" card visible on the page? Answer true or false only. | HINTS: under the "45 skills" text in the /SKILLS section, top-left card in the grid.', instruction_id='bbcc038b-d075-491b-a981-171147487346'):
        set_var('selenium_skill_card_visible_after_clear', await testmu.vision_query(page, "PRIMARY: Is the \"Selenium Skill\" card visible on the page? Answer true or false only. | HINTS: under the \"45 skills\" text in the /SKILLS section, top-left card in the grid.", ""))
    
    async with testmu.step('Assertion check', instruction_id='0b2e251c-f6b3-4e2e-98d1-279be168f211'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Skills count displayed for the full catalog', 'passed': True, 'operator': 'equals', 'transforms': ['strip'], 'expected': '45 skills', 'extracted_value': '{{skills_count_text_after_clear}}', 'store_key': 'skills_count_text_after_clear', 'variable_refs': {'{{skills_count_text_after_clear}}': '45 skills'}}, {'description': '"Selenium Skill" card is visible again', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{selenium_skill_card_visible_after_clear}}', 'store_key': 'selenium_skill_card_visible_after_clear', 'variable_refs': {'{{selenium_skill_card_visible_after_clear}}': 'true'}}], 'sub_checks': [{'description': 'Skills count displayed for the full catalog', 'store_key': 'skills_count_text_after_clear', 'expected_value': '45 skills', 'extracted_value': '{{skills_count_text_after_clear}}', 'operator': 'equals', 'transforms': ['strip']}, {'description': '"Selenium Skill" card is visible again', 'store_key': 'selenium_skill_card_visible_after_clear', 'expected_value': 'true', 'extracted_value': '{{selenium_skill_card_visible_after_clear}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': 'Verify the full catalog returns, showing the "45 skills" count and the "Selenium Skill" card again.'})
    
    async with testmu.step('PRIMARY: the “Selenium Skill” card is visible in the skills catalog | HINTS: skills grid/list below the “Search skills…” field Always answer true/false, nothing else.', instruction_id='19693d38-f57c-42ce-9f96-25f7e8f56188'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: the \u201cSelenium Skill\u201d card is visible in the skills catalog | HINTS: skills grid/list below the \u201cSearch skills\u2026\u201d field Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='93059292-360d-41ad-8514-3c3d9abba7d6'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': 'Type "Cypress" into the "Search skills..." input, then clear the input entirely. Verify the full catalog returns, showing the "45 skills" count and the "Selenium Skill" card again. Do not browse elsewhere.'})


if __name__ == "__main__":
    testmu.run(test)