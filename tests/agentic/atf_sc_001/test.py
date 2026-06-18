import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="9313b9e3-0c0f-441f-9ae4-7ba666217b99",
    name="Web || sparshktestmuai || TC-24",
    tc_id="TC-24",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"selenium_visible_playwright_cypress_hidden": "true", "__cp_final": "true"},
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
    async with testmu.step('Navigate to https://testmu-skills-ui.vercel.app/', instruction_id='2a81db03-e8f0-4953-9784-baeaa175decc'):
        await page.goto("https://testmu-skills-ui.vercel.app/")
    
    async with testmu.step('Scrolling to the skills list section', instruction_id='5b5bdaae-699f-4bed-acab-6ab42c125cae'):
        _loc_1 = page.locator("internal:role=button[name=\"Scroll to skills list\"i]")
        
        await _loc_1.click()
    
    async with testmu.step('Typing Selenium in the skills search box', instruction_id='adde1cc1-2c96-4539-a49d-3acb900d073e'):
        element_0 = page.locator("internal:role=searchbox[name=\"Search skills...\"i]")
        
        await element_0.click()
        await element_0.fill("Selenium")
    
    async with testmu.step('PRIMARY: Is the skill card titled "Selenium Skill" visible AND the skill cards titled "Playwright Skill" and "Cypress Skill" are NOT visible anywhere in the skills list/grid? Return only true or false. | HINTS: container=SKILLS section under the "Search skills..." input', instruction_id='196aed4e-081d-4956-8330-aea845f5093d'):
        set_var('selenium_visible_playwright_cypress_hidden', await testmu.vision_query(page, "PRIMARY: Is the skill card titled \"Selenium Skill\" visible AND the skill cards titled \"Playwright Skill\" and \"Cypress Skill\" are NOT visible anywhere in the skills list/grid? Return only true or false. | HINTS: container=SKILLS section under the \"Search skills...\" input", ""))
    
    async with testmu.step('Assertion check', instruction_id='09532dd5-edf7-4a8e-a832-f13e6a10ac11'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Skill card titled Selenium Skill is visible AND skill cards titled Playwright Skill and Cypress Skill are not shown', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{selenium_visible_playwright_cypress_hidden}}', 'store_key': 'selenium_visible_playwright_cypress_hidden', 'variable_refs': {'{{selenium_visible_playwright_cypress_hidden}}': 'true'}}], 'sub_checks': [{'description': 'Skill card titled Selenium Skill is visible AND skill cards titled Playwright Skill and Cypress Skill are not shown', 'store_key': 'selenium_visible_playwright_cypress_hidden', 'expected_value': 'true', 'extracted_value': '{{selenium_visible_playwright_cypress_hidden}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': 'Verify the skill card titled "Selenium Skill" remains visible while unrelated cards such as "Playwright Skill" and "Cypress Skill" are no longer shown.'})
    
    async with testmu.step('PRIMARY: the "Selenium Skill" card is visible in the skills results list | HINTS: below the "Search skills..." input Always answer true/false, nothing else.', instruction_id='e0d12fd4-3819-47d2-92fd-835802618e2b'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: the \"Selenium Skill\" card is visible in the skills results list | HINTS: below the \"Search skills...\" input Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='d601d506-3eae-4c89-ab03-f88423ff97b6'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': ['strip', 'lowercase'], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': ['strip', 'lowercase']}], 'composite_operator': 'and', 'claim': 'Type "Selenium" into the input with placeholder "Search skills...". Verify the skill card titled "Selenium Skill" remains visible while unrelated cards such as "Playwright Skill" and "Cypress Skill" are no longer shown. Do not browse elsewhere.'})


if __name__ == "__main__":
    testmu.run(test)