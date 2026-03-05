# Clara Answers – Automation Pipeline (Zero Cost)

## Overview

This project simulates part of Clara’s onboarding workflow. The goal is to take transcripts from calls and convert them into a structured AI agent configuration.

The system processes two types of conversations:

Demo call transcript → generates an initial configuration (**v1**)
Onboarding call transcript → updates that configuration (**v2**)

So the overall flow looks like this:

Conversation → structured extraction → versioned agent configuration

Everything runs locally and doesn't rely on paid APIs.

---

## Key Characteristics

* Runs completely locally (no external APIs required)
* Supports batch processing
* Keeps track of configuration versions
* Logs every change between versions
* Handles missing information safely
* Includes a small dashboard to inspect results

---

# How the Pipeline Works

## Pipeline A – Demo → v1

The demo transcript is used to generate the first version of the configuration.

Steps:

1. Read the demo transcript
2. Extract structured account details
3. Generate `account_memo.json`
4. Generate `agent_spec.json`
5. Store everything under the v1 folder

Output location:

```
/outputs/accounts/<account_id>/v1/
```

---

## Pipeline B – Onboarding → v2

The onboarding transcript updates the existing configuration.

Steps:

1. Read onboarding transcript
2. Load the existing v1 memo
3. Extract updated information
4. Apply field-level updates
5. Log changes in `changes.json`
6. Generate updated `agent_spec.json`

Output location:

```
/outputs/accounts/<account_id>/v2/
```

Important behavior:

* v1 is never modified
* only confirmed updates are applied
* every change is recorded

---

# Folder Structure

```
clara-pipeline/
│
├── dataset/
│   ├── demo_<account>.txt
│   └── onboarding_<account>.txt
│
├── outputs/
│   └── accounts/
│       └── <account_id>/
│           ├── v1/
│           │   ├── account_memo.json
│           │   └── agent_spec.json
│           ├── v2/
│           │   ├── account_memo.json
│           │   └── agent_spec.json
│           └── changes.json
│
├── scripts/
│   ├── extractor.py
│   ├── agent_generator.py
│   ├── update_from_onboarding.py
│   ├── diff_viewer.py
│   ├── run_pipeline.py
│   └── metrics.py
│
├── dashboard.py
│
├── workflows/
│   └── workflow_export.json
│
└── README.md
```

---

# Running the Project

## 1. Add transcripts

Place transcript files inside the `dataset` folder.

File naming format:

```
demo_<account_id>.txt
onboarding_<account_id>.txt
```

Example:

```
demo_clinicA.txt
onboarding_clinicA.txt
```

---

## 2. Run the pipeline

Go to the `scripts` folder and run:

```
python run_pipeline.py
```

This will:

* generate all v1 configurations
* generate v2 updates
* create change logs
* regenerate the agent specifications

---

## 3. Compare versions

To see what changed for a specific account:

```
python diff_viewer.py <account_id>
```

Example:

```
python diff_viewer.py clinicA
```

---

## 4. View summary metrics

You can also check pipeline stats with:

```
python metrics.py
```

This prints things like:

* total accounts processed
* number of changes logged

---

# Dashboard (Streamlit)

A small Streamlit dashboard is included to make it easier to inspect outputs.

Instead of opening JSON files manually, the dashboard lets you:

* choose an account
* compare v1 and v2 configurations
* view logged changes
* see basic pipeline metrics

---

## Running the dashboard

Install Streamlit if it's not already installed:

```
pip install streamlit
```

Then start the dashboard:

```
python -m streamlit run dashboard.py
```

It will open automatically in your browser at:

```
http://localhost:8501
```

---

## What the dashboard shows

The dashboard has a few simple sections:

**Account selector**

Choose any processed account.

**Version comparison**

Shows v1 and v2 account data side-by-side.

**Changes viewer**

Displays the contents of `changes.json` so it's easy to see what was updated.

**Metrics**

Shows simple stats like how many accounts were processed and how many updates were logged.

---

# Extraction Rules

The extraction step uses simple rule-based logic.

* no external APIs are used
* missing information is not guessed
* unclear details are placed under `questions_or_unknowns`

This keeps the system safe when transcripts are incomplete.

---

# Agent Prompt Design

Each generated agent includes two flows.

### Business hours

1. Greeting
2. Ask purpose of the call
3. Collect name and phone number
4. Route or transfer the call
5. Transfer fallback
6. Ask if anything else is needed
7. Close the conversation

### After hours

1. Greeting
2. Ask if the call is an emergency
3. If emergency → collect name, phone number, and address
4. Attempt transfer
5. If not emergency → collect message details
6. Close conversation

The prompt avoids:

* exposing internal tools
* asking unnecessary questions
* breaking transfer rules

---

# Versioning Strategy

v1 is generated only from the demo call.

v2 is generated using onboarding information.

All updates are recorded in `changes.json`.

Key idea:

* v1 stays unchanged
* updates are applied at the field level
* every modification is logged

---

# Orchestration

The file:

```
/workflows/workflow_export.json
```

describes the processing steps and pipeline structure.

It acts like a simple orchestration layer similar to tools like n8n, but implemented locally.

---

# Idempotency

The pipeline can be run multiple times.

Running it again:

* overwrites the same version outputs
* keeps older versions intact
* keeps the folder structure consistent

---

# Known Limitations

* extraction is rule-based (not full NLP)
* nested field diffing is basic
* no direct Retell API integration
* no real-time webhook triggers

---

# What This Project Demonstrates

* separation between demo and onboarding logic
* safe handling of incomplete transcripts
* version-controlled agent configuration
* field-level updates instead of overwriting
* batch automation
* change tracking
* a simple dashboard for inspecting results
