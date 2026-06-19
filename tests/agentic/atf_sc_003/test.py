import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="5c7e324d-fd2a-4cf9-9145-d50a6d9c80f9",
    name="Web || sparshktestmuai || TC-31",
    tc_id="TC-31",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"url_path_skills_selenium_skill": "/skills/selenium-skill", "selenium_skill_text_visible": "true", "__cp_final": "true"},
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
    async with testmu.step('Navigate to https://testmu-skills-ui.vercel.app/', instruction_id='59b3735e-5930-4692-b49e-3185448ecb2a'):
        await page.goto("https://testmu-skills-ui.vercel.app/")
    
    async with testmu.step('Scrolling to the skills list section', instruction_id='6d4f7b68-ca4b-4f2d-a014-a361130b78fd'):
        _loc_1 = page.locator("internal:role=button[name=\"Scroll to skills list\"i]")
        
        await _loc_1.click()
    
    async with testmu.step('PRIMARY: Selenium Skill card link; role=link; text="Selenium Skill" | HINTS: first card in the skills grid, upper-left', instruction_id='e2af0572-22c2-4819-8d70-971a3b6234b2'):
        coords = await testmu.get_vision_coordinates(page, 'PRIMARY: Selenium Skill card link; role=link; text="Selenium Skill" | HINTS: first card in the skills grid, upper-left', "click", 579, 293)
        await page.mouse.click(coords['x'], coords['y'])
        
    
    async with testmu.step('Typing Selenium in the skills search box', instruction_id='d9e6a27d-b02d-4e47-9a93-086be8ff6932'):
        element_0 = page.locator("internal:role=searchbox[name=\"Search skills...\"i]")
        
        await element_0.click()
        await element_0.fill("Selenium")
    
    async with testmu.step('PRIMARY: Selenium Skill card link; role=link; text="Selenium Skill" | HINTS: first skill card in the grid under /SKILLS section, left column', instruction_id='8d18bd5f-dcd7-4a1f-a906-47eebeebb404'):
        coords = await testmu.get_vision_coordinates(page, 'PRIMARY: Selenium Skill card link; role=link; text="Selenium Skill" | HINTS: first skill card in the grid under /SKILLS section, left column', "click", 577, 607)
        await page.mouse.click(coords['x'], coords['y'])
        
    
    async with testmu.step('Extracting the current page URL path (the part after the domain, starting with /)', instruction_id='a9cc120b-0910-4e0f-bb8b-28f51e0092f0'):
        set_var('url_path_skills_selenium_skill', page.url)
    
    async with testmu.step('Assertion check', instruction_id='80281cec-dcb6-4fb0-83c9-c7536dd8668e'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Current URL path', 'passed': True, 'operator': 'contains', 'transforms': ['strip'], 'expected': '/skills/selenium-skill', 'extracted_value': '{{url_path_skills_selenium_skill}}', 'store_key': 'url_path_skills_selenium_skill', 'variable_refs': {'{{url_path_skills_selenium_skill}}': '/skills/selenium-skill'}}], 'sub_checks': [{'description': 'Current URL path', 'store_key': 'url_path_skills_selenium_skill', 'expected_value': '/skills/selenium-skill', 'extracted_value': '{{url_path_skills_selenium_skill}}', 'operator': 'contains', 'transforms': ['strip']}], 'composite_operator': 'and', 'claim': 'Verify the browser navigates to the URL path /skills/selenium-skill'})
    
    async with testmu.step('PRIMARY: whether the exact text "Selenium Skill" is visible anywhere on the current page; role=text', instruction_id='948f0f86-dac2-46be-8e8a-a598e3d0a572'):
        set_var('selenium_skill_text_visible', await testmu.vision_query(page, "PRIMARY: whether the exact text \"Selenium Skill\" is visible anywhere on the current page; role=text", ""))
    
    async with testmu.step('Assertion check', instruction_id='0673eb4e-3954-405c-b962-f2676493d401'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Text Selenium Skill is visible on the page', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{selenium_skill_text_visible}}', 'store_key': 'selenium_skill_text_visible', 'variable_refs': {'{{selenium_skill_text_visible}}': 'true'}}], 'sub_checks': [{'description': 'Text Selenium Skill is visible on the page', 'store_key': 'selenium_skill_text_visible', 'expected_value': 'true', 'extracted_value': '{{selenium_skill_text_visible}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': 'Verify text Selenium Skill is visible on the resulting page'})
    
    async with testmu.step('Navigate to https://testmu-skills-ui.vercel.app{{url_path_skills_selenium_skill}}', instruction_id='a4593b2e-2451-4b09-bba6-8c0dbc901b19'):
        variable_value_1 = var('https://testmu-skills-ui.vercel.app{{url_path_skills_selenium_skill}}')
        await page.goto(variable_value_1)
    
    async with testmu.step('PRIMARY: the page shows the heading "Selenium Skill" | HINTS: top-left main content header Always answer true/false, nothing else.', instruction_id='7f32262b-6481-4196-8803-0bd6460bb5cc'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: the page shows the heading \"Selenium Skill\" | HINTS: top-left main content header Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='ba3d36e5-265d-4c50-b827-f2fb12d5337e'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': ['strip', 'lowercase'], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': ['strip', 'lowercase']}], 'composite_operator': 'and', 'claim': 'Click the "Selenium Skill" card link. Verify the browser navigates to the URL path "/skills/selenium-skill" and that text "Selenium Skill" is visible on the resulting page. Do not browse elsewhere.'})


if __name__ == "__main__":
    testmu.run(test)