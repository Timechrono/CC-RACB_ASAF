import asyncio
from playwright.async_api import async_playwright

URL_RACINE = "https://cc-racbasaf-wqsfbjpl47htwvpqu9ekwc.streamlit.app/"

async def reveiller_le_serveur():
    async with async_playwright() as p:
        print("[Gardien Cloud] Lancement du navigateur...")
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
        )
        page = await context.new_page()
        
        print(f"[Gardien Cloud] Navigation vers : {URL_RACINE}")
        await page.goto(URL_RACINE, wait_until="domcontentloaded", timeout=60000)
        await asyncio.sleep(15)
        
        bouton_trouve = False
        # Vérifie la page principale ET tous les iframes intégrés
        for frame in page.frames:
            try:
                bouton = frame.get_by_role("button", name="Yes, get this app back up!")
                if await bouton.is_visible():
                    print("[Gardien Cloud] Écran d'hibernation détecté ! Clic sur le réveil...")
                    await bouton.click()
                    bouton_trouve = True
                    print("[Gardien Cloud] Amorçage du serveur (attente 60s)...")
                    await asyncio.sleep(60)
                    break
            except Exception:
                continue

        if not bouton_trouve:
            print("[Gardien Cloud] Aucun écran de veille détecté. L'application est active.")
            await asyncio.sleep(10)
            
        await browser.close()

if __name__ == "__main__":
    asyncio.run(reveiller_le_serveur())
