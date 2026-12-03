# Assignment 4 Submission (group 14) – Agentic LLM Course 

## Repository Contents

This repository contains the simulation files, execution logs, analysis outputs, and supporting materials for Exercises 1–4.

## 1. Directory Structure

```text
├── simulations/
│   └── Simulation files for each exercise (1–4)
│
├── simulations.zip
│   └── Compressed archive containing simulations for Exercises 1–3
│
├── output_analysis/
│   ├── Valence plots
│   ├── LLM failure statistics (CSV files)
│   ├── Valence analysis (CSV files)
│   └── Selected thought and chat excerpts
│
├── logs/
│   └── Execution logs for each simulation run
│
├── ex4_plans/
│   ├── Old planning prompts
│   └── New planning prompts
│
├── analyzer.py
│   └── Script used to generate analysis outputs for Exercises 2 and 3
│
└── answer_template.md / answer_template.pdf
    └── Assignment report
```

## 2. Simulations

The `simulations/` directory contains the simulation files for each of the four exercises (Exercises 1–4).

Additionally, `simulations.zip` provides a compressed archive of the simulation files for Exercises 1–3.

## 3. Execution Logs

The `logs/` directory contains the logs generated during the individual simulation runs.

Each simulation log folder follows the same naming convention as its corresponding simulation run, allowing the logs to be matched to the respective simulation configurations and analysis outputs.

## 4. Analysis Outputs

The `output_analysis/` directory contains the results and supporting materials generated from the simulation runs, including:

- Valence plots.
- LLM failure statistics in CSV format.
- Valence analysis data in CSV format.
- Selected thought and chat excerpts for qualitative analysis.

## 5. Reproducing the Analysis (Exercises 2 and 3)

The `analyzer.py` script is used to generate the analysis files for Exercises 2 and 3.

To execute the script, the following steps are required:

1. Clone the [Agentic LLM Course Exercises repository](https://github.com/DorotaMoravcikova/agentic-llm-course-excercises) and navigate to the `course/` directory.
2. Copy `analyzer.py` into the root directory of the cloned course repository.
3. In `analyzer.py`, locate the simulation configuration class and update the simulation file path to point to the desired simulation run. The run name must match the corresponding simulation configuration.
4. Specify the desired output directory where the generated analysis files should be stored.
5. Execute the script.

The script will generate the corresponding analysis outputs, including the files presented in the `output_analysis/` directory.

**Note:** The simulation run name and file paths must be configured correctly before executing the script.

## 6. Exercise 4 – Planning Prompts

The `ex4_plans/` directory contains the planning prompts used for Exercise 4, including both the original (old) and modified (new) versions.

These files are provided to facilitate comparison between the two planning approaches.

## 7. Assignment Report

The assignment report is provided in two formats:

- `answer_template.md` – Markdown version of the report.
- `answer_template.pdf` – PDF version of the report.

The report presents the assignment responses, findings, and relevant analysis.


