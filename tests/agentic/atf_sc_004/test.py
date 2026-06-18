import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="3e800785-cc11-4921-86aa-5bd1f2d6d1df",
    name="Web || sparshktestmuai || TC-27",
    tc_id="TC-27",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"behat_skill_card_visible": "true", "cypress_skill_card_not_shown": "true", "__cp_final": "true"},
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
    async with testmu.step('Navigate to https://testmu-skills-ui.vercel.app/', instruction_id='5b5deadd-186b-481d-bcf6-ba37e76e6612'):
        await page.goto("https://testmu-skills-ui.vercel.app/")
    
    async with testmu.step('Clicking "Scroll to skills list" to reach filters', instruction_id='4c2da589-10d8-4267-8a11-c686c5b369c6'):
        _loc_1 = page.locator("internal:role=button[name=\"Scroll to skills list\"i]")
        
        await _loc_1.click()
    
    async with testmu.step('PRIMARY: language filter dropdown button; role=button; text="All languages" | HINTS: container=skills filters row; position=top-right of skills section', instruction_id='c84698c1-c1ef-43fe-91b4-268a6baba510'):
        coords = await testmu.get_vision_coordinates(page, 'PRIMARY: language filter dropdown button; role=button; text="All languages" | HINTS: container=skills filters row; position=top-right of skills section', "click", 1618, 128)
        await page.mouse.click(coords['x'], coords['y'])
        
    
    async with testmu.step('Selecting PHP in the language filter', instruction_id='a89aff56-1598-4002-b87a-9e467951c7d4'):
        _loc_2 = page.locator("internal:role=option[name=\"PHP\"i]")
        
        await _loc_2.click()
    
    async with testmu.step('PRIMARY: is the skill card titled "Behat Skill" visible/present on the page? Answer true or false only. | HINTS: in the skills cards grid under the / SKILLS section, left column', instruction_id='37ae9b64-a9a3-484e-b41e-5f3bc075a91b'):
        set_var('behat_skill_card_visible', await testmu.vision_query(page, "PRIMARY: is the skill card titled \"Behat Skill\" visible/present on the page? Answer true or false only. | HINTS: in the skills cards grid under the / SKILLS section, left column", ""))
    
    async with testmu.step('Assertion check', instruction_id='7bd1b0f5-56eb-4c0c-a9e6-9443bc834c9a'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'card "Behat Skill" is visible', 'passed': True, 'operator': 'equals', 'transforms': ['strip', 'lowercase'], 'expected': 'true', 'extracted_value': '{{behat_skill_card_visible}}', 'store_key': 'behat_skill_card_visible', 'variable_refs': {'{{behat_skill_card_visible}}': 'true'}}], 'sub_checks': [{'description': 'card "Behat Skill" is visible', 'store_key': 'behat_skill_card_visible', 'expected_value': 'true', 'extracted_value': '{{behat_skill_card_visible}}', 'operator': 'equals', 'transforms': ['strip', 'lowercase']}], 'composite_operator': 'and', 'claim': 'Verify the card "Behat Skill" is visible'})
    
    async with testmu.step('PRIMARY: Is the skill card titled "Cypress Skill" visible/present anywhere on the page? Answer true if it is NOT shown, otherwise false only. | HINTS: in the /SKILLS cards grid under the filters row (language filter shows "PHP"); ignore other cards like "Behat Skill", "Codeception Skill", "Laravel Dusk Skill", "PHPUnit Skill"', instruction_id='1a61fcaa-fd64-46d4-996a-35adca5b51c4'):
        set_var('cypress_skill_card_not_shown', await testmu.vision_query(page, "PRIMARY: Is the skill card titled \"Cypress Skill\" visible/present anywhere on the page? Answer true if it is NOT shown, otherwise false only. | HINTS: in the /SKILLS cards grid under the filters row (language filter shows \"PHP\"); ignore other cards like \"Behat Skill\", \"Codeception Skill\", \"Laravel Dusk Skill\", \"PHPUnit Skill\"", ""))
    
    async with testmu.step('Assertion check', instruction_id='c44c4078-021b-411b-a809-4c73a3466c87'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'card "Cypress Skill" is not shown', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{cypress_skill_card_not_shown}}', 'store_key': 'cypress_skill_card_not_shown', 'variable_refs': {'{{cypress_skill_card_not_shown}}': 'true'}}], 'sub_checks': [{'description': 'card "Cypress Skill" is not shown', 'store_key': 'cypress_skill_card_not_shown', 'expected_value': 'true', 'extracted_value': '{{cypress_skill_card_not_shown}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': 'Verify the card "Cypress Skill" is not shown'})
    
    async with testmu.step('PRIMARY: the "Behat Skill" card is visible in the skills list | HINTS: skills grid below the filters Always answer true/false, nothing else.', instruction_id='1eace0cd-0dcb-4c92-9c89-8525ad3ddc45'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: the \"Behat Skill\" card is visible in the skills list | HINTS: skills grid below the filters Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='af28ad84-7f0f-447a-8bee-252dd19ef99f'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': 'Click the "All languages" button to open the language filter, then select the "PHP" option. Verify the card "Behat Skill" is visible and the card "Cypress Skill" is not shown. Do not browse elsewhere.'})


if __name__ == "__main__":
    testmu.run(test)