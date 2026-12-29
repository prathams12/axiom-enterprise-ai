# AXIOM — Functional Requirements Document

## Document Information

| Attribute | Value |
|---|---|
| Project | AXIOM |
| Document ID | AXIOM-FRD-001 |
| Version | 0.1.0 |
| Status | Draft |
| Author | Pratham Sahay |
| Created | 2026-12-29 |
| Related Issue | #5 |
| Parent Document | [AXIOM-BRD-001](BRD.md) |

## 1. Purpose

This document defines the functional behavior of the
AXIOM enterprise AI platform.

It translates business objectives into identifiable,
testable and traceable system requirements.

The requirements describe expected system behavior
independently of implementation technologies.

## 2. Requirement Conventions

### 2.1 Requirement Identification

Each functional requirement follows the format:

    FR-MODULE-SEQUENCE

Example:

    FR-ING-001

Requirement identifiers remain stable throughout
the project lifecycle.

### 2.2 Requirement Priorities

Priorities apply to the initial controlled client pilot.

| Priority | Meaning |
|---|---|
| Must | Mandatory for pilot acceptance |
| Should | Important capability that may be deferred with justification |
| Could | Optional enhancement |
| Won't | Excluded from the current release |

### 2.3 Requirement Terminology

- Shall indicates mandatory behavior when the
  requirement is included in a release.
- Each requirement references applicable business
  objectives from the Business Requirements Document.
- Acceptance scenarios define observable outcomes.
- Failure scenarios form part of functional acceptance.

## 3. Functional Modules

| Module | Name | Prefix |
|---|---|---|
| M01 | Authentication and Authorization | FR-AUTH |
| M02 | Document Ingestion | FR-ING |
| M03 | Document Processing | FR-DOC |
| M04 | Chunking and Metadata | FR-CHK |
| M05 | Embedding and Indexing | FR-IDX |
| M06 | Hybrid Retrieval | FR-RET |
| M07 | Query Understanding and Routing | FR-QRY |
| M08 | Response Generation | FR-GEN |
| M09 | Text-to-SQL | FR-SQL |
| M10 | Multimodal Intelligence | FR-VIS |
| M11 | Agent Orchestration | FR-AGT |
| M12 | Report Generation | FR-RPT |
| M13 | Conversation Management | FR-CHAT |
| M14 | Guardrails and Verification | FR-GRD |
| M15 | Evaluation and Monitoring | FR-EVL |
| M16 | Administration and Auditing | FR-ADM |

## 4. M01 — Authentication and Authorization

### 4.1 Objective

Ensure that users can access only the information
and operations permitted by their assigned privileges.

### 4.2 Functional Requirements

| ID | Requirement | Priority | Business Objective |
|---|---|---|---|
| FR-AUTH-001 | The system shall authenticate users before granting access to protected resources. | Must | BO-007 |
| FR-AUTH-002 | The system shall support role-based permissions. | Must | BO-007 |
| FR-AUTH-003 | The system shall enforce department-level access restrictions. | Must | BO-007 |
| FR-AUTH-004 | The system shall enforce document-level permissions. | Must | BO-007 |
| FR-AUTH-005 | The system shall exclude unauthorized content before retrieval and model processing. | Must | BO-007 |
| FR-AUTH-006 | The system shall deny requests associated with expired or invalid sessions. | Must | BO-007 |
| FR-AUTH-007 | The system shall support user logout and session invalidation. | Must | BO-007 |
| FR-AUTH-008 | The system shall record successful and denied access attempts. | Must | BO-007 |
| FR-AUTH-009 | The system shall enforce permissions when accessing citations, reports and conversation history. | Must | BO-007 |
| FR-AUTH-010 | The system shall apply revoked permissions to subsequent requests. | Must | BO-007 |
| FR-AUTH-011 | The system shall deny access when authorization cannot be established. | Must | BO-007 |
| FR-AUTH-012 | The system shall support integration with an enterprise identity provider. | Should | BO-007 |

### 4.3 Acceptance Scenarios

#### AC-AUTH-001 — Authorized Retrieval

Related requirements: FR-AUTH-001, FR-AUTH-004

- Given an authenticated engineering employee
- And an authorized engineering document
- When the employee searches for relevant information
- Then the document shall be eligible for retrieval

#### AC-AUTH-002 — Unauthorized Retrieval

Related requirements: FR-AUTH-005, FR-AUTH-009

- Given an employee without HR document permissions
- When the employee requests confidential HR information
- Then restricted evidence shall be excluded
- And restricted content shall not appear in model inputs
- And the response shall not disclose restricted metadata

#### AC-AUTH-003 — Permission Revocation

Related requirements: FR-AUTH-010, FR-AUTH-011

- Given a previously authorized user
- And the user's document access has been revoked
- When the user submits a subsequent request
- Then the system shall deny access to the restricted content
- And previously cached results shall not bypass authorization

## 5. M02 — Document Ingestion

### 5.1 Objective

Provide a reliable and traceable mechanism for
ingesting enterprise information from approved sources.

### 5.2 Functional Requirements

| ID | Requirement | Priority | Business Objective |
|---|---|---|---|
| FR-ING-001 | The system shall accept authorized PDF, DOCX, PPTX, TXT and Markdown uploads. | Must | BO-002 |
| FR-ING-002 | The system shall accept CSV and XLSX uploads. | Must | BO-003 |
| FR-ING-003 | The system shall accept PNG, JPEG and scanned document inputs. | Must | BO-002 |
| FR-ING-004 | The system shall support JSON, XML and HTML ingestion. | Should | BO-002 |
| FR-ING-005 | The system shall validate file format and configured size restrictions before processing. | Must | BO-005 |
| FR-ING-006 | The system shall assign a unique identifier to every registered document. | Must | BO-005 |
| FR-ING-007 | The system shall detect duplicate content within the authorized ingestion scope. | Must | BO-005 |
| FR-ING-008 | The system shall support document revisions without overwriting historical records. | Must | BO-008 |
| FR-ING-009 | The system shall maintain an observable processing status for each ingestion job. | Must | BO-005 |
| FR-ING-010 | The system shall support retrying failed ingestion jobs without creating duplicate active records. | Must | BO-005 |
| FR-ING-011 | The system shall reject unsupported or unreadable files with an actionable reason. | Must | BO-005 |
| FR-ING-012 | The system shall support uploading multiple documents in one operation. | Should | BO-001 |
| FR-ING-013 | The system shall support incremental ingestion of changed documents. | Must | BO-008 |
| FR-ING-014 | The system shall prevent deleted documents from appearing in subsequent retrieval results. | Must | BO-007 |
| FR-ING-015 | The system shall support ingestion from approved external data connectors. | Should | BO-002 |
| FR-ING-016 | The system shall preserve the previous valid revision when processing a replacement fails. | Must | BO-008 |

### 5.3 Acceptance Scenarios

#### AC-ING-001 — Valid Document Upload

Related requirements: FR-ING-001, FR-ING-006, FR-ING-009

- Given an authorized user and a supported PDF
- When the user uploads the document
- Then the system shall register the document
- And return its unique identifier
- And expose its processing status

#### AC-ING-002 — Duplicate Upload

Related requirements: FR-ING-007, FR-ING-010

- Given an existing document in the same authorized scope
- When identical content is uploaded again
- Then the system shall identify the duplicate
- And prevent duplicate active indexing

#### AC-ING-003 — Failed Revision

Related requirements: FR-ING-008, FR-ING-016

- Given an existing approved document revision
- When a replacement revision fails processing
- Then the existing approved revision shall remain available
- And the replacement shall be marked as failed
- And an authorized user shall receive a failure reason

#### AC-ING-004 — Document Deletion

Related requirements: FR-ING-014

- Given an indexed document
- When an authorized user deletes the document
- Then subsequent searches shall exclude the document
- And associated cached results shall not expose its content

## 6. M03 — Document Processing

### 6.1 Objective

Extract and normalize document content while
preserving its structure, meaning and source references.

### 6.2 Functional Requirements

| ID | Requirement | Priority | Business Objective |
|---|---|---|---|
| FR-DOC-001 | The system shall extract machine-readable text from supported documents. | Must | BO-002 |
| FR-DOC-002 | The system shall preserve available headings and section hierarchy. | Must | BO-005 |
| FR-DOC-003 | The system shall preserve source page, paragraph, slide or sheet references where applicable. | Must | BO-005 |
| FR-DOC-004 | The system shall extract supported tables while preserving headers and row relationships. | Must | BO-003 |
| FR-DOC-005 | The system shall identify embedded images and diagrams and retain their source locations. | Must | BO-002 |
| FR-DOC-006 | The system shall extract text from supported scanned documents using OCR. | Must | BO-002 |
| FR-DOC-007 | The system shall identify English, Japanese and mixed-language content. | Must | BO-006 |
| FR-DOC-008 | The system shall preserve ordered procedures and associated warnings. | Must | BO-005 |
| FR-DOC-009 | The system shall record extraction failures at document and content-element level. | Must | BO-005 |
| FR-DOC-010 | The system shall flag uncertain or incomplete extraction results for review. | Must | BO-005 |
| FR-DOC-011 | The system shall preserve links between extracted content and original documents. | Must | BO-005 |
| FR-DOC-012 | The system shall support reprocessing documents after extraction configuration changes. | Should | BO-008 |
| FR-DOC-013 | The system shall identify repeated headers and footers without deleting original evidence. | Should | BO-005 |

### 6.3 Acceptance Scenarios

#### AC-DOC-001 — Mixed Document Processing

Related requirements: FR-DOC-001, FR-DOC-004, FR-DOC-005

- Given a PDF containing text, a table and a diagram
- When document processing completes
- Then each supported content type shall be identified
- And its original location shall be preserved

#### AC-DOC-002 — Scanned Document

Related requirements: FR-DOC-006, FR-DOC-010

- Given a scanned document without machine-readable text
- When the document is processed
- Then the system shall attempt OCR
- And mark uncertain extraction results for review

#### AC-DOC-003 — Partial Processing Failure

Related requirements: FR-DOC-009, FR-DOC-010

- Given a document containing an unreadable page
- When extraction completes
- Then the failed page shall be identifiable
- And the system shall report incomplete extraction
- And the document shall not be presented as fully processed

## 7. M04 — Chunking and Metadata

### 7.1 Objective

Organize extracted information into retrievable units
while preserving context, authorization boundaries,
source identity and document validity.

### 7.2 Functional Requirements

| ID | Requirement | Priority | Business Objective |
|---|---|---|---|
| FR-CHK-001 | The system shall divide extracted content into configurable retrieval units. | Must | BO-001 |
| FR-CHK-002 | The system shall support configurable chunk sizes and overlap. | Must | BO-005 |
| FR-CHK-003 | The system shall preserve section boundaries where available. | Must | BO-005 |
| FR-CHK-004 | The system shall assign a unique identifier to each chunk. | Must | BO-005 |
| FR-CHK-005 | The system shall associate each chunk with its source document and revision. | Must | BO-008 |
| FR-CHK-006 | The system shall preserve source location metadata for citations. | Must | BO-005 |
| FR-CHK-007 | The system shall associate chunks with applicable access restrictions. | Must | BO-007 |
| FR-CHK-008 | The system shall prevent chunks from combining content across incompatible permission boundaries. | Must | BO-007 |
| FR-CHK-009 | The system shall preserve document language metadata. | Must | BO-006 |
| FR-CHK-010 | The system shall preserve effective dates and revision status when available. | Must | BO-008 |
| FR-CHK-011 | The system shall preserve table headers when splitting table content. | Must | BO-003 |
| FR-CHK-012 | The system shall support parent-child relationships between retrieval units. | Should | BO-005 |
| FR-CHK-013 | The system shall support configurable semantic chunking. | Should | BO-005 |
| FR-CHK-014 | The system shall preserve links between procedures, prerequisites and warnings. | Must | BO-005 |
| FR-CHK-015 | The system shall record the processing configuration associated with generated chunks. | Must | BO-005 |
| FR-CHK-016 | The system shall exclude incomplete chunks from retrieval until required metadata is validated. | Must | BO-005 |

### 7.3 Acceptance Scenarios

#### AC-CHK-001 — Source Traceability

Related requirements: FR-CHK-004, FR-CHK-005, FR-CHK-006

- Given an approved indexed document
- When a chunk is retrieved
- Then its original document shall be identifiable
- And its revision shall be identifiable
- And the original source location shall be available

#### AC-CHK-002 — Permission Preservation

Related requirements: FR-CHK-007, FR-CHK-008

- Given a document containing differently restricted sections
- When the document is divided into retrieval units
- Then incompatible access scopes shall remain separate
- And each chunk shall retain its applicable restrictions

#### AC-CHK-003 — Procedure Preservation

Related requirements: FR-CHK-014

- Given a procedure with associated prerequisites and warnings
- When the procedure is divided into multiple chunks
- Then the relationships shall remain available
- And the relevant prerequisites and warnings shall be
  recoverable together with the procedure