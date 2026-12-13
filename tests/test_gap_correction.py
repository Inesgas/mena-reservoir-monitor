import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from gap_correction import corrected_area, shoreline_class  # noqa: E402


def test_fully_seen_month_is_unchanged():
    hw = [[20, 50.0], [12, 30.0]]
    assert corrected_area(80.0, hw, [], 10) == 80.0


def test_unseen_pixels_above_the_shoreline_are_filled():
    # water seen down to occurrence class 10 (50-55%); unseen pixels in classes 16 and 20 are water,
    # those in class 4 (dry most of the time) are not
    hw = [[20, 40.0], [15, 30.0], [10, 30.0]]
    hu = [[20, 10.0], [16, 5.0], [4, 7.0]]
    assert shoreline_class(hw, 10) == 10
    assert corrected_area(100.0, hw, hu, 10) == 115.0


def test_rarely_wet_pixels_are_never_filled():
    hw = [[0, 3.0], [20, 10.0]]
    hu = [[0, 50.0]]
    assert corrected_area(13.0, hw, hu, 5) == 13.0


def test_month_without_water_is_left_alone():
    assert corrected_area(0.0, [], [[20, 4.0]], 10) == 0.0
