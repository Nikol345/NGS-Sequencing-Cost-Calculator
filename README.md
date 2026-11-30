# NGS Sequencing Cost Calculator

A Python command-line utility for estimating Next-Generation Sequencing (NGS) data volume (`Gb`) and sequencing costs for either a single sample (including discount tier evaluation) or a multi-sample project.

## Overview
Planning sequencing runs requires translating genome size (`Mb`) and target sequencing depth (`x`) into total gigabases (`Gb`) and budget estimates:
1. **Single-Sample Estimator**: Calculates required `Gb` and cost at a baseline rate (`15 EUR/Gb`) and checks discount eligibility (`> 1000`, `100–1000`, or `< 100`).
2. **Multi-Sample Project Calculator**: Loops over `N` samples with custom `Mb` and depth values using a user-defined price per `Gb`, summing up the total project cost in `EUR`.

## Repository Structure
* `ngs_cost_calculator.py` — Interactive script supporting both single-sample and multi-sample cost estimation.
* `README.md` — Project documentation and usage guide.

## How to Run

No external dependencies are required (uses Python 3 standard library).

```bash
python ngs_cost_calculator.py