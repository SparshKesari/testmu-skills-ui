import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="4b1aa9cf-49a3-490b-ae16-484cb68ecb2c",
    name="Web || sparshktestmuai || TC-52",
    tc_id="TC-52",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"no_skill_cards_visible": "true", "__cp_final": "true"},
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
    async with testmu.step('Navigate to https://testmu-skills-ui.vercel.app/', instruction_id='33fccbb5-5288-43ea-acc8-fbb65733734f'):
        await page.goto("https://testmu-skills-ui.vercel.app/")
    
    async with testmu.step('Clicking the scroll-to-skills button', instruction_id='c2967ad5-c7e9-47cb-8855-9cdfcf203494'):
        _loc_1 = page.locator("internal:role=button[name=\"Scroll to skills list\"i]")
        
        await _loc_1.click()
    
    async with testmu.step('PRIMARY: "Search skills..." input field; role=textbox; text="Search skills..." | HINTS: container=SKILLS section; position=upper-left above skill cards', instruction_id='ff2d0d9b-b726-45e3-990e-4bd573b0b5d1'):
        coords = await testmu.get_vision_coordinates(page, 'PRIMARY: "Search skills..." input field; role=textbox; text="Search skills..." | HINTS: container=SKILLS section; position=upper-left above skill cards', "click", 393, 163)
        await page.mouse.click(coords['x'], coords['y'])
        
        await page.wait_for_timeout(500)
        await page.keyboard.type("zzzznotaframework")
    
    async with testmu.step('Typing zzzznotaframework in the Search skills box', instruction_id='3571e01e-fcfd-4780-b324-e4c85318f80c'):
        element_0 = page.locator("internal:role=searchbox[name=\"Search skills...\"i]")
        
        await element_0.click()
        await element_0.fill("zzzznotaframework")
    
    async with testmu.step('PRIMARY: Are any skill cards visible in the SKILLS results area below the "Search skills..." field (for example "Selenium Skill" or "Playwright Skill")? Answer true if NO skill cards are visible, otherwise false.', instruction_id='6cf9d46d-6287-4c93-ab99-2d27ca8d977a'):
        set_var('no_skill_cards_visible', await testmu.vision_query(page, "PRIMARY: Are any skill cards visible in the SKILLS results area below the \"Search skills...\" field (for example \"Selenium Skill\" or \"Playwright Skill\")? Answer true if NO skill cards are visible, otherwise false.", ""))
    
    async with testmu.step('Assertion check', instruction_id='c8264410-28f3-441e-a174-d8fc46e8f242'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'No skill cards are visible in the results list (including Selenium Skill and Playwright Skill).', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{no_skill_cards_visible}}', 'store_key': 'no_skill_cards_visible', 'variable_refs': {'{{no_skill_cards_visible}}': 'true'}}], 'sub_checks': [{'description': 'No skill cards are visible in the results list (including Selenium Skill and Playwright Skill).', 'store_key': 'no_skill_cards_visible', 'expected_value': 'true', 'extracted_value': '{{no_skill_cards_visible}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': 'Verify that no skill cards are shown (e.g. "Selenium Skill" and "Playwright Skill" are not visible).'})
    
    async with testmu.step('PRIMARY: Type "zzzznotaframework" into the "Search skills..." input; role=searchbox; text="Search skills..."', instruction_id='60c7293b-c082-415e-a964-928de0abd832'):
        coords = await testmu.get_vision_coordinates(page, 'PRIMARY: Type "zzzznotaframework" into the "Search skills..." input; role=searchbox; text="Search skills..."', "click", 391, 511)
        await page.mouse.click(coords['x'], coords['y'])
        
        await page.wait_for_timeout(500)
        await page.keyboard.type("zzzznotaframework")
    
    async with testmu.step('Typing the required text into the Search skills field', instruction_id='96186c52-5873-4f56-aacb-a078ce6570f9'):
        element_1 = page.locator("internal:role=searchbox[name=\"Search skills...\"i]")
        
        await element_1.click()
        await element_1.fill("zzzznotaframework")
    
    async with testmu.step('PRIMARY: a “0 skills” empty-results state is visible under the skills search input | HINTS: below the “Search skills…” field in the /SKILLS section Always answer true/false, nothing else.', instruction_id='0f1d829b-1ca4-4483-95fb-ee0488401c2b'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: a \u201c0 skills\u201d empty-results state is visible under the skills search input | HINTS: below the \u201cSearch skills\u2026\u201d field in the /SKILLS section Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='f15e10b6-cee5-4b05-84ea-a868b9c70608'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': ['strip', 'lowercase'], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': ['strip', 'lowercase']}], 'composite_operator': 'and', 'claim': 'Type "zzzznotaframework" into the "Search skills..." input'})


if __name__ == "__main__":
    testmu.run(test)