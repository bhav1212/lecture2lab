# Lecture to Lab

![Status: alpha](https://img.shields.io/badge/status-alpha-205782)

Build a graded Jupyter lab from a data science outline, PDF or PowerPoint, with separate student and instructor materials.

![Working example showing the generated learning objectives and ZIP download](docs/demo.png)

## The problem

A generated exercise is little use if the reference answer fails its own tests or the answer is left in the student notebook. This tool selects topic-aligned teaching units, packages them separately, and executes the reference notebook against the shipped grading cells in CI.

## Features

Local slide text extraction; learning objectives matched to the input; explanations, exercises, nbgrader-style metadata and visible assertion cells; separate solutions, quiz and answer key in one ZIP. The initial catalogue covers robust summaries, chronological splits, classification metrics and least-squares slope. Unsupported topics produce an explicit message, not an unrelated lab.

## Quickstart

```sh
git clone https://github.com/bhav1212/lecture2lab.git
cd lecture2lab
uv run --locked streamlit run app.py
```

With [uv](https://docs.astral.sh/uv/) installed, open <http://127.0.0.1:8501>, click **Run example**, then **Download lab ZIP**. Give learners only `student/`. Open `lab.ipynb` in Jupyter or a notebook editor, implement the function and run the following assertion cell. The reference notebook passes all checks without network access or third-party numerical libraries.

## Configuration and privacy

Generation works offline without an LLM. Provide an outline, text PDF or PPTX (15 MB, 100 pages/slides). Image-only slides need OCR first. Teaching units are original; uploaded slides, images and speaker notes are not redistributed in the ZIP. Use material you have permission to process. The app does not run code from lectures or submissions.

Optional: run local Ollama with `llama3.2`, launch `uv run --extra model streamlit run app.py`, and select model-assisted matching. LiteLLM's `LAB_MODEL` can be changed in `.env`. Hosted providers require their own key, `LAB_ALLOW_HOSTED=true` and explicit UI consent; text excerpts leave the machine and may incur costs. The model can select only validated unit IDs; its output is never executed as code.

## Architecture

```mermaid
flowchart LR
  Slides[Slide text / outline] --> Objectives[Objective matching]
  Objectives --> Units[Reviewed teaching units]
  Units --> Student[Student exercises and checks]
  Units --> Instructor[Solutions and answer key]
  Student --> ZIP
  Instructor --> ZIP
```

## Roadmap

More reviewed teaching units, difficulty bands, and full nbgrader-course integration. Current assertions give local feedback; this is not a service for running untrusted submissions.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Every new unit should teach a concrete skill and pass its own grading cells.

## License

[MIT](LICENSE).
