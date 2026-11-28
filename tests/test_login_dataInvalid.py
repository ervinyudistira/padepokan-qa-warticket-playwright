from playwright.sync_api import Page, expect


def test_invalid_password(warticket: Page) -> None:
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

    # Masukkan ID dan Password Invalid.
    warticket.get_by_label("Email").first.fill("budi@warticket.test")
    warticket.get_by_label("Kata sandi").first.fill("ikancucut")
    warticket.get_by_role("button", name="Masuk", exact=True).click()

    # Verifikasi Error
    expect(warticket.get_by_test_id("txtLoginError")).to_be_visible()