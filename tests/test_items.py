from app.items import page


def test_first_page_has_ten_items():
    assert len(page(1)) == 10


def test_pages_do_not_overlap():
    assert page(1)[-1] != page(2)[0]
