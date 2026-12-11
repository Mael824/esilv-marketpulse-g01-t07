
# ESILV MarketPulse

<p align="center">
  <img
    src="https://www.itii-pdl.com/wp-content/uploads/2024/11/logo_esilv_couleur.jpg?ver=1733410620"
    alt="ESILV - De Vinci Higher Education"
    width="100"
  />
</p>

![Course](https://img.shields.io/badge/course-MESIFI472326-1f6feb.svg)
![ESILV A4](https://img.shields.io/badge/ESILV-A4-111827.svg)
![Python](https://img.shields.io/badge/Python-3.x-3776AB.svg)
![Labs](https://img.shields.io/badge/labs-12-2ea44f.svg)
![TD](https://img.shields.io/badge/TD-18h-orange.svg)

**MarketPulse** is the progressive teaching project for the **ESILV A4 - Python, Git, Linux** module.

The application acquires market data from different providers, normalizes the data, compares an instrument with its benchmark and displays the results in the terminal and a Dash dashboard.

## Languages and Tools

<p align="center">
  <a href="https://www.python.org/">
    <img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/python/python-original.svg" alt="Python" width="40" height="40"/>
  </a>
  <a href="https://git-scm.com/">
    <img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/git/git-original.svg" alt="Git" width="40" height="40"/>
  </a>
  <a href="https://github.com/">
    <img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/github/github-original.svg" alt="GitHub" width="40" height="40"/>
  </a>
  <a href="https://www.kernel.org/">
    <img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/linux/linux-original.svg" alt="Linux" width="40" height="40"/>
  </a>
  <a href="https://www.gnu.org/software/bash/">
    <img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/bash/bash-original.svg" alt="Bash" width="40" height="40"/>
  </a>
  <a href="https://finance.yahoo.com/">
    <img src="https://logos-world.net/wp-content/uploads/2020/10/Yahoo-Emblem.png" alt="Yahoo Finance" width="40" height="40"/>
  </a>
  <a href="https://dash.plotly.com/">
    <img src="https://img.shields.io/badge/Dash-008DE5?logo=plotly&amp;logoColor=white" alt="Dash" height="40"/>
  </a>
  <a href="https://plotly.com/python/">
    <img src="https://cdn.simpleicons.org/plotly/3F4F75" alt="Plotly" width="40" height="40"/>
  </a>
  <a href="https://www.bloomberg.com/professional/">
    <img src="https://img.shields.io/badge/Bloomberg-000000?logo=bloomberg&amp;logoColor=white" alt="Bloomberg" height="40"/>
  </a>
</p>

## What Students Build

MarketPulse evolves across 12 practical labs.

The common business model is:

```text
1 Instrument
+
1 Benchmark
+
1 Provider
+
1 Historical Window
+
1 Interval
=
Performance Comparison
```

## Final Market Configuration

| Parameter | Value |
|---|---|
| Instrument | AAPL - Apple Inc. |
| Benchmark | SP500 - S&P 500 |
| Lookback | 1 month |
| Interval | Daily |
| Provider | Bloomberg stage |
| Access mode | APPROVED_SAMPLE |

## Provider Progression

```text
CSV / JSON
    |
    v
Yahoo Finance
    |
    v
Bloomberg stage
    |
    v
Canonical Market Data
    |
    v
Shared Analytics
    |
    v
Application Snapshot
    |
    +----------------+
    |                |
    v                v
Terminal            Dash
```

## Core Analytical Contract

The application calculates and displays:

- Instrument return
- Benchmark return
- Relative performance
- Base-100 comparison

The main business question is:

> Is the selected instrument outperforming or underperforming its benchmark over the same period and frequency?

Daily returns, volume analysis and other financial indicators are optional extensions.

## Application Architecture

The final CORE Python structure is:

```text
src/
    main.py
    analytics.py
    dashboard.py
    providers/
        __init__.py
        yahoo_provider.py
        bloomberg_provider.py
```

Responsibilities:

- `providers/`: provider-specific data acquisition and normalization.
- `analytics.py`: date alignment, period return, base-100 normalization and relative performance.
- `main.py`: application orchestration, shared market snapshot and terminal presentation.
- `dashboard.py`: Dash presentation and snapshot consumption.

The terminal and the dashboard use the shared application result returned by `build_market_snapshot()`.

The design principle is:

```text
Acquire once
Normalize once
Calculate once
Present many times
```

## Installation

Open a terminal at the root of the repository.

### 1. Check the Python version

```bash
python --version
```

### 2. Install the required dependencies

```bash
python -m pip install -r requirements.txt
```

The direct dependencies are:

- yfinance
- dash
- plotly

All required direct dependencies are listed in `requirements.txt`.

## Canonical Runtime

### Run the Terminal Application

```bash
python src/main.py
```

The terminal displays:

- The provider and access mode
- The instrument and benchmark
- The lookback and interval
- The number of observations
- The instrument return
- The benchmark return
- The relative performance
- The base-100 results

### Run the Dashboard

```bash
python src/dashboard.py
```

Open the following address in a web browser:

http://127.0.0.1:8050/

The dashboard displays:

- The market configuration
- The provider and access mode
- The instrument return
- The benchmark return
- The relative performance
- A base-100 chart comparing AAPL and SP500

The terminal and the dashboard display the same financial results.

Press Ctrl+C in the terminal to stop the dashboard.

## Bloomberg Teaching Modes

The Bloomberg stage supports two classroom modes:

```text
LIVE
or
APPROVED_SAMPLE
```

`LIVE` means that the instructor-approved Bloomberg environment successfully returned data.

`APPROVED_SAMPLE` means that the instructor fallback assets are used for mapping and normalization.

The final application uses:

```text
Provider: Bloomberg stage
Access mode: APPROVED_SAMPLE
```

The use of the fallback sample is subject to instructor authorization.

Live Bloomberg connectivity has not been demonstrated.

```text
APPROVED_SAMPLE
!=
LIVE Bloomberg evidence
```

The Bloomberg field mapping is documented in:

[MarketPulse Bloomberg Field Mapping](docs/BLOOMBERG_FIELD_MAPPING.md)

## Environment Constraints

The application was tested on Windows with Python 3.13.

Python and the dependencies listed in `requirements.txt` must be installed before running the application.

The final sample implementation does not require a live Bloomberg connection or Bloomberg credentials.

The application uses the educational sample files included in the repository.

The dashboard runs locally and requires a web browser.

## Sample Data

The repository includes illustrative educational sample data for:

```text
AAPL
SP500
```

The Bloomberg sample files are:

```text
data/sample/bloomberg_reference_sample.json
data/sample/bloomberg_reference_expected.json
```

The values are teaching data and are not certified historical market observations.

The sample contains 21 observations for AAPL and 21 observations for SP500.

## Student Git Workflow

The collaboration model is:

```text
One team
=
One shared fork
```

The typical contribution flow is:

```text
Feature branch
      |
      v
Commit
      |
      v
Push
      |
      v
Pull Request
      |
      v
Review
      |
      v
Merge
```

See the [Contributing Guide](CONTRIBUTING.md).

## 18-Hour Learning Path

The 12 TDs are organized into four pedagogical waves:

```text
WAVE 1 - Foundations - 3h
TD01 Bootstrap + Linux
TD02 Python + CSV / JSON

WAVE 2 - Git and Collaboration - 6h
TD03 Git Local Workflow
TD04 Branches + Merge
TD05 Remote Branch + Pull Request
TD06 Code Review

WAVE 3 - Comparison + Yahoo Finance - 3h
TD07 Data Normalization + Comparison
TD08 Yahoo Finance

WAVE 4 - Professional Integration - 6h
TD09 Bloomberg Introduction
TD10 Bloomberg Provider
TD11 Dash Dashboard
TD12 Integration + Release
```

## Assessment Checkpoints

```text
Checkpoint A
TD01-TD04
Foundations
25% of the TD grade

Checkpoint B
TD05-TD08
Collaboration and Data
30% of the TD grade

Checkpoint C
TD09-TD12
Integration and Release
45% of the TD grade
```

## Evidence

Project evidence is stored in the `evidence/` directory.

Checkpoint C evidence must be stored in:

```text
evidence/checkpoint-c/<github-username>/
```

The required files are:

```text
README.md
01_final_market_data.png
02_dash_dashboard.png
03_final_pull_request.png
04_reproducible_run.png
```

Screenshots complement Git history, execution and explanation. They do not replace them.

## Repository Evolution

```text
TD01-TD06
src/main.py

TD07
+ src/analytics.py

TD08
+ src/providers/yahoo_provider.py

TD09
+ docs/BLOOMBERG_FIELD_MAPPING.md

TD10
+ src/providers/bloomberg_provider.py

TD11
+ src/dashboard.py

TD12
Integration and release validation
```

## Security

Never commit:

- Passwords
- API keys
- Access tokens
- SSH private keys
- Bloomberg credentials
- Cloud credentials
- Session secrets

Do not copy another student's credentials.

Do not fabricate provider evidence when an external service is unavailable.

The common CORE does not require Docker, GitHub Actions, Kubernetes, advanced CI/CD or advanced quantitative finance.

---

**Course:** MESIFI472326 - Python, Git, Linux

**School:** ESILV - A4

**Use case:** MarketPulse - Multi-Source Financial Market Data Dashboard


## Continuous Integration (CI)

The project uses GitHub Actions to automatically check code quality and run tests.

- Ruff checks code quality and formatting.
- Pytest runs the unit tests.
- The Release workflow automatically creates version tags after successful CI checks.

The version depends on the commit message:

- `feat:` creates a MINOR version.
- `fix:` creates a PATCH version.
- `feat!:` creates a MAJOR version.
- `docs:` does not create a new version.

The CI pipeline automatically checks code quality and runs unit tests.
