import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="d66d2724-e526-466d-9913-f7ac39d7a881",
    name="Web || sparshktestmuai || TC-35",
    tc_id="TC-35",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"no_skill_cards_displayed_after_zzzznotaskill": "true", "__cp_final": "true"},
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
    async with testmu.step('Navigate to https://testmu-skills-ui.vercel.app/', instruction_id='21d7235a-eeed-423f-b9a0-cf9c3751ca73'):
        await page.goto("https://testmu-skills-ui.vercel.app/")
    
    async with testmu.step('Clicking Scroll to skills list', instruction_id='f9cdf4fb-93fa-42ce-b6a9-7f8adc2236c5'):
        _loc_1 = page.locator("internal:role=button[name=\"Scroll to skills list\"i]")
        
        await _loc_1.click()
    
    async with testmu.step('Typing zzzznotaskill in the Search skills field', instruction_id='a3fac335-f01d-4780-b4e2-da0f0d5c90ee'):
        element_0 = page.locator("internal:role=searchbox[name=\"Search skills...\"i]")
        
        await element_0.click()
        await element_0.fill("zzzznotaskill")
    
    async with testmu.step('PRIMARY: Are there zero skill cards displayed in the skills results after the search term "zzzznotaskill" is entered? Return true if no skill cards (e.g., "Selenium Skill", "Playwright Skill") are visible anywhere in the skills results area; otherwise return false. | HINTS: below the "/ SKILLS" heading and the search input that shows "zzzznotaskill"', instruction_id='56f2588a-6755-4ad0-9e0c-cf55626e0f12'):
        set_var('no_skill_cards_displayed_after_zzzznotaskill', await testmu.vision_query(page, "PRIMARY: Are there zero skill cards displayed in the skills results after the search term \"zzzznotaskill\" is entered? Return true if no skill cards (e.g., \"Selenium Skill\", \"Playwright Skill\") are visible anywhere in the skills results area; otherwise return false. | HINTS: below the \"/ SKILLS\" heading and the search input that shows \"zzzznotaskill\"", ""))
    
    async with testmu.step('Assertion check', instruction_id='338fead5-247a-42a6-8189-2f9d91d539a7'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'No skill cards are displayed in the results after searching for zzzznotaskill', 'passed': True, 'operator': 'equals', 'transforms': ['strip', 'lowercase'], 'expected': 'true', 'extracted_value': '{{no_skill_cards_displayed_after_zzzznotaskill}}', 'store_key': 'no_skill_cards_displayed_after_zzzznotaskill', 'variable_refs': {'{{no_skill_cards_displayed_after_zzzznotaskill}}': 'true'}}], 'sub_checks': [{'description': 'No skill cards are displayed in the results after searching for zzzznotaskill', 'store_key': 'no_skill_cards_displayed_after_zzzznotaskill', 'expected_value': 'true', 'extracted_value': '{{no_skill_cards_displayed_after_zzzznotaskill}}', 'operator': 'equals', 'transforms': ['strip', 'lowercase']}], 'composite_operator': 'and', 'claim': 'Verify that no skill cards (e.g. "Selenium Skill", "Playwright Skill") are displayed.'})
    
    async with testmu.step('PRIMARY: the skills results area shows an empty state (e.g., "0 skills") | HINTS: below the Search skills input Always answer true/false, nothing else.', instruction_id='d16a379f-83b0-49e3-b5da-4c463593ea06'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: the skills results area shows an empty state (e.g., \"0 skills\") | HINTS: below the Search skills input Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='9863c2f1-8440-44a4-9cc4-dad0c45af011'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': 'Type "zzzznotaskill" into the input with placeholder "Search skills..."'})


if __name__ == "__main__":
    testmu.run(test)