import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="863a03b9-6ed5-4416-8169-fd7f07c60d93",
    name="Web || sparshktestmuai || TC-47",
    tc_id="TC-47",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"hot_badge_visible_on_each_skill_card": "true", "__cp_final": "true"},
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
    async with testmu.step('Navigate to https://testmu-skills-ui.vercel.app/', instruction_id='8fd2aa67-7a45-4650-a696-e98c79c3ec5d'):
        await page.goto("https://testmu-skills-ui.vercel.app/")
    
    async with testmu.step('Clicking the Scroll to skills list button', instruction_id='d71e1861-38aa-4edd-83e6-b9cd1f2781dd'):
        _loc_1 = page.locator("internal:role=button[name=\"Scroll to skills list\"i]")
        
        await _loc_1.click()
    
    async with testmu.step('Pausing briefly on the skills list section', instruction_id='c8053e20-2971-43cf-ae77-fc8b2eb7fcc6'):
        await page.wait_for_timeout(500)
    
    async with testmu.step('PRIMARY: Determine whether ALL THREE specific cards — "Selenium Skill", "Playwright Skill", and "Appium Skill" — each display a visible badge with the text "Hot" on the card (next to the card title). Return only true or false. | HINTS: look at the first few skill cards in the grid near the top of the page.', instruction_id='6fa4ba5c-f9b5-4de0-93a3-f1595430066d'):
        set_var('hot_badge_visible_on_each_skill_card', await testmu.vision_query(page, "PRIMARY: Determine whether ALL THREE specific cards \u2014 \"Selenium Skill\", \"Playwright Skill\", and \"Appium Skill\" \u2014 each display a visible badge with the text \"Hot\" on the card (next to the card title). Return only true or false. | HINTS: look at the first few skill cards in the grid near the top of the page.", ""))
    
    async with testmu.step('Assertion check', instruction_id='9e53d233-b748-4156-b126-8069634b5a64'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Selenium Skill, Playwright Skill, and Appium Skill cards each display a Hot badge', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{hot_badge_visible_on_each_skill_card}}', 'store_key': 'hot_badge_visible_on_each_skill_card', 'variable_refs': {'{{hot_badge_visible_on_each_skill_card}}': 'true'}}], 'sub_checks': [{'description': 'Selenium Skill, Playwright Skill, and Appium Skill cards each display a Hot badge', 'store_key': 'hot_badge_visible_on_each_skill_card', 'expected_value': 'true', 'extracted_value': '{{hot_badge_visible_on_each_skill_card}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': 'Verify the Selenium Skill, Playwright Skill, and Appium Skill cards each display a Hot badge'})
    
    async with testmu.step('PRIMARY: the "Selenium Skill" card shows a "Hot" badge | HINTS: top-left skill card in the grid Always answer true/false, nothing else.', instruction_id='edb46818-b866-4887-a43c-4b6073a8f488'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: the \"Selenium Skill\" card shows a \"Hot\" badge | HINTS: top-left skill card in the grid Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='f2ab2800-69da-48ea-9c75-bf4313afbef3'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': 'Verify the "Selenium Skill", "Playwright Skill", and "Appium Skill" cards each display a "Hot" badge. Do not browse elsewhere.'})


if __name__ == "__main__":
    testmu.run(test)