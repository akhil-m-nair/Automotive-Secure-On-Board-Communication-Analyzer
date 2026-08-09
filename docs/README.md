# Automotive SecOC Security Analyzer

A Python-based analysis tool for inspecting **AUTOSAR ARXML configuration** and **CAN/ASC log data** with a focus on **Secure Onboard Communication (SecOC)**.

The project is intended to support automotive cybersecurity engineers, AUTOSAR engineers, and testers by automating the extraction and analysis of security-relevant information from ECU configuration and communication logs.

---

## Overview

SecOC configuration and communication analysis often requires manually correlating information across ARXML configuration, ECU communication data, and recorded CAN traffic.

This project aims to automate that process.

The analyzer currently provides:

- ARXML parsing and configuration analysis
- SecOC PDU identification
- Authentication profile extraction
- Freshness profile extraction
- SecOC database generation
- ASC/CAN log parsing
- Test-data generation for SecOC-related scenarios
- Detection of security-relevant counter anomalies

The project is currently under active development.

---

## Current Status

### Stage 1 — Core Analysis & CLI

**Completed**

- ARXML parser
- ASC parser
- SecOC configuration extraction
- SecOC summary reporting
- Detailed SecOC database reporting
- Test-data generation
- Freeze detection
- Rollback detection
- Replay detection
- Unified command-line interface
- Input file validation
- Linux development support
- Windows basic CLI/parser validation

The current focus is extending the analysis pipeline and integrating ARXML configuration with recorded CAN/ASC traffic.

---

## Architecture

```text
                    +------------------+
                    |      run.py      |
                    |   CLI Entry Point|
                    +--------+---------+
                             |
              +--------------+--------------+
              |                             |
              v                             v
      +---------------+             +---------------+
      | ARXML Parser  |             |  ASC Parser   |
      +-------+-------+             +-------+-------+
              |                             |
              v                             v
      +---------------+             +---------------+
      | ARXML Reports |             | CAN Frames    |
      +---------------+             +-------+-------+
                                            |
                                            v
                                  +------------------+
                                  | Security Analysis|
                                  +------------------+
                                            |
                                            v
                                  +------------------+
                                  | HTML Reporting   |
                                  +------------------+