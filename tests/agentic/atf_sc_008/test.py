import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="49733e2f-10f9-4da6-9fce-82a071f06ed2",
    name="Web || sparshktestmuai || TC-51",
    tc_id="TC-51",
    network=os.getenv("NETWORK", "false").lower() == "true",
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
    async with testmu.step('Navigate to https://testmu-skills-ui.vercel.app/skills/playwright-skill', instruction_id='03782e63-d487-44be-9084-cb36cdf7cc6c'):
        await page.goto("https://testmu-skills-ui.vercel.app/skills/playwright-skill")
    
    async with testmu.step('Clicking the Scroll to skills list button', instruction_id='3f3c11d8-2ee8-411e-b769-bd89c9185735'):
        _loc_1 = page.locator("internal:role=button[name=\"Scroll to skills list\"i]")
        
        await _loc_1.click()
    
    async with testmu.step('PRIMARY: Playwright Skill card/link; role=link; text="Playwright Skill" | HINTS: in the skills grid near top row, right column', instruction_id='831c65f5-7146-4535-b28b-245ca68051d3'):
        coords = await testmu.get_vision_coordinates(page, 'PRIMARY: Playwright Skill card/link; role=link; text="Playwright Skill" | HINTS: in the skills grid near top row, right column', "click", 1332, 295)
        await page.mouse.click(coords['x'], coords['y'])
        
    
    async with testmu.step('Typing Playwright into the skills search box', instruction_id='b6108419-a63a-49d7-a638-359993d88677'):
        element_0 = page.locator("internal:role=searchbox[name=\"Search skills...\"i]")
        
        await element_0.click()
        await element_0.fill("Playwright")
    
    async with testmu.step('PRIMARY: Playwright Skill card/link; role=link; text="Playwright Skill" | HINTS: in the skills results grid below the search box, left column', instruction_id='ee85d751-55d9-4c45-9bd3-2163ca5a70b7'):
        coords = await testmu.get_vision_coordinates(page, 'PRIMARY: Playwright Skill card/link; role=link; text="Playwright Skill" | HINTS: in the skills results grid below the search box, left column', "click", 576, 612)
        await page.mouse.click(coords['x'], coords['y'])
        
    
    async with testmu.step('PRIMARY: Playwright Skill card; role=link; text="Playwright Skill" | HINTS: in the skills grid, top row right card', instruction_id='e7cae690-ceb9-47e0-95c4-a8018aa1a268'):
        coords = await testmu.get_vision_coordinates(page, 'PRIMARY: Playwright Skill card; role=link; text="Playwright Skill" | HINTS: in the skills grid, top row right card', "click", 1334, 611)
        await page.mouse.click(coords['x'], coords['y'])
        
    
    async with testmu.step('PRIMARY: Documentation tab/link; role=tab; text="DOCUMENTATION" | HINTS: horizontal tab row below the command copy box, between OVERVIEW and PLAYBOOK', instruction_id='f2f30b23-3253-43ec-90da-78c25bfcf513'):
        coords = await testmu.get_vision_coordinates(page, 'PRIMARY: Documentation tab/link; role=tab; text="DOCUMENTATION" | HINTS: horizontal tab row below the command copy box, between OVERVIEW and PLAYBOOK', "click", 654, 433)
        await page.mouse.click(coords['x'], coords['y'])
        
    
    async with testmu.step('Typing Playwright in the skills search box', instruction_id='5d3a263d-d12d-411f-93fa-71421a752c69'):
        element_1 = page.locator("internal:role=searchbox[name=\"Search skills...\"i]")
        
        await element_1.click()
        await element_1.fill("Playwright")
    
    async with testmu.step('PRIMARY: Playwright Skill result card/link; role=link; text="Playwright Skill" | HINTS: first result card under the search box in the skills grid', instruction_id='0d19439f-4fb1-49aa-b5d1-99f5f3e93a24'):
        coords = await testmu.get_vision_coordinates(page, 'PRIMARY: Playwright Skill result card/link; role=link; text="Playwright Skill" | HINTS: first result card under the search box in the skills grid', "click", 579, 611)
        await page.mouse.click(coords['x'], coords['y'])
        


if __name__ == "__main__":
    testmu.run(test)