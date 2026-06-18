import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="8ee6df37-0edb-437d-b209-b5d8c0a6c194",
    name="Verify Selenium Skill Page Navigation",
    tc_id="TC-25",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"url_contains_skills_selenium_skill": "/skills/selenium-skill", "page_contains_text_selenium_skill": "true", "__cp_final": "true"},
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
    async with testmu.step('Navigate to https://testmu-skills-ui.vercel.app/', instruction_id='002daa86-ff79-40ba-a2c4-b05f958e5861'):
        await page.goto("https://testmu-skills-ui.vercel.app/")
    
    async with testmu.step('Clicking the Scroll to skills list button', instruction_id='d407a756-1d5e-4872-b197-02d2719dc967'):
        _loc_1 = page.locator("internal:role=button[name=\"Scroll to skills list\"i]")
        
        await _loc_1.click()
    
    async with testmu.step('PRIMARY: Selenium Skill card link; role=link; text="Selenium Skill" | HINTS: first card in left column near top of skills grid', instruction_id='430721d0-a453-4c38-b700-63cb168f6cc1'):
        coords = await testmu.get_vision_coordinates(page, 'PRIMARY: Selenium Skill card link; role=link; text="Selenium Skill" | HINTS: first card in left column near top of skills grid', "click", 579, 267)
        await page.mouse.click(coords['x'], coords['y'])
        
    
    async with testmu.step('Extracting the current URL path', instruction_id='e32f92d7-e26f-42ca-9977-0c057ecf393b'):
        set_var('url_contains_skills_selenium_skill', page.url)
    
    async with testmu.step('Assertion check', instruction_id='a0d5d7a5-32fb-4557-ab1a-62a90b56f8da'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'current URL path', 'passed': True, 'operator': 'contains', 'transforms': ['strip'], 'expected': '/skills/selenium-skill', 'extracted_value': '{{url_contains_skills_selenium_skill}}', 'store_key': 'url_contains_skills_selenium_skill', 'variable_refs': {'{{url_contains_skills_selenium_skill}}': '/skills/selenium-skill'}}], 'sub_checks': [{'description': 'current URL path', 'store_key': 'url_contains_skills_selenium_skill', 'expected_value': '/skills/selenium-skill', 'extracted_value': '{{url_contains_skills_selenium_skill}}', 'operator': 'contains', 'transforms': ['strip']}], 'composite_operator': 'and', 'claim': 'Verify the browser navigates to /skills/selenium-skill'})
    
    async with testmu.step('PRIMARY: whether the exact text "Selenium Skill" is visible anywhere on the page right now (e.g., the main heading near the top). Return only true or false.', instruction_id='0029df2d-6207-464c-9616-b4380049f9e3'):
        set_var('page_contains_text_selenium_skill', await testmu.vision_query(page, "PRIMARY: whether the exact text \"Selenium Skill\" is visible anywhere on the page right now (e.g., the main heading near the top). Return only true or false.", ""))
    
    async with testmu.step('Assertion check', instruction_id='467deacb-88c6-4204-b84f-c8410611e04f'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'page contains text Selenium Skill', 'passed': True, 'operator': 'equals', 'transforms': ['strip', 'lowercase'], 'expected': 'true', 'extracted_value': '{{page_contains_text_selenium_skill}}', 'store_key': 'page_contains_text_selenium_skill', 'variable_refs': {'{{page_contains_text_selenium_skill}}': 'true'}}], 'sub_checks': [{'description': 'page contains text Selenium Skill', 'store_key': 'page_contains_text_selenium_skill', 'expected_value': 'true', 'extracted_value': '{{page_contains_text_selenium_skill}}', 'operator': 'equals', 'transforms': ['strip', 'lowercase']}], 'composite_operator': 'and', 'claim': 'Verify the page contains the text Selenium Skill'})
    
    async with testmu.step('PRIMARY: the page header/title "Selenium Skill" is visible | HINTS: near the top of the main content area Always answer true/false, nothing else.', instruction_id='228dd6d5-0ea9-4886-910d-def89d8abe99'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: the page header/title \"Selenium Skill\" is visible | HINTS: near the top of the main content area Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='a51b47ba-08e0-494a-a71f-ad9b4a1a60b6'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': ['strip'], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': ['strip']}], 'composite_operator': 'and', 'claim': 'Click the skill card link "Selenium Skill". Verify the browser navigates to /skills/selenium-skill and the page contains the text "Selenium Skill". Do not browse elsewhere.'})


if __name__ == "__main__":
    testmu.run(test)