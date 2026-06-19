import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="d89e6b78-212d-47ab-99e3-153d9efbf770",
    name="Verify Skills Count Display",
    tc_id="TC-46",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"skills_count_text": "45 skills", "__cp_final": "true"},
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
    async with testmu.step('Navigate to https://testmu-skills-ui.vercel.app/', instruction_id='76fa2792-ab0d-495a-90b4-54d81053c327'):
        await page.goto("https://testmu-skills-ui.vercel.app/")
    
    async with testmu.step('Clicking the button to scroll to the skills list', instruction_id='8b7414b6-2e3b-4bfa-942c-9d135a79ca53'):
        _loc_1 = page.locator("internal:role=button[name=\"Scroll to skills list\"i]")
        
        await _loc_1.click()
    
    async with testmu.step("PRIMARY: the skills count text displayed in the SKILLS section above the grid/list of skill cards (e.g., '45 skills'); role=text | HINTS: upper-left of the listing area, just below the 'Search skills...' input", instruction_id='d4aa8ee4-0a99-4377-ae28-50dcd1648b25'):
        set_var('skills_count_text', await testmu.vision_query(page, "PRIMARY: the skills count text displayed in the SKILLS section above the grid/list of skill cards (e.g., '45 skills'); role=text | HINTS: upper-left of the listing area, just below the 'Search skills...' input", ""))
    
    async with testmu.step('Assertion check', instruction_id='d86adc94-4499-423e-88ca-d1f608b0f25b'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Skills listing count text displays 45 skills', 'passed': True, 'operator': 'equals', 'transforms': ['strip'], 'expected': '45 skills', 'extracted_value': '{{skills_count_text}}', 'store_key': 'skills_count_text', 'variable_refs': {'{{skills_count_text}}': '45 skills'}}], 'sub_checks': [{'description': 'Skills listing count text displays 45 skills', 'store_key': 'skills_count_text', 'expected_value': '45 skills', 'extracted_value': '{{skills_count_text}}', 'operator': 'equals', 'transforms': ['strip']}], 'composite_operator': 'and', 'claim': 'Verify the skills listing shows the count text "45 skills".'})
    
    async with testmu.step('PRIMARY: a total skills count label is visible (showing the number of skills) | HINTS: near the top of the skills list under the search bar Always answer true/false, nothing else.', instruction_id='f98e5be1-129c-4f03-9ba1-1a6639b2b93d'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: a total skills count label is visible (showing the number of skills) | HINTS: near the top of the skills list under the search bar Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='2ea9adc9-c4c2-4a71-b28a-2ea6b0ddb5c8'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': 'Verify the skills listing shows the count text "45 skills". Do not browse elsewhere.'})


if __name__ == "__main__":
    testmu.run(test)