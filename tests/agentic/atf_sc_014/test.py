import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="a107707c-196d-4b2b-af2f-4e7f016a3d2a",
    name="Web || sparshktestmuai || TC-81",
    tc_id="TC-81",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"has_badge_tags_category_and_languages": "true", "has_tag_java": "true", "has_tag_bdd_category": "true", "__cp_final": "true"},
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
    async with testmu.step('Navigate to https://testmu-skills-ui.vercel.app/skills/cucumber-skill', instruction_id='62812eda-9fe9-422c-8827-a063a34b63f4'):
        await page.goto("https://testmu-skills-ui.vercel.app/skills/cucumber-skill")
    
    async with testmu.step('Confirming the badge/tag area is visible', instruction_id='c1a11e4d-e77c-42a7-a1d7-73245cb4a42c'):
        await page.wait_for_timeout(500)
    
    async with testmu.step('Pausing briefly before confirming the badge/tag area', instruction_id='6439091c-071b-4574-a45b-c63bfe6d3430'):
        await page.wait_for_timeout(300)
    
    async with testmu.step('Confirming the visible category/language badge tags', instruction_id='14a792e9-cbfa-4e39-be74-b41d9a53003c'):
        await page.wait_for_timeout(200)
    
    async with testmu.step('PRIMARY: is the badge/tag area showing the category and languages tags visible/present on the page? answer true or false | HINTS: directly under the "Cucumber Skill" heading where chips like "BDD TESTING" and "JAVA" are displayed', instruction_id='6a32ed20-c7f3-4e34-aa7e-d0c095bc4098'):
        set_var('has_badge_tags_category_and_languages', await testmu.vision_query(page, "PRIMARY: is the badge/tag area showing the category and languages tags visible/present on the page? answer true or false | HINTS: directly under the \"Cucumber Skill\" heading where chips like \"BDD TESTING\" and \"JAVA\" are displayed", ""))
    
    async with testmu.step('PRIMARY: is a badge/tag with text "JAVA" present/visible? answer true or false | HINTS: directly under the "Cucumber Skill" heading in the row of rectangular chips', instruction_id='db4e5639-3720-4cf9-834d-16e3213e7265'):
        set_var('has_tag_java', await testmu.vision_query(page, "PRIMARY: is a badge/tag with text \"JAVA\" present/visible? answer true or false | HINTS: directly under the \"Cucumber Skill\" heading in the row of rectangular chips", ""))
    
    async with testmu.step('PRIMARY: is a badge/tag for the BDD category present/visible on the page? answer true or false | HINTS: directly under the "Cucumber Skill" heading in the row of chips, the BDD category appears as a chip labeled "BDD TESTING"', instruction_id='5536ea5b-571d-4a64-a4fc-d72bb109f6a1'):
        set_var('has_tag_bdd_category', await testmu.vision_query(page, "PRIMARY: is a badge/tag for the BDD category present/visible on the page? answer true or false | HINTS: directly under the \"Cucumber Skill\" heading in the row of chips, the BDD category appears as a chip labeled \"BDD TESTING\"", ""))
    
    async with testmu.step('Assertion check', instruction_id='75f10491-04fb-4279-bf89-af75dad77a5e'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Badge tags showing the category and languages are present', 'passed': True, 'operator': 'equals', 'transforms': ['strip', 'lowercase'], 'expected': 'true', 'extracted_value': '{{has_badge_tags_category_and_languages}}', 'store_key': 'has_badge_tags_category_and_languages', 'variable_refs': {'{{has_badge_tags_category_and_languages}}': 'true'}}, {'description': 'A badge/tag with text Java is present', 'passed': True, 'operator': 'equals', 'transforms': ['strip', 'lowercase'], 'expected': 'true', 'extracted_value': '{{has_tag_java}}', 'store_key': 'has_tag_java', 'variable_refs': {'{{has_tag_java}}': 'true'}}, {'description': 'A badge/tag for the BDD category is present', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{has_tag_bdd_category}}', 'store_key': 'has_tag_bdd_category', 'variable_refs': {'{{has_tag_bdd_category}}': 'true'}}], 'sub_checks': [{'description': 'Badge tags showing the category and languages are present', 'store_key': 'has_badge_tags_category_and_languages', 'expected_value': 'true', 'extracted_value': '{{has_badge_tags_category_and_languages}}', 'operator': 'equals', 'transforms': ['strip', 'lowercase']}, {'description': 'A badge/tag with text Java is present', 'store_key': 'has_tag_java', 'expected_value': 'true', 'extracted_value': '{{has_tag_java}}', 'operator': 'equals', 'transforms': ['strip', 'lowercase']}, {'description': 'A badge/tag for the BDD category is present', 'store_key': 'has_tag_bdd_category', 'expected_value': 'true', 'extracted_value': '{{has_tag_bdd_category}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': 'Verify badge tags showing the category and languages are present, including a tag with Java and a tag for the BDD category.'})
    
    async with testmu.step('PRIMARY: a "JAVA" badge/tag is visible beneath the skill title | HINTS: near the top under "Cucumber Skill" Always answer true/false, nothing else.', instruction_id='8e13e683-f093-4b73-b1d2-7f581943603e'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: a \"JAVA\" badge/tag is visible beneath the skill title | HINTS: near the top under \"Cucumber Skill\" Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='81488033-7ef5-4431-a997-b287e3f3da63'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': ['strip', 'lowercase'], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': ['strip', 'lowercase']}], 'composite_operator': 'and', 'claim': 'Verify badge tags showing the category and languages are present, including a tag with "Java" and a tag for the BDD category. Do not browse elsewhere.'})


if __name__ == "__main__":
    testmu.run(test)