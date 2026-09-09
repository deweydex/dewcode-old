"""Exercise the real SQLite and output helpers used in learner experiments."""
import sqlite3
import pytest
from assets import tutorial_tools as runtime


@pytest.fixture
def output(monkeypatch):
    sink = runtime._RecordingSink()
    monkeypatch.setattr(runtime, '_current', runtime._CellContext('experiment', sink))
    return sink


def test_query_parameters_and_display_keep_text_as_data(output):
    with sqlite3.connect(':memory:') as db:
        db.execute('CREATE TABLE notes (text TEXT)')
        db.execute('INSERT INTO notes VALUES (?)', ('<tag>; a question',))
        frame = runtime.run_query(db, 'SELECT text FROM notes WHERE text = ?', ('<tag>; a question',))
    assert frame.iloc[0, 0] == '<tag>; a question'
    assert '&lt;tag&gt;' in output.html
    assert '<tag>' not in output.html


def test_sql_cell_keeps_quoted_semicolons_and_final_query(output):
    with sqlite3.connect(':memory:') as db:
        frame = runtime._run_sql_cell(db, "CREATE TABLE notes (text); INSERT INTO notes VALUES ('what; next?'); SELECT text FROM notes; -- keep our observation\n")
    assert frame.iloc[0, 0] == 'what; next?'
    assert output.html.count('<table') == 1


def test_sql_cell_keeps_trigger_statements_together(output):
    with sqlite3.connect(':memory:') as db:
        frame = runtime._run_sql_cell(db, '''
            CREATE TABLE readings (value INTEGER);
            CREATE TABLE audit (value INTEGER);
            CREATE TRIGGER record_reading AFTER INSERT ON readings BEGIN
              INSERT INTO audit VALUES (new.value);
              INSERT INTO audit VALUES (new.value + 1);
            END;
            INSERT INTO readings VALUES (4);
            SELECT value FROM audit ORDER BY value;
        ''')
    assert frame['value'].tolist() == [4, 5]


def test_feedback_allows_rounding_but_reports_a_real_difference(output):
    assert runtime.check(0.1 + 0.2, 0.3)
    assert not runtime.check(0.4, 0.3)
    assert '0.4' in output.html and '0.3' in output.html
