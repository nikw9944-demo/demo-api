from app.items import page


def test_first_page_has_ten_items():
    assert len(page(1)) == 10
