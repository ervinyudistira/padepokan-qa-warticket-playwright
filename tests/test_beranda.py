import re

import pytest
from playwright.sync_api import Page, expect


@pytest.mark.smoke
def test_judul_beranda(warticket: Page) -> None:
    # Modul 1: contoh test yang sudah hijau. Tambahkan test-mu di file baru di folder tests/.
    expect(warticket).to_have_title(re.compile("WarTicket"))


def test_buka_detail_konser(warticket: Page) -> None:
    warticket.get_by_test_id("konser-harmoni-nusantara").click()
    expect(warticket.get_by_role("heading", level=1)).to_have_text(
        "Konser Harmoni Nusantara 2026"
    )
