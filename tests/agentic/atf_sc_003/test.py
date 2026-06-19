import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="590b90f5-0c96-4df7-9292-d4631d8a9c20",
    name="Web || sparshktestmuai || TC-38",
    tc_id="TC-38",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"page_functional_after_specialchar_search": "true", "no_skill_cards_matching_specialchar_query": "true", "__cp_final": "true"},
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
    async with testmu.step('Navigate to https://testmu-skills-ui.vercel.app/', instruction_id='f483ee84-d53a-42ae-8684-308102c6764b'):
        await page.goto("https://testmu-skills-ui.vercel.app/")
    
    async with testmu.step('Clicking Scroll to skills list', instruction_id='c04c51cd-3b8c-4236-9cb8-9bbd6892fadd'):
        _loc_1 = page.locator("internal:role=button[name=\"Scroll to skills list\"i]")
        
        await _loc_1.click()
    
    async with testmu.step('Typing @#$%! into the Search skills field', instruction_id='b216a690-fb6d-44c4-a685-e7c3c88ed706'):
        element_0 = page.locator("internal:role=searchbox[name=\"Search skills...\"i]")
        
        await element_0.click()
        await element_0.fill("@#$%!")
    
    async with testmu.step('PRIMARY: whether the skills search UI remains functional after entering "@#$%!" (the Skills section with the search input and filters is still visible and not broken); answer true or false | HINTS: look at the /SKILLS section near the bottom where the search box and dropdown filters appear', instruction_id='ae5dcbc6-cddb-494d-b877-c892c9715ac7'):
        set_var('page_functional_after_specialchar_search', await testmu.vision_query(page, "PRIMARY: whether the skills search UI remains functional after entering \"@#$%!\" (the Skills section with the search input and filters is still visible and not broken); answer true or false | HINTS: look at the /SKILLS section near the bottom where the search box and dropdown filters appear", ""))
    
    async with testmu.step('PRIMARY: whether no skill cards/results matching the query "@#$%!" are shown (e.g., results count shows 0 skills and there are no visible skill cards); answer true or false | HINTS: look in the /SKILLS section below the "Search skills..." input and near any results grid/list', instruction_id='06be7fa1-8667-40b2-9d2e-9b7bd196b96e'):
        set_var('no_skill_cards_matching_specialchar_query', await testmu.vision_query(page, "PRIMARY: whether no skill cards/results matching the query \"@#$%!\" are shown (e.g., results count shows 0 skills and there are no visible skill cards); answer true or false | HINTS: look in the /SKILLS section below the \"Search skills...\" input and near any results grid/list", ""))
    
    async with testmu.step('Assertion check', instruction_id='170808e4-d886-4d44-b450-b701b4f9486f'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Page remains functional after typing @#$%! into the Search skills input', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{page_functional_after_specialchar_search}}', 'store_key': 'page_functional_after_specialchar_search', 'variable_refs': {'{{page_functional_after_specialchar_search}}': 'true'}}, {'description': 'No skill cards matching the query @#$%! are shown', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{no_skill_cards_matching_specialchar_query}}', 'store_key': 'no_skill_cards_matching_specialchar_query', 'variable_refs': {'{{no_skill_cards_matching_specialchar_query}}': 'true'}}], 'sub_checks': [{'description': 'Page remains functional after typing @#$%! into the Search skills input', 'store_key': 'page_functional_after_specialchar_search', 'expected_value': 'true', 'extracted_value': '{{page_functional_after_specialchar_search}}', 'operator': 'equals', 'transforms': []}, {'description': 'No skill cards matching the query @#$%! are shown', 'store_key': 'no_skill_cards_matching_specialchar_query', 'expected_value': 'true', 'extracted_value': '{{no_skill_cards_matching_specialchar_query}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': 'Verify the page remains functional and no skill cards matching the query are shown.'})
    
    async with testmu.step('PRIMARY: an empty-results indicator showing no skills is visible | HINTS: under the Skills search area Always answer true/false, nothing else.', instruction_id='fcdf56ae-91fe-40a0-bac6-2979e7a817fe'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: an empty-results indicator showing no skills is visible | HINTS: under the Skills search area Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='06d7cefe-a272-48e8-abca-b7e61fae1f71'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': 'Type "@#$%!" into the input with placeholder "Search skills...". Verify the page remains functional and no skill cards matching the query are shown. Do not browse elsewhere.'})


if __name__ == "__main__":
    testmu.run(test)