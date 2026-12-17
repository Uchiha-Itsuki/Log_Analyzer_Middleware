Backend Log Analyzer
A Python based tool designed to analyze backend .log files and automatically detect and decode X.509 certs.

The analyzer identifies errors, warnings, and HTTP failures while extracting certificate information from Base64, PEM, and hexadecimal DER-encoded data. It generates a structured JSON report containing log analysis results and decoded certificate details.

Key Features
Reads & analyzes backend .log files
Detects errors, warnings, and HTTP failures
Automatically identifies Base64-encoded certificates.
Decodes ASN1.DER.X.509 certificates
Extracts certificate metadata, including subject, issuer, serial number, validity dates, and fingerprint
Handles unsupported public key algorithms without interrupting execution
Generates a JSON analysis report.