from csv_filter.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_174ba3():
    raw = [" nord ", "quartz\n", "  ", "cache"]
    assert process_data(raw) == ["nord", "quartz", "cache"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == ";"
    assert run_diagnostic(verbose=False) == 0
