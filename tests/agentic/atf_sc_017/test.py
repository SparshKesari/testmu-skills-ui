import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="d1ca9b98-906b-44f7-b258-10a90702754c",
    name="Web || sparshktestmuai || TC-74",
    tc_id="TC-74",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"pytest_skill_card_visible": "true", "jest_skill_card_hidden": "true", "__cp_final": "true"},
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
    async with testmu.step('Navigate to https://testmu-skills-ui.vercel.app/', instruction_id='cbdd65f0-a31b-463c-af58-06cda66d0060'):
        await page.goto("https://testmu-skills-ui.vercel.app/")
    
    async with testmu.step('Clicking the button to jump to the skills list', instruction_id='c86f3ca3-ca5f-49c5-b310-dd3248ea0444'):
        _loc_1 = page.locator("internal:role=button[name=\"Scroll to skills list\"i]")
        
        await _loc_1.click()
    
    async with testmu.step('PRIMARY: All categories filter dropdown; role=combobox; text="All categories" | HINTS: top-right of skills section, left of "All languages"', instruction_id='fbb910b8-b82e-4011-87b9-e430b968d2a0'):
        coords = await testmu.get_vision_coordinates(page, 'PRIMARY: All categories filter dropdown; role=combobox; text="All categories" | HINTS: top-right of skills section, left of "All languages"', "click", 1430, 127)
        await page.mouse.click(coords['x'], coords['y'])
        
    
    async with testmu.step('Selecting Unit testing in the All categories filter', instruction_id='f94eaa9f-92aa-44f7-b664-807772956905'):
        _loc_2 = page.locator("internal:role=option[name=\"Unit testing\"i]")
        
        await _loc_2.click()
    
    async with testmu.step('PRIMARY: All languages filter dropdown; role=combobox; text="All languages" | HINTS: top-right of skills section, to the right of the "Unit testing" dropdown', instruction_id='39bfe14d-7c4c-4e64-863e-2ae48b36cf6f'):
        coords = await testmu.get_vision_coordinates(page, 'PRIMARY: All languages filter dropdown; role=combobox; text="All languages" | HINTS: top-right of skills section, to the right of the "Unit testing" dropdown', "click", 1620, 129)
        await page.mouse.click(coords['x'], coords['y'])
        
    
    async with testmu.step('Selecting Python in the All languages filter', instruction_id='02fd8ef4-8861-4eef-81c7-b1ab4bbdf326'):
        _loc_3 = page.locator("internal:role=option[name=\"Python\"i]")
        
        await _loc_3.click()
    
    async with testmu.step('Pausing briefly to confirm category filter state', instruction_id='32885551-efc8-49a7-bbf9-906cc596d211'):
        await page.wait_for_timeout(500)
    
    async with testmu.step('Recording task step 2 as completed', instruction_id='c86e2b0d-8da1-4470-875d-8f67a4c8243c'):
        await page.wait_for_timeout(200)
    
    async with testmu.step('Pausing briefly before recording step 2 completion', instruction_id='be498903-c661-459e-8326-e97e64b352e3'):
        await page.wait_for_timeout(200)
    
    async with testmu.step('PRIMARY: Is the skill card with title "pytest Skill" visible/present on the page right now? Answer true or false. | HINTS: SKILLS section results cards below the filters.', instruction_id='8afb6443-f94b-44c6-8a97-dcd548cd64fb'):
        set_var('pytest_skill_card_visible', await testmu.vision_query(page, "PRIMARY: Is the skill card with title \"pytest Skill\" visible/present on the page right now? Answer true or false. | HINTS: SKILLS section results cards below the filters.", ""))
    
    async with testmu.step('PRIMARY: Whether the skill card titled "Jest Skill" (JavaScript) is NOT visible/present anywhere in the SKILLS results list right now (i.e., it is hidden). Answer true or false. | HINTS: SKILLS section cards below the filters; currently showing cards like "pytest Skill" and "unittest Skill".', instruction_id='03f9fc98-1e94-4029-9518-53fd0f9278df'):
        set_var('jest_skill_card_hidden', await testmu.vision_query(page, "PRIMARY: Whether the skill card titled \"Jest Skill\" (JavaScript) is NOT visible/present anywhere in the SKILLS results list right now (i.e., it is hidden). Answer true or false. | HINTS: SKILLS section cards below the filters; currently showing cards like \"pytest Skill\" and \"unittest Skill\".", ""))
    
    async with testmu.step('Assertion check', instruction_id='5ea47e20-4162-4894-8468-50ee9f890a41'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'card pytest Skill is visible', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{pytest_skill_card_visible}}', 'store_key': 'pytest_skill_card_visible', 'variable_refs': {'{{pytest_skill_card_visible}}': 'true'}}, {'description': 'card Jest Skill (JavaScript) is hidden', 'passed': True, 'operator': 'equals', 'transforms': ['strip', 'lowercase'], 'expected': 'true', 'extracted_value': '{{jest_skill_card_hidden}}', 'store_key': 'jest_skill_card_hidden', 'variable_refs': {'{{jest_skill_card_hidden}}': 'true'}}], 'sub_checks': [{'description': 'card pytest Skill is visible', 'store_key': 'pytest_skill_card_visible', 'expected_value': 'true', 'extracted_value': '{{pytest_skill_card_visible}}', 'operator': 'equals', 'transforms': []}, {'description': 'card Jest Skill (JavaScript) is hidden', 'store_key': 'jest_skill_card_hidden', 'expected_value': 'true', 'extracted_value': '{{jest_skill_card_hidden}}', 'operator': 'equals', 'transforms': ['strip', 'lowercase']}], 'composite_operator': 'and', 'claim': 'Verify the card "pytest Skill" is visible while "Jest Skill" (JavaScript) is hidden.'})
    
    async with testmu.step('PRIMARY: the "pytest Skill" card is visible in the skills results grid | HINTS: below the filters/search bar Always answer true/false, nothing else.', instruction_id='9c2fb785-e24b-4b0c-aa28-6e10d89def1d'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: the \"pytest Skill\" card is visible in the skills results grid | HINTS: below the filters/search bar Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='cbb5754a-cf7f-45fe-823f-da6de7f163ea'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': ['strip', 'lowercase'], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': ['strip', 'lowercase']}], 'composite_operator': 'and', 'claim': 'Select "UNIT TESTING" in the "All categories" filter, then select "PYTHON" in the "All languages" filter. Verify the card "pytest Skill" is visible while "Jest Skill" (JavaScript) is hidden. Do not browse elsewhere.'})


if __name__ == "__main__":
    testmu.run(test)