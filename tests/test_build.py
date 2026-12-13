import io
import zipfile

import nbformat
import pytest
from nbclient import NotebookClient
from pptx import Presentation

from lecture2lab.build import EXAMPLE, build, choose, extract
from lecture2lab.units import UNITS


def test_real_pptx_and_outline_map_to_different_labs():
    p = Presentation()
    slide = p.slides.add_slide(p.slide_layouts[1])
    slide.shapes.title.text = "Time series leakage"
    out = io.BytesIO()
    p.save(out)
    assert choose(extract("slides.pptx", out.getvalue())) == ["split"]
    assert set(choose(EXAMPLE)) == {"median", "metrics"}
    with pytest.raises(ValueError, match="No supported"):
        choose("History of painting")


def test_reference_notebook_passes_shipped_grading_cells_and_student_has_no_answers():
    with zipfile.ZipFile(io.BytesIO(build(list(UNITS)))) as z:
        student = nbformat.reads(z.read("student/lab.ipynb").decode(), as_version=4)
        solution = nbformat.reads(
            z.read("instructor/solutions.ipynb").decode(), as_version=4
        )
        student_cells = [c for c in student.cells if c.cell_type == "code"]
        assert all(
            "NotImplementedError" in c.source
            for c in student_cells
            if c.metadata.nbgrader.solution
        )
        assert len({c.metadata.nbgrader.grade_id for c in student_cells}) == 2 * len(
            UNITS
        )
        executed = NotebookClient(solution, timeout=30, kernel_name="python3").execute()
        assert all(
            c.execution_count is not None
            for c in executed.cells
            if c.cell_type == "code"
        )
        assert (
            "student/quiz.md" in z.namelist()
            and "instructor/quiz-key.md" in z.namelist()
        )


def test_hosted_opt_in_and_empty_sources(monkeypatch):
    monkeypatch.setenv("LAB_MODEL", "openai/example")
    monkeypatch.delenv("LAB_ALLOW_HOSTED", raising=False)
    with pytest.raises(ValueError, match="opt-ins"):
        choose(EXAMPLE, True, True)
    with pytest.raises(ValueError):
        extract("slides.pdf", b"")


def test_confusion_matrix_quiz_and_key():
    keys = choose("Reading a confusion matrix")
    assert keys == ["confusion"]
    with zipfile.ZipFile(io.BytesIO(build(keys))) as z:
        assert b"genuine message" in z.read("student/quiz.md")
        assert b"FP increases" in z.read("instructor/quiz-key.md")
