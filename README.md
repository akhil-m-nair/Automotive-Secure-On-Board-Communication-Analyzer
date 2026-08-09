# Automotive SecOC Security Analyzer

A Python-based analysis tool for automotive cybersecurity and AUTOSAR SecOC data.

The project is intended to automate the analysis of AUTOSAR ARXML configuration data and CAN/CAN-FD ASC log files, with a focus on identifying and analyzing SecOC-protected communication.

> **Project status:** Early development / work in progress.  
> The current implementation focuses on ARXML parsing, SecOC configuration extraction, ASC parsing, test-data generation, and initial security-event detection.

---

## Overview

Automotive ECUs use **Secure Onboard Communication (SecOC)** to provide authenticity and integrity protection for in-vehicle communication.

Working with SecOC configurations and captured CAN/CAN-FD traffic can involve a significant amount of manual analysis. This project aims to provide a lightweight automation tool for that workflow.

The analyzer currently works with two primary input types:

- **ARXML** — extract AUTOSAR communication and SecOC configuration
- **ASC logs** — parse CAN/CAN-FD frames for further analysis

The longer-term goal is to correlate the configuration defined in ARXML with observed communication in ASC/PCAP captures and identify potential SecOC-related anomalies.

---

## Current Capabilities

### ARXML Analysis

The ARXML analyzer currently provides:

- ARXML parsing
- Datatype extraction
- Signal extraction
- PDU extraction
- Frame extraction
- Secured PDU identification
- SecOC PDU identification
- Authentication profile extraction
- Freshness profile extraction
- SecOC database generation
- Data ID extraction
- Freshness Value ID extraction
- Authentication length extraction
- Freshness length extraction
- Freshness transmission length extraction
- Timestamp configuration extraction
- Payload reference extraction

### ASC Parsing

The ASC parser currently supports:

- ASC file parsing
- CAN frame extraction
- Timestamp extraction
- CAN ID extraction
- Raw payload extraction

### Security Event Detection

The project contains initial analyzers for:

- Freeze detection
- Rollback detection
- Duplicate detection
- Replay detection

These analyzers are currently being developed and validated using generated test sequences.

### Test Data Generation

The project includes generators for creating controlled test sequences and ASC files for development and testing.

Current test scenarios include:

- Normal counter progression
- Freeze
- Rollback
- Duplicate
- Replay

---

## Project Structure

```text
automotive-secoc-analyzer/
│
├── analyzers/
│   ├── freeze_detector.py
│   ├── replay_detector.py
│   └── rollback_detector.py
│
├── generators/
│   ├── asc_generator.py
│   └── test_data_generator.py
│
├── models/
│
├── parsers/
│   ├── arxml_parser.py
│   └── asc_parser.py
│
├── reporters/
│   └── arxml_reporter.py
│
├── test_data/
│
├── run.py
├── .gitignore
└── README.md
```

The exact contents of individual directories may change as development progresses.

---

# Usage

The project provides a single command-line entry point:

```bash
python run.py
```

The command supports different analysis modes.

---

## ARXML Analysis

### Show help

```bash
python run.py arxml --help
```

### Basic ARXML analysis

```bash
python run.py arxml --file path/to/file.arxml
```

By default, the command prints the ARXML summary and SecOC summary.

### ARXML Summary

```bash
python run.py arxml --file path/to/file.arxml --summary
```

Example:

```text
========== ARXML SUMMARY ==========

Datatypes     : 277
Signals       : 930
PDUs          : 88
Frames        : 16
Secured PDUs  : 35
SecOC PDUs    : 35
```

### SecOC Summary

```bash
python run.py arxml --file path/to/file.arxml --secoc
```

This reports information such as:

- SecOC profiles
- Authentication profiles
- Freshness profiles
- Secured PDUs
- Data IDs

### Detailed SecOC Database

```bash
python run.py arxml --file path/to/file.arxml --secoc-detail
```

The detailed database contains configuration information associated with each secured PDU.

### All ARXML Reports

```bash
python run.py arxml --file path/to/file.arxml --all
```

This generates:

1. ARXML summary
2. SecOC summary
3. Detailed SecOC database

---

## ASC Analysis

ASC files can be parsed using:

```bash
python run.py asc --file path/to/file.asc
```

For example:

```bash
python run.py asc --file test_data/normal.asc
```

The parser extracts information including:

```text
Timestamp
CAN ID
Payload
```

Use:

```bash
python run.py asc --help
```

to see the available options.

---

## Test Data Generation

Development test data can be generated using the generator script:

```bash
python run_generator.py
```

The generator creates controlled sequences for scenarios such as:

```text
NORMAL
FREEZE
ROLLBACK
DUPLICATE
REPLAY
```

It can also generate ASC files for testing.

---

# Input Validation

The command-line interface performs basic input validation.

For example, providing a non-existent ARXML file:

```bash
python run.py arxml --file does_not_exist.arxml
```

results in:

```text
ERROR: Input file not found:
       does_not_exist.arxml
```

Providing the wrong file type:

```bash
python run.py arxml --file test_data/normal.asc
```

results in:

```text
ERROR: Invalid file type.
       Expected: .arxml
       Received: .asc
       File:     test_data/normal.asc
```

This validation is intended to provide clear CLI errors instead of exposing parser-level exceptions to the user.

---

# SecOC Analysis

The current ARXML implementation can extract SecOC configuration such as:

```text
Data ID
Freshness Value ID
Authentication Algorithm
Authentication Transmission Length
Freshness Length
Freshness Transmission Length
Timestamp Configuration
Payload Reference
```

For example:

```text
algorithm : CMAC/AES-128
auth_tx_length : 24
freshness_length : 40
freshness_tx_length : 8
timestamp_enabled : true
```

This information forms the basis for correlating AUTOSAR SecOC configuration with captured communication.

---

# Security Event Analysis

The project contains early-stage detection logic for security-relevant counter behavior.

## Freeze

Detects repeated freshness/counter values where the counter is expected to progress.

## Rollback

Detects a counter value moving backwards relative to the previously observed value.

## Duplicate

Detects repeated frames or repeated counter/data combinations.

## Replay

Detects previously observed counter/frame patterns appearing again in the analyzed sequence.

These detectors currently operate on controlled/generated test sequences and are being developed further for integration with real ASC/PCAP analysis.

---

# Development Environment

The project is written in:

- Python 3
- Caution: the project is currently being actively developed and tested primarily on Linux, with additional testing being performed on Windows.

The basic Python scripts are intended to be cross-platform.

The current development environment includes Windows and Linux testing.

---

# Dependencies

The current implementation primarily uses Python's standard library.

The project currently relies on modules such as:

```text
argparse
xml.etree.ElementTree
```

Additional dependencies may be introduced as the project expands.

---

# Roadmap

The project is under active development.

Planned development stages include:

### Stage 1 — Core Parsing and CLI

- ARXML parser
- SecOC configuration extraction
- ASC parser
- Command-line interface
- Basic validation
- Test-data generation

### Stage 2 — SecOC / Log Correlation

- Map ARXML SecOC configuration to observed CAN/CAN-FD frames
- Identify secured PDUs in captured traffic
- Associate CAN IDs with SecOC configuration
- Extract and analyze freshness/counter information

### Stage 3 — Security Event Analysis

Expand detection for:

- Counter freeze
- Counter rollback
- Duplicate frames
- Replay
- Freshness-related anomalies
- Additional SecOC validation cases

### Stage 4 — Reporting

Develop structured reporting for analysis results, including:

- HTML reports
- Security-event summaries
- PDU-level analysis
- Configuration-to-log correlation
- Human-readable findings

### Stage 5 — Extended Input Support

Potential future support includes:

- PCAP input
- Additional CAN/CAN-FD log formats
- More AUTOSAR configuration formats
- Larger-scale batch analysis

---

# Intended Use

This project is intended as a development and analysis tool for engineers working with:

- Automotive cybersecurity
- AUTOSAR
- SecOC
- CAN / CAN-FD
- ECU communication
- Automotive network analysis
- Security testing
- Embedded systems

The primary goal is to reduce repetitive manual work when inspecting SecOC configurations and communication logs.

---

# Contributing

The project is currently under active development.

Development areas include:

- Parser improvements
- Test coverage
- SecOC correlation
- Security-event detection
- CLI improvements
- Reporting
- Cross-platform validation

Contributions, ideas, and technical feedback are welcome.

---

# Disclaimer

This project is an engineering/development tool and is provided as-is.

The current implementation is not intended to replace production-grade automotive cybersecurity validation, AUTOSAR configuration tools, OEM security analysis tools, or formal security verification processes.

---

## License

License information will be added as the project matures.
