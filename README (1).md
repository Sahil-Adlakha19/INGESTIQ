# IngestIQ | AI-Powered Data Ingestion | Cocothon 2026

> **Stop writing ingestion scripts. Start getting insights.**

Your data engineers are your most expensive resource — and right now, 40% of their time goes to plumbing: writing COPY INTO statements, guessing file formats, debugging schema mismatches, and manually checking data quality before anyone can use it. That's not engineering, that's toil.

IngestIQ eliminates it. Point it at any file — CSV, JSON, PDF invoice, doesn't matter — and in under 2 minutes you get a production-ready table, validated, profiled, and AI-audited. No scripts. No tickets. No infrastructure. Just data, ready to use.

![Snowflake Native](https://img.shields.io/badge/100%25-Snowflake%20Native-blue)
![AI Powered](https://img.shields.io/badge/AI--Powered-Cortex-teal)
![Zero Infrastructure](https://img.shields.io/badge/Zero-Infrastructure-green)
![Built with COCO](https://img.shields.io/badge/Built%20with-COCO-purple)

---

## Architecture

```
+===========================================================================+
|                          SNOWFLAKE ACCOUNT                                |
|                                                                           |
|   +------------------+     +---------------------+     +---------------+  |
|   |   INGESTIQ DB    |     |    CORTEX AI        |     |  INGESTIQ_WH  |  |
|   |                  |     |                     |     |  (XSMALL)     |  |
|   |  +-- APP         |     |  +-- COMPLETE       |     |  Auto-suspend |  |
|   |  |   Streamlit   |     |  |   (mistral-      |     |  60s          |  |
|   |  |   Stage       |<--->|  |    large2)        |     +-------+-------+  |
|   |  |   File Fmts   |     |  |                  |             |          |
|   |  |   Parse Cache |     |  +-- PARSE_DOCUMENT |             |          |
|   |  |               |     |      (Document AI)  |             |          |
|   |  +-- STAGING     |     +---------------------+             |          |
|   |  |   Upload Stage|                                         |          |
|   |  |   Docs Stage  |                                         |          |
|   |  |               |                                         |          |
|   |  +-- RAW         |                                         |          |
|   |      (target     |                                         |          |
|   |       schema)    |                                         |          |
|   +------------------+                                         |          |
|                                                                |          |
|   +============================================================+=======+  |
|   |                   STREAMLIT IN SNOWFLAKE (SiS)                     |  |
|   |                                                                    |  |
|   |   +----------+  +----------+  +------+  +-------+  +----+  +----+ |  |
|   |   |          |  |          |  |      |  | QA &  |  |Prof|  |Ask | |  |
|   |   |  Browse  |  |  Ingest  |  | Docs |  |Validat|  |iler|  | IQ | |  |
|   |   |          |  |          |  |      |  |       |  |    |  |    | |  |
|   |   +----+-----+  +----+-----+  +--+---+  +---+---+  +-+--+  +-+--+ |  |
|   |        |              |           |          |        |       |    |  |
|   |        v              v           v          v        v       v    |  |
|   |   +---------+   +---------+  +--------+  +------+ +------+ +---+ |  |
|   |   |LIST     |   |INFER_   |  |PARSE_  |  |CLONE | |Stats | |LLM| |  |
|   |   |stage    |   |SCHEMA   |  |DOCUMENT|  |+Valid| |+AI   | |SQL| |  |
|   |   |SELECT   |   |COPY INTO|  |COMPLETE|  |+AI   | |Summ. | |Gen| |  |
|   |   |from     |   |CREATE   |  |        |  |      | |      | |   | |  |
|   |   |stage    |   |TABLE    |  |        |  |      | |      | |   | |  |
|   |   +---------+   +---------+  +--------+  +------+ +------+ +---+ |  |
|   +====================================================================+  |
|                                                                           |
+===========================================================================+
```

### Data Flow

```
  External Sources              Snowflake Stages              Target Tables
  (S3/Azure/GCS)                                              
       |                              |                            |
       v                              v                            v
  +---------+    LIST/Preview    +----------+    COPY INTO    +---------+
  | CSV     | ----------------> | @UPLOAD  | -------------> | RAW.*   |
  | JSON    |    INFER_SCHEMA   | _STAGE   |    CREATE TABLE| tables  |
  | Parquet | ----------------> |          | -------------> |         |
  +---------+                   +----------+                +---------+
                                                                 |
  +---------+    PARSE_DOCUMENT  +----------+    COMPLETE     +--v------+
  | PDFs    | ----------------> | @DOCS    | -------------> | Extract |
  | Images  |                   | _STAGE   |  (structured)  | tables  |
  | DOCX    |                   |          |                |         |
  +---------+                   +----------+                +---------+
                                                                 |
                                                                 v
                                                           +----------+
                                                           | QA Clone |
                                                           | (zero-   |
                                                           |  copy)   |
                                                           +----+-----+
                                                                |
                                                                v
                                                           +----------+
                                                           | Validate |
                                                           | + Profile|
                                                           | + AI     |
                                                           +----------+
```

---

## How It Works

| Step | Action | What Happens |
|------|--------|-------------|
| **1. Browse** | Point to any Snowflake stage | Lists and previews files instantly (CSV, JSON, Parquet) |
| **2. Understand** | Click "Detect Schema" | INFER_SCHEMA detects columns, types, and format settings automatically |
| **3. Generate** | Click "Generate SQL" | Creates ready-to-run SQL: file format, table definition, COPY INTO, optional Snowpipe |
| **4. Load** | Click "Execute All" | Data lands in Snowflake. QA clone to validate before production |

---

## Features

### Tab 1: Browse
- Navigate any stage in the account (S3, Azure, GCS, internal)
- File stats dashboard (file count, total size, file types detected)
- CSV preview with auto-detected column names via INFER_SCHEMA (50 rows)
- JSON preview with summary table + row-level drill-down (50 rows)
- Parquet preview (50 rows)

### Tab 2: Ingest (3-Step Guided Workflow)

**Step 1 - Analyze Schema:**
- INFER_SCHEMA detects columns, types, and nullable settings
- Fully editable column table (rename columns, change types, toggle nullable)
- "Override all to VARCHAR" checkbox for staging tables
- JSON VARIANT mode with auto LOAD_TIMESTAMP column

**Step 2 - File Format (3 options):**
- **Use existing** - Lists all formats in target schema. Cortex AI analyzes file sample vs format properties, returns compatibility score (HIGH/MEDIUM/LOW) with reasoning
- **Auto-create** - Generates standard format based on file type
- **Manual** - Full Snowsight-style builder: compression, delimiter, encoding, escape, NULL IF, skip header, trim space, error on column count mismatch, etc.

**Step 3 - Generate & Load:**
- SQL split into expandable sections: File Format / Table Definition / COPY INTO / Snowpipe
- One-click "Execute All"

### Tab 3: Documents (Cortex AI)
- Parse PDFs, images, DOCX with SNOWFLAKE.CORTEX.PARSE_DOCUMENT
- LAYOUT and OCR modes
- Persistent caching (parse once, load instantly forever)
- Error-safe cache (auto-clears failed parse attempts)
- Extract structured data via natural language prompt to CORTEX.COMPLETE

### Tab 4: QA & Validate
- **Create Clone** - Zero-copy clones at table/schema/database level
- **Validate Data** - Automated checks: row count, null analysis (per column with PASS/WARN/FAIL), duplicate detection, column type audit, AI quality assessment
- **Manage Clones** - Find, inspect, and drop QA clones with confirmation

### Tab 5: AI Data Profiler
- One-click profiling on any table with configurable sampling (1K-50K rows)
- Column statistics: nulls, distinct values, min/max, mean
- Data health scoring (Excellent / Good / Needs Attention)
- Null alerts and low cardinality flags
- AI-generated insights: quality assessment, key findings, PII detection, optimization recommendations

### Tab 6: Ask IngestIQ (Natural Language)
- Describe what you want in plain English
- Cortex generates executable Snowflake SQL
- One-click execution with results display

---

## Cortex AI Usage

| # | Feature | Cortex Function | Model | Tab |
|---|---------|----------------|-------|-----|
| 1 | File format compatibility analysis | SNOWFLAKE.CORTEX.COMPLETE | mistral-large2 | Ingest |
| 2 | Document parsing (PDF/images) | SNOWFLAKE.CORTEX.PARSE_DOCUMENT | Document AI | Documents |
| 3 | Structured data extraction | SNOWFLAKE.CORTEX.COMPLETE | mistral-large2 | Documents |
| 4 | QA quality assessment | SNOWFLAKE.CORTEX.COMPLETE | mistral-large2 | QA & Validate |
| 5 | Data profiling AI summary + PII detection | SNOWFLAKE.CORTEX.COMPLETE | mistral-large2 | Profiler |
| 6 | Natural language to SQL | SNOWFLAKE.CORTEX.COMPLETE | mistral-large2 | Ask IngestIQ |

**2 Cortex functions. 1 LLM model. 6 distinct AI use cases. AI touches 5 of 6 tabs.**

---

## What Snowsight Doesn't Have

| Feature | Snowsight | IngestIQ |
|---------|-----------|----------|
| AI file format compatibility analysis | No | Cortex-powered with confidence scores |
| Editable schema before table creation | No | Edit names, types, nullable inline |
| PDF/document to structured table | No | One-click with Cortex PARSE_DOCUMENT |
| One-click QA clone + validation suite | No | Clone + null/duplicate/AI checks |
| AI Data Profiler with PII detection | No | Sample-based, instant on any table size |
| Natural language ingestion commands | No | "Load my CSVs" generates executable SQL |
| End-to-end pipeline in one UI | No | Browse > Ingest > QA > Profile in one flow |

---

## Database Objects

| Object | Type | Purpose |
|--------|------|---------|
| `INGESTIQ` | Database | Application database |
| `INGESTIQ.APP` | Schema | App objects, formats, cache, Streamlit stage |
| `INGESTIQ.STAGING` | Schema | Upload and document stages |
| `INGESTIQ.RAW` | Schema | Default ingestion target |
| `INGESTIQ_WH` | Warehouse | XSMALL, auto-suspend 60s |
| `INGESTIQ.APP.PARSED_DOCS_CACHE` | Table | Persistent document parse cache |
| `INGESTIQ.APP.STREAMLIT_STAGE` | Stage | Streamlit app files |
| `INGESTIQ.STAGING.UPLOAD_STAGE` | Stage | File uploads (SSE encrypted) |
| `INGESTIQ.STAGING.DOCS_STAGE` | Stage | Document uploads (SSE encrypted) |
| `CSV_PEEK`, `CSV_INFER` | File Format | CSV preview and schema detection |
| `JSON_PEEK`, `JSON_INFER` | File Format | JSON preview and schema detection |
| `PARQUET_PEEK`, `PARQUET_INFER` | File Format | Parquet preview and schema detection |
| `RAW_PEEK` | File Format | Raw file sampling for AI analysis |

---

## Setup & Deployment

### Prerequisites
- Snowflake account with ACCOUNTADMIN role
- Cortex AI enabled (mistral-large2 model access)

### Step 1: Run Setup SQL
```sql
-- Execute Setup.sql as ACCOUNTADMIN
-- Creates: database, schemas, stages, warehouse, file formats, cache table, grants
```

### Step 2: Deploy Streamlit App
```sql
-- Upload streamlit_app.py and environment.yml to the Streamlit stage
PUT file://streamlit_app.py @INGESTIQ.APP.STREAMLIT_STAGE OVERWRITE=TRUE;
PUT file://environment.yml @INGESTIQ.APP.STREAMLIT_STAGE OVERWRITE=TRUE;

-- Create the Streamlit app
CREATE OR REPLACE STREAMLIT INGESTIQ.APP.INGESTIQ
    ROOT_LOCATION = '@INGESTIQ.APP.STREAMLIT_STAGE'
    MAIN_FILE = 'streamlit_app.py'
    QUERY_WAREHOUSE = 'INGESTIQ_WH'
    TITLE = 'IngestIQ';
```

### Step 3: Open the App
Navigate to **Streamlit** in Snowsight and select **INGESTIQ**

---

## File Structure

```
IngestIQ/
  Setup.sql              -- Infrastructure DDL (database, schemas, stages, formats, grants)
  streamlit_app.py       -- Complete Streamlit application (~1,460 lines)
  environment.yml        -- Snowpark dependency declaration
  README.md              -- This file
```

---

## ROI

| Metric | Before IngestIQ | After IngestIQ |
|--------|-----------------|----------------|
| New source onboarding | 30-60 min | 2-5 min |
| Schema detection | 15-20 min | 10 seconds |
| File format setup | 10-15 min | 1 click (AI-matched) |
| QA testing | 20-30 min | 2 min |
| Data profiling | 1-2 hours | 10 seconds |
| **Annual savings (10 sources/week)** | | **~700 engineer hours (~$105K)** |

---

## Future Scope

- **Cortex Agents** - Autonomous multi-step pipelines ("Load all CSVs, validate, profile" in one command)
- **Cortex Skills** - Reusable tools: schema_detective, data_loader, doc_extractor, qa_validator, data_profiler
- **Batch Processing** - Process entire stages of files in one command
- **Self-Healing QA** - Agent auto-fixes quality issues (drop duplicates, fill nulls)
- **Schema Drift Detection** - Detect new/changed columns vs existing tables
- **Auto PII Masking** - Detect PII and auto-apply Snowflake masking policies

---

## Tech Stack

| Component | Technology |
|-----------|-----------|
| Runtime | Streamlit in Snowflake (SiS) |
| Language | Python 3.11 |
| AI | Snowflake Cortex (COMPLETE, PARSE_DOCUMENT) |
| LLM | mistral-large2 |
| Compute | Snowflake Virtual Warehouse (XSMALL) |
| Storage | Snowflake Internal Stages (SSE) |
| Development | Built entirely with Cortex Code (COCO) |

---

*IngestIQ: From files to insights, intelligently.*

*Cocothon 2026 | Snowflake Native | AI-Powered | Zero Infrastructure*
