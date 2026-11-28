
from currency import inr_to_usd

def test_inr_to_usd():
    assert inr_to_usd(980) == 10
    assert inr_to_usd(490) == 5
    assert inr_to_usd(98) == 1
