from playwright.sync_api import Page, expect


def test_login_data_valid(warticket: Page) -> None:
    # Login website Padepokan QA.
    login_link = warticket.get_by_role("link", name="Masuk", exact=True)
    expect(login_link).to_be_visible()
    login_link.click()

    # Form Login.
    expect(warticket.get_by_role("heading", name="Masuk", exact=True)).to_be_visible()
    expect(warticket.get_by_role("heading", name="Masuk ke WarTicket")).to_be_visible()
    expect(warticket.get_by_label("Email").first).to_be_visible()
    expect(warticket.get_by_label("Kata sandi").first).to_be_visible()
    expect(warticket.get_by_role("button", name="Masuk", exact=True)).to_be_visible()

    # Akun Valid Budi.
    warticket.get_by_label("Email").first.fill("budi@warticket.test")
    warticket.get_by_label("Kata sandi").first.fill("Budi12345")
    warticket.get_by_role("button", name="Masuk", exact=True).click()

    # Berhasil Login.
    expect(warticket.get_by_text("Budi", exact=True)).to_be_visible()