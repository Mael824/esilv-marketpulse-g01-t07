import pytest

from analytics import (
    align_series,
    calculate_base_100,
    calculate_period_return,
    calculate_relative_performance,
)


def test_align_series_nominal():
    instrument = [{"date": "2026-09-01", "close": 100}]
    benchmark = [{"date": "2026-09-01", "close": 200}]

    assert align_series(instrument, benchmark) == (instrument, benchmark)


def test_calculate_period_return_known_value():
    prices = [{"close": 100}, {"close": 110}]

    assert calculate_period_return(prices) == pytest.approx(10.0)


def test_calculate_base_100_single_element():
    prices = [{"date": "2026-09-01", "ticker": "AAPL", "close": 250}]

    assert calculate_base_100(prices)[0]["value"] == pytest.approx(100.0)


def test_calculate_period_return_zero_price():
    prices = [{"close": 0}, {"close": 110}]

    with pytest.raises(ZeroDivisionError):
        calculate_period_return(prices)


def test_calculate_relative_performance():
    assert calculate_relative_performance(10.0, 4.0) == pytest.approx(6.0)


def test_calculate_average_close():
    from analytics import calculate_average_close

    prices = [{"close": 100}, {"close": 120}]
    assert calculate_average_close(prices) == pytest.approx(110.0)


def test_calculate_average_close_single_element():
    from analytics import calculate_average_close

    prices = [{"close": 100}]
    assert calculate_average_close(prices) == pytest.approx(100.0)


def test_calculate_average_close_empty():
    from analytics import calculate_average_close

    with pytest.raises(ValueError):
        calculate_average_close([])


def test_align_series_no_common_dates():
    instrument = [{"date": "2026-09-01", "close": 100}]
    benchmark = [{"date": "2026-09-02", "close": 200}]

    assert align_series(instrument, benchmark) == ([], [])


def test_calculate_period_return_negative():
    prices = [{"close": 100}, {"close": 80}]

    assert calculate_period_return(prices) == pytest.approx(-20.0)


def test_calculate_base_100_multiple_elements():
    prices = [
        {"date": "2026-09-01", "ticker": "AAPL", "close": 100},
        {"date": "2026-09-02", "ticker": "AAPL", "close": 120},
    ]

    result = calculate_base_100(prices)

    assert result[1]["value"] == pytest.approx(120.0)


def test_calculate_period_return_empty():
    with pytest.raises(IndexError):
        calculate_period_return([])
