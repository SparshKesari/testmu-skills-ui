import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="faaa128c-1a68-4aad-83b2-1dd2a6a400ae",
    name="Web || sparshktestmuai || TC-77",
    tc_id="TC-77",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"detail_heading_contains_playwright_skill": "Playwright Skill", "install_block_copy_paste_terminal_present": "true", "__cp_final": "true"},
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
    async with testmu.step('Navigate to https://testmu-skills-ui.vercel.app/', instruction_id='530ac979-dd6f-4bf7-92e5-871de373c215'):
        await page.goto("https://testmu-skills-ui.vercel.app/")
    
    async with testmu.step('Scrolling to the skills list section', instruction_id='35fffe0f-a60f-4fd0-9a61-c434013db1b6'):
        _loc_1 = page.locator("internal:role=button[name=\"Scroll to skills list\"i]")
        
        await _loc_1.click()
    
    async with testmu.step('PRIMARY: "Playwright Skill" card link; role=link; text="Playwright Skill" | HINTS: in the skills grid near top row, right column', instruction_id='46d1b370-a09d-4fa4-a7dd-2ae8bd7e16db'):
        coords = await testmu.get_vision_coordinates(page, 'PRIMARY: "Playwright Skill" card link; role=link; text="Playwright Skill" | HINTS: in the skills grid near top row, right column', "click", 1332, 266)
        await page.mouse.click(coords['x'], coords['y'])
        
    
    async with testmu.step('Pausing briefly after opening the detail page', instruction_id='832503af-60ed-4400-a743-03bf33035e91'):
        await page.wait_for_timeout(500)
    
    async with testmu.step('PRIMARY: the main page heading/title text on the skill detail page; role=text | HINTS: near top-left under breadcrumb "Home / Playwright Skill"', instruction_id='79e7189e-92c0-4f59-8b9d-61223dbd9006'):
        set_var('detail_heading_contains_playwright_skill', await testmu.vision_query(page, "PRIMARY: the main page heading/title text on the skill detail page; role=text | HINTS: near top-left under breadcrumb \"Home / Playwright Skill\"", ""))
    
    async with testmu.step('Assertion check', instruction_id='c9af536c-04dc-4c35-9b7b-a3c5e8ac6e3f'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Detail page heading contains Playwright Skill', 'passed': True, 'operator': 'contains', 'transforms': ['strip'], 'expected': 'Playwright Skill', 'extracted_value': '{{detail_heading_contains_playwright_skill}}', 'store_key': 'detail_heading_contains_playwright_skill', 'variable_refs': {'{{detail_heading_contains_playwright_skill}}': 'Playwright Skill'}}], 'sub_checks': [{'description': 'Detail page heading contains Playwright Skill', 'store_key': 'detail_heading_contains_playwright_skill', 'expected_value': 'Playwright Skill', 'extracted_value': '{{detail_heading_contains_playwright_skill}}', 'operator': 'contains', 'transforms': ['strip']}], 'composite_operator': 'and', 'claim': 'Verify the detail page heading contains "Playwright Skill"'})
    
    async with testmu.step('PRIMARY: whether the install block titled "Copy and Paste in your Terminal" is visible on the Playwright Skill detail page; role=text | HINTS: directly below the "Playwright Skill" heading and tag chips, above the tabs like "OVERVIEW"', instruction_id='638c2bbb-51cb-4cb9-80f0-b8b00f658e14'):
        set_var('install_block_copy_paste_terminal_present', await testmu.vision_query(page, "PRIMARY: whether the install block titled \"Copy and Paste in your Terminal\" is visible on the Playwright Skill detail page; role=text | HINTS: directly below the \"Playwright Skill\" heading and tag chips, above the tabs like \"OVERVIEW\"", ""))
    
    async with testmu.step('Assertion check', instruction_id='bcfba6bd-85ab-4809-acf8-fdcd300e0d31'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Copy and Paste in your Terminal install block is present', 'passed': True, 'operator': 'equals', 'transforms': ['strip'], 'expected': 'true', 'extracted_value': '{{install_block_copy_paste_terminal_present}}', 'store_key': 'install_block_copy_paste_terminal_present', 'variable_refs': {'{{install_block_copy_paste_terminal_present}}': 'true'}}], 'sub_checks': [{'description': 'Copy and Paste in your Terminal install block is present', 'store_key': 'install_block_copy_paste_terminal_present', 'expected_value': 'true', 'extracted_value': '{{install_block_copy_paste_terminal_present}}', 'operator': 'equals', 'transforms': ['strip']}], 'composite_operator': 'and', 'claim': 'Verify the "Copy and Paste in your Terminal" install block is present'})
    
    async with testmu.step('PRIMARY: the page heading shows "Playwright Skill" | HINTS: top-left main content header Always answer true/false, nothing else.', instruction_id='53645e71-9c5e-4f0a-9362-142c43529935'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: the page heading shows \"Playwright Skill\" | HINTS: top-left main content header Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='ce9f659b-66e4-42df-8337-3046fce67acf'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': 'Click the card link labeled "Playwright Skill". Verify the detail page heading contains "Playwright Skill" and the "Copy and Paste in your Terminal" install block is present. Do not browse elsewhere.'})


if __name__ == "__main__":
    testmu.run(test)