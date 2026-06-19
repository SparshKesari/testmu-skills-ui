import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="4c22cf39-93e5-45ed-a16f-1760e0cb74fc",
    name="Web || sparshktestmuai || TC-75",
    tc_id="TC-75",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"appium_skill_card_shown": "true", "__cp_final": "true"},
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
    async with testmu.step('Navigate to https://testmu-skills-ui.vercel.app/', instruction_id='8be17691-b9fd-4288-aa09-c2e8aca75269'):
        await page.goto("https://testmu-skills-ui.vercel.app/")
    
    async with testmu.step('Scrolling to the skills list section', instruction_id='2605dff1-1bb2-44c5-a122-a982b91975bd'):
        _loc_1 = page.locator("internal:role=button[name=\"Scroll to skills list\"i]")
        
        await _loc_1.click()
    
    async with testmu.step('Typing APPIUM into the Search skills field', instruction_id='90ce7160-7898-4e48-b2bf-efc752af8c84'):
        element_0 = page.locator("internal:role=searchbox[name=\"Search skills...\"i]")
        
        await element_0.click()
        await element_0.fill("APPIUM")
    
    async with testmu.step('PRIMARY: Is there a visible skill card with the title text "Appium Skill" on the page right now? Answer true or false. | HINTS: below the "SKILLS" section and below the search box showing "APPIUM"', instruction_id='aaccff82-d532-4252-b52c-42e569a6017e'):
        set_var('appium_skill_card_shown', await testmu.vision_query(page, "PRIMARY: Is there a visible skill card with the title text \"Appium Skill\" on the page right now? Answer true or false. | HINTS: below the \"SKILLS\" section and below the search box showing \"APPIUM\"", ""))
    
    async with testmu.step('Assertion check', instruction_id='96728646-9353-41ca-9d28-84dc02ec4498'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Card titled Appium Skill is shown on the page', 'passed': True, 'operator': 'equals', 'transforms': ['strip', 'lowercase'], 'expected': 'true', 'extracted_value': '{{appium_skill_card_shown}}', 'store_key': 'appium_skill_card_shown', 'variable_refs': {'{{appium_skill_card_shown}}': 'true'}}], 'sub_checks': [{'description': 'Card titled Appium Skill is shown on the page', 'store_key': 'appium_skill_card_shown', 'expected_value': 'true', 'extracted_value': '{{appium_skill_card_shown}}', 'operator': 'equals', 'transforms': ['strip', 'lowercase']}], 'composite_operator': 'and', 'claim': 'Verify the card Appium Skill is still shown.'})
    
    async with testmu.step('PRIMARY: the "Appium Skill" card is visible in the skills results area | HINTS: below the skills search input Always answer true/false, nothing else.', instruction_id='72eca7cb-fc87-4f91-8626-c00d1fc516d1'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: the \"Appium Skill\" card is visible in the skills results area | HINTS: below the skills search input Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='3258e587-35ee-4d21-9dd1-4bf0d28f8438'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': 'Type "APPIUM" (uppercase) into the "Search skills..." input. Verify the card "Appium Skill" is still shown. Do not browse elsewhere.'})


if __name__ == "__main__":
    testmu.run(test)