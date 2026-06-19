import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="16377b48-7a6f-49d9-8c26-ef4c4fe50b1e",
    name="Web || sparshktestmuai || TC-30",
    tc_id="TC-30",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"playwright_skill_card_visible": "true", "selenium_skill_card_visible": "false", "__cp_final": "true"},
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
    async with testmu.step('Navigate to https://testmu-skills-ui.vercel.app/', instruction_id='3efa503c-fa3e-4cb4-b7c4-41f2ea36aee1'):
        await page.goto("https://testmu-skills-ui.vercel.app/")
    
    async with testmu.step('Scrolling to the skills list section', instruction_id='5c9e1ce9-be42-4d5c-9ac6-92023577be47'):
        _loc_1 = page.locator("internal:role=button[name=\"Scroll to skills list\"i]")
        
        await _loc_1.click()
    
    async with testmu.step('Typing Playwright in the Search skills field', instruction_id='e45d6d53-f0e7-499f-bad8-7db38214efe0'):
        element_0 = page.locator("internal:role=searchbox[name=\"Search skills...\"i]")
        
        await element_0.click()
        await element_0.fill("Playwright")
    
    async with testmu.step('PRIMARY: Is a card with heading "Playwright Skill" visible in the skills grid? Answer true or false. | HINTS: look at the skill cards under the "Search skills..." field.', instruction_id='88704864-e9c2-4b85-87bc-4556bcd2899a'):
        set_var('playwright_skill_card_visible', await testmu.vision_query(page, "PRIMARY: Is a card with heading \"Playwright Skill\" visible in the skills grid? Answer true or false. | HINTS: look at the skill cards under the \"Search skills...\" field.", ""))
    
    async with testmu.step('PRIMARY: Is a card with heading "Selenium Skill" visible anywhere in the skills grid under the "Search skills..." input (value "Playwright")? Answer true or false. | HINTS: check the visible skill cards (e.g., "Playwright Skill", "Protractor Skill", "SmartUI Skill") and confirm whether "Selenium Skill" appears.', instruction_id='b50bb7a8-0913-44cc-b6a9-56e04acfbe4e'):
        set_var('selenium_skill_card_visible', await testmu.vision_query(page, "PRIMARY: Is a card with heading \"Selenium Skill\" visible anywhere in the skills grid under the \"Search skills...\" input (value \"Playwright\")? Answer true or false. | HINTS: check the visible skill cards (e.g., \"Playwright Skill\", \"Protractor Skill\", \"SmartUI Skill\") and confirm whether \"Selenium Skill\" appears.", ""))
    
    async with testmu.step('Assertion check', instruction_id='4dd72839-7d96-4ba8-abb3-3446cc409b0b'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Card with heading Playwright Skill is visible in the skills grid', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{playwright_skill_card_visible}}', 'store_key': 'playwright_skill_card_visible', 'variable_refs': {'{{playwright_skill_card_visible}}': 'true'}}, {'description': 'Selenium Skill card is visible in the skills grid', 'passed': True, 'operator': 'equals', 'transforms': ['strip', 'lowercase'], 'expected': 'false', 'extracted_value': '{{selenium_skill_card_visible}}', 'store_key': 'selenium_skill_card_visible', 'variable_refs': {'{{selenium_skill_card_visible}}': 'false'}}], 'sub_checks': [{'description': 'Card with heading Playwright Skill is visible in the skills grid', 'store_key': 'playwright_skill_card_visible', 'expected_value': 'true', 'extracted_value': '{{playwright_skill_card_visible}}', 'operator': 'equals', 'transforms': []}, {'description': 'Selenium Skill card is visible in the skills grid', 'store_key': 'selenium_skill_card_visible', 'expected_value': 'false', 'extracted_value': '{{selenium_skill_card_visible}}', 'operator': 'equals', 'transforms': ['strip', 'lowercase']}], 'composite_operator': 'and', 'claim': 'Verify the skills grid updates so that a card with heading "Playwright Skill" is visible and the "Selenium Skill" card is no longer visible.'})
    
    async with testmu.step('Navigate back', instruction_id='2911c9eb-0aaa-4630-b76e-06b79da72b57'):
        await page.go_back()
    
    async with testmu.step('Typing Playwright in the Search skills field', instruction_id='dc7ccebc-7cb1-462f-abed-a65735cc5507'):
        element_1 = page.locator("internal:role=searchbox[name=\"Search skills...\"i]")
        
        await element_1.click()
        await element_1.fill("Playwright")
    
    async with testmu.step('PRIMARY: a skill card titled "Playwright Skill" is visible | HINTS: skills results grid below the "Search skills..." field Always answer true/false, nothing else.', instruction_id='7015b97e-0565-4c6c-8cab-4393bedce1df'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: a skill card titled \"Playwright Skill\" is visible | HINTS: skills results grid below the \"Search skills...\" field Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='2d26b3cc-baaf-41b1-972f-1681888877f6'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': ['strip'], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': ['strip']}], 'composite_operator': 'and', 'claim': 'Type "Playwright" into the "Search skills..." input. Verify the skills grid updates so that a card with heading "Playwright Skill" is visible and the "Selenium Skill" card is no longer visible. Do not browse elsewhere.'})


if __name__ == "__main__":
    testmu.run(test)