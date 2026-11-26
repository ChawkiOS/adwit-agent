import pytest

from adwit_agent import load_taxonomy, score_app


def test_taxonomy_loads_and_has_expected_categories():
    tax = load_taxonomy()
    assert tax.version == "0.1"
    for cid in ["gambling", "sexualized", "dating", "scam", "violence",
                "manipulative_purchase", "disguised_ad", "ok"]:
        assert cid in tax.ids
    assert tax.severity_score("gambling") == 3
    assert tax.severity_score("ok") == 0


def test_score_all_ok_is_zero():
    s = score_app("com.example.puzzle", ["ok"] * 30)
    assert s.risk == 0 and s.label == "low risk"


def test_score_all_high_is_hundred():
    s = score_app("com.example.slots", ["gambling"] * 30)
    assert s.risk == 100 and s.label == "high risk"


def test_mixed_score():
    # 6 gambling (3) + 24 ok (0) over 30 ads -> 18 / 90 = 20
    s = score_app("com.example.mixed", ["gambling"] * 6 + ["ok"] * 24)
    assert s.risk == 20 and s.label == "some risk"
    assert s.by_category == {"gambling": 6, "ok": 24}


def test_too_few_ads_gives_no_score():
    s = score_app("com.example.rare", ["gambling"] * 5)
    assert s.risk is None and s.label == "not enough data"


def test_unknown_category_raises():
    with pytest.raises(KeyError):
        score_app("com.example.bad", ["casino"] * 30)
