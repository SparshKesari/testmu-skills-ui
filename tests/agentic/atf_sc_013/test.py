import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="a306f00d-3cbe-4f34-8d7d-0e0bffc1a6d4",
    name="Web || sparshktestmuai || TC-41",
    tc_id="TC-41",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"install_command_text_visible": "true"},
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
    async with testmu.step('Navigate to https://testmu-skills-ui.vercel.app/', instruction_id='842231e4-ade1-41d0-ba62-806bc997e0e8'):
        await page.goto("https://testmu-skills-ui.vercel.app/")
    
    async with testmu.step('PRIMARY: Is the exact install command text "npx skills add https://github.com/LambdaTest/agent-skills.git" visible anywhere on the page right now? Answer only true or false. | HINTS: look at the command/code snippet box below the hero section buttons.', instruction_id='70640462-e1ba-4f8d-9414-ea64a079fd7f'):
        set_var('install_command_text_visible', await testmu.vision_query(page, "PRIMARY: Is the exact install command text \"npx skills add https://github.com/LambdaTest/agent-skills.git\" visible anywhere on the page right now? Answer only true or false. | HINTS: look at the command/code snippet box below the hero section buttons.", ""))
    
    async with testmu.step('Assertion check', instruction_id='2c8a2a8e-b01a-47d1-95b6-8b210e5febe0'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Install command text npx skills add https://github.com/LambdaTest/agent-skills.git is visible on the page', 'passed': True, 'operator': 'equals', 'transforms': ['strip', 'lowercase'], 'expected': 'true', 'extracted_value': '{{install_command_text_visible}}', 'store_key': 'install_command_text_visible', 'variable_refs': {'{{install_command_text_visible}}': 'true'}}], 'sub_checks': [{'description': 'Install command text npx skills add https://github.com/LambdaTest/agent-skills.git is visible on the page', 'store_key': 'install_command_text_visible', 'expected_value': 'true', 'extracted_value': '{{install_command_text_visible}}', 'operator': 'equals', 'transforms': ['strip', 'lowercase']}], 'composite_operator': 'and', 'claim': 'Verify the install command text npx skills add https://github.com/LambdaTest/agent-skills.git is visible.'})


if __name__ == "__main__":
    testmu.run(test)