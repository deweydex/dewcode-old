"""Guard failures that would interrupt reading, running, or choosing a lesson."""
from pathlib import Path
import json
import shutil
import sqlite3
import subprocess
import pytest
import build
from dev.check_site import check_site
from dev.check_doc_links import problems_in


@pytest.fixture(scope='module')
def lessons():
    return build.versions_of([build.load(p) for p in build.TUTORIALS.rglob('*.md')])


def test_current_lessons_have_resolvable_links_and_series(lessons):
    registry = {(t.module, t.slug): t for t in lessons if t.is_default}
    groups = build.series_of(lessons)
    build.check_series_order(groups)
    for lesson in lessons:
        build.resolve_links(lesson, registry)
        build.check_alt_text(lesson)
        build.check_folds(lesson)


def test_homepage_keeps_every_lesson_reachable_without_scripts(lessons):
    groups = build.series_of(lessons)
    page = build.render_index(groups)
    assert '<details class="dl-route-lessons">' in page
    assert '<details class="dl-route-lessons" open' not in page
    for members in groups.values():
        for lesson in members:
            assert f'href="{lesson.out_path.relative_to(build.OUT).as_posix()}"' in page


def test_new_series_has_a_route_without_catalogue_copy(lessons, monkeypatch, tmp_path):
    monkeypatch.setattr(build, 'TUTORIALS', tmp_path)
    lesson = next(t for t in lessons if t.is_default and not t.is_practice)
    monkeypatch.setitem(lesson.meta, 'module', 'new-module')
    monkeypatch.setitem(lesson.meta, 'series', 'new-series')
    page = build.render_index({('new-module', 'new-series'): [lesson]})
    assert 'new-series' in page
    assert lesson.out_path.relative_to(build.OUT).as_posix() in page


def test_duplicate_cell_ids_cannot_overwrite_saved_work():
    source = '```python exec\nid: same\n1\n```\n\n```python exec\nid: same\n2\n```'
    with pytest.raises(build.BuildError, match='share the id'):
        build.extract_blocks(source, build.ROOT / 'example.md')


def test_sql_fence_cannot_silently_become_a_python_cell():
    with pytest.raises(build.BuildError, match='run_query'):
        build.extract_blocks('```sql exec\nid: query\nSELECT 1;\n```', build.ROOT / 'example.md')


def test_shared_table_matches_worked_answers():
    namespace = {}
    exec((build.SETUP / 'load_readings.py').read_text(), namespace)
    readings = namespace['readings']
    assert readings.shape == (4, 3)
    assert readings['morning'].mean() == pytest.approx(10.85)
    assert readings['evening'].mean() == pytest.approx(13.875)
    assert readings.loc[readings['evening'] > 14, 'site'].tolist() == ['Cork', 'Wexford']
    assert (readings['evening'] - readings['morning']).tolist() == pytest.approx([3.4, 3.5, 2.3, 2.9])
    with sqlite3.connect(':memory:') as db:
        readings.to_sql('readings', db, index=False)
        assert db.execute('SELECT site FROM readings WHERE evening > 14').fetchall() == [('Cork',), ('Wexford',)]


def test_site_checker_catches_broken_destinations_and_anchors(tmp_path):
    (tmp_path / 'index.html').write_text('<a href="lesson.html#missing">Lesson</a><img src="missing.png">')
    (tmp_path / 'lesson.html').write_text('<h1 id="present">Lesson</h1>')
    failures = check_site(tmp_path)
    assert any('missing anchor' in f for f in failures)
    assert any('missing.png' in f for f in failures)


def test_document_checker_distinguishes_links_from_example_paths(tmp_path):
    doc = tmp_path / 'guide.md'
    doc.write_text('```markdown\n[example](not-created.md)\n```\n[real](missing.md)\n')
    assert len(problems_in(doc)) == 1


def test_package_typo_fails_before_a_learner_opens_the_page():
    source = (build.TUTORIALS / 'computational-methods/working-with-tables/working-with-tables.md').read_text()
    with pytest.raises(build.BuildError, match='packages must be a list'):
        build.split_frontmatter(source.replace('packages: [sqlite3]', 'packages: sqlite3'), build.ROOT / 'example.md')


def test_object_lessons_are_reachable_under_computing(lessons):
    facets = build.tutorial_facets(lessons)
    assert 'computing' in facets[('fundamentals-of-oop', 'objects-and-classes')]['subjects']


def test_workspace_reads_the_catalogue_the_builder_produces(lessons, tmp_path):
    # Python writes the real data; JavaScript must turn it into searchable
    # entries and readable lesson names. Neither half alone proves that works.
    node = shutil.which('node')
    if node is None:
        pytest.skip('Node is needed for the workspace glossary regression test')
    catalogue = tmp_path / 'reference-index.json'
    catalogue.write_text(json.dumps(build.reference_catalogue(lessons)))
    subprocess.run([node, str(build.ROOT / 'tests/check_reference_runtime.mjs'),
                    str(catalogue)], check=True, capture_output=True, text=True)
