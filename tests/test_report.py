from app.report import format_report


def test_format_report_exact():
    stats = {"count": 2, "mean": 5.0, "min": 1.0, "max": 9.0}
    expected = (
        "Metrics summary\n"
        "--------------\n"
        "count: 2\n"
        "mean: 5.0\n"
        "min: 1.0\n"
        "max: 9.0\n"
    )
    assert format_report(stats) == expected
