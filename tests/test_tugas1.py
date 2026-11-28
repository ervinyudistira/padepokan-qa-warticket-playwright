import re

from playwright.sync_api import Page, expect


def test_alur_pembelian_tiket(warticket: Page) -> None:

    # Login website Padepokan QA.
    login_link = warticket.get_by_role("link", name="Masuk", exact=True)
    expect(login_link).to_be_visible()
    login_link.click()
    expect(warticket.get_by_role("heading", name="Masuk", exact=True)).to_be_visible()
    warticket.get_by_label("Email").first.fill("budi@warticket.test")
    warticket.get_by_label("Kata sandi").first.fill("Budi12345")
    warticket.get_by_role("button", name="Masuk", exact=True).click()
    expect(warticket.get_by_text("Budi", exact=True)).to_be_visible()

    # detail Konser Harmoni Nusantara 2026.
    warticket.get_by_test_id("konser-harmoni-nusantara").click()
    expect(warticket.get_by_role("heading", level=1)).to_have_text(
        "Konser Harmoni Nusantara 2026"
    )

    # Pilih CAT 3 dan 2 tiket.
    warticket.get_by_text("CAT 3", exact=True).click()
    warticket.get_by_label("Jumlah Tiket").fill("2")

    # Verifikasi totalnya 1.5 juta.
    expect(warticket.get_by_test_id("txtCheckoutTotal")).to_have_text("Rp1.500.000")

    # Checkout dan buka daftar Pesanan Saya.
    warticket.get_by_role("button", name="Checkout", exact=True).click()
    expect(warticket.get_by_text(re.compile("berhasil dibuat"))).to_be_visible()
    warticket.get_by_role("link", name="Pesanan Saya", exact=True).click()

    # Verifikasi status "Menunggu Pembayaran".
    expect(warticket.get_by_test_id("badgeOrderStatus").first).to_have_text(
        "Menunggu Pembayaran"
    )