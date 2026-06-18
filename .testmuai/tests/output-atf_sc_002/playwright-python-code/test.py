import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="b8c40ff2-7765-4fc8-8290-319b751f91e8",
    name="Web || sparshktestmuai || TC-20",
    tc_id="TC-20",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"skill_heading_cards_visible": "true", "__cp_final": "true"},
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
    async with testmu.step('Navigate to https://testmu-skills-ui.vercel.app/', instruction_id='8602ee90-d1e2-4e42-be79-0e2ed169af0d'):
        await page.goto("https://testmu-skills-ui.vercel.app/")
    
    async with testmu.step('Waiting for the page to fully load', instruction_id='4f229254-97cc-467e-a5f1-f5b78c50c110'):
        await page.wait_for_timeout(1200)
    
    async with testmu.step('Waiting briefly for the page to finish loading', instruction_id='30d7c2e4-08b8-402c-879d-a0f187efa4d5'):
        await page.wait_for_timeout(500)
    
    async with testmu.step('Clicking the button to scroll to the skills list', instruction_id='f2e28f29-0671-415e-8865-503fcc57aa5d'):
        _loc_1 = page.locator("internal:role=button[name=\"Scroll to skills list\"i]")
        
        await _loc_1.click()
    
    async with testmu.step('PRIMARY: Are the skill heading cards visible on the page (examples include headings "Selenium Skill", "Playwright Skill", "Appium Skill")? Answer true or false based only on what is currently visible in the screenshot.', instruction_id='d7a621b4-1918-4879-b196-9d6c13435b39'):
        set_var('skill_heading_cards_visible', await testmu.vision_query(page, "PRIMARY: Are the skill heading cards visible on the page (examples include headings \"Selenium Skill\", \"Playwright Skill\", \"Appium Skill\")? Answer true or false based only on what is currently visible in the screenshot.", ""))
    
    async with testmu.step('Assertion check', instruction_id='f9e33cd0-59f7-4e6d-a59a-79f1745f0718'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Skill heading cards (e.g., Selenium Skill, Playwright Skill, Appium Skill) are visible on the page', 'passed': True, 'operator': 'equals', 'transforms': ['strip', 'lowercase'], 'expected': 'true', 'extracted_value': '{{skill_heading_cards_visible}}', 'store_key': 'skill_heading_cards_visible', 'variable_refs': {'{{skill_heading_cards_visible}}': 'true'}}], 'sub_checks': [{'description': 'Skill heading cards (e.g., Selenium Skill, Playwright Skill, Appium Skill) are visible on the page', 'store_key': 'skill_heading_cards_visible', 'expected_value': 'true', 'extracted_value': '{{skill_heading_cards_visible}}', 'operator': 'equals', 'transforms': ['strip', 'lowercase']}], 'composite_operator': 'and', 'claim': 'Verify that the skill heading cards (e.g., Selenium Skill, Playwright Skill, Appium Skill) are visible on the page'})
    
    async with testmu.step('PRIMARY: a "Selenium Skill" heading card is visible on the skills page | HINTS: upper-left area of the skill cards grid Always answer true/false, nothing else.', instruction_id='61ae2cea-4347-4cdb-8c71-7be5f3ca6412'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: a \"Selenium Skill\" heading card is visible on the skills page | HINTS: upper-left area of the skill cards grid Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='314fe044-858a-4a8d-afca-0b2933080957'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': "wait for the page to fully load, and verify that the skill heading cards (e.g., 'Selenium Skill', 'Playwright Skill', 'Appium Skill') are visible on the page. Do not browse elsewhere."})


if __name__ == "__main__":
    testmu.run(test)