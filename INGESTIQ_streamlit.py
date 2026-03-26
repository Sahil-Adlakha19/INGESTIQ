import streamlit as st
from snowflake.snowpark.context import get_active_session
from snowflake.snowpark import functions as F
import json
import re

session = get_active_session()

st.set_page_config(layout="wide")

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    .block-container { padding-top: 1rem; }

    .hero-banner {
        background: linear-gradient(135deg, #0f1b2d 0%, #1a3a5c 50%, #0d7377 100%);
        padding: 2rem 2.5rem;
        border-radius: 16px;
        margin-bottom: 1.5rem;
        position: relative;
        overflow: hidden;
    }
    .hero-banner::before {dy
        content: '';
        position: absolute;
        top: -50%;
        right: -20%;
        width: 400px;
        height: 400px;
        background: radial-gradient(circle, rgba(41,181,232,0.15) 0%, transparent 70%);
        border-radius: 50%;
    }
    .hero-title {
        font-family: 'Inter', sans-serif;
        font-size: 2.4rem;
        font-weight: 800;
        color: #ffffff;
        margin: 0 0 0.3rem 0;
        letter-spacing: -0.5px;
    }
    .hero-subtitle {
        font-family: 'Inter', sans-serif;
        font-size: 1.05rem;
        color: #94a3b8;
        margin: 0 0 1.2rem 0;
        font-weight: 400;
    }
    .badge-row { display: flex; gap: 0.6rem; flex-wrap: wrap; }
    .badge {ready
        display: inline-flex;
        align-items: center;
        gap: 0.35rem;
        background: rgba(255,255,255,0.08);
        border: 1px solid rgba(255,255,255,0.12);
        color: #e2e8f0;
        padding: 0.35rem 0.85rem;
        border-radius: 20px;
        font-size: 0.78rem;
        font-weight: 500;
        font-family: 'Inter', sans-serif;
        backdrop-filter: blur(10px);
    }
    .badge-icon { font-size: 0.85rem; }

    .section-header {
        font-family: 'Inter', sans-serif;
        font-size: 1.15rem;
        font-weight: 700;
        color: #0f172a;
        margin: 0.5rem 0 0.2rem 0;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    .section-desc {
        font-size: 0.85rem;
        color: #64748b;
        margin-bottom: 1rem;
    }

    .step-flow {
        display: flex;
        gap: 0;
        margin: 0.8rem 0 1.2rem 0;
        width: 100%;
    }
    .step-card {
        flex: 1;
        padding: 1rem 1.2rem;
        text-align: center;
        position: relative;
    }
    .step-card:not(:last-child)::after {
        content: '';
        position: absolute;
        right: 0;
        top: 25%;
        height: 50%;
        width: 1px;
        background: #e2e8f0;
    }
    .step-num {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: 28px;
        height: 28px;
        border-radius: 50%;
        background: linear-gradient(135deg, #0d7377, #29b5e8);
        color: white;
        font-size: 0.8rem;
        font-weight: 700;
        margin-bottom: 0.4rem;
        font-family: 'Inter', sans-serif;
    }
    .step-title {
        font-family: 'Inter', sans-serif;
        font-size: 0.85rem;
        font-weight: 700;
        color: #0f172a;
        margin: 0.2rem 0;
    }
    .step-desc {
        font-size: 0.72rem;
        color: #64748b;
        line-height: 1.4;
    }

    .card-container {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 12px;
        padding: 1.5rem;
        margin-bottom: 1rem;
        box-shadow: 0 1px 3px rgba(0,0,0,0.04);
    }

    .stat-box {
        background: linear-gradient(135deg, #f0f9ff, #f8fafc);
        border: 1px solid #bae6fd;
        border-radius: 10px;
        padding: 1rem 1.2rem;
        text-align: center;
    }
    .stat-value {
        font-family: 'Inter', sans-serif;
        font-size: 1.8rem;
        font-weight: 800;
        color: #0f172a;
    }
    .stat-label {
        font-size: 0.75rem;
        color: #64748b;
        font-weight: 500;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }

    div[data-testid="stTabs"] button {
        font-weight: 600 !important;
        font-size: 0.9rem !important;
    }
    div[data-testid="stTabs"] button[aria-selected="true"] {
        border-bottom-color: #0d7377 !important;
        color: #0d7377 !important;
    }

    .stButton > button[kind="primary"] {
        background: linear-gradient(135deg, #0d7377, #29b5e8) !important;
        border: none !important;
        font-weight: 600 !important;
    }

    div.stCodeBlock {
        border: 1px solid #e2e8f0;
        border-radius: 10px;
    }

    .footer-text {
        text-align: center;
        color: #94a3b8;
        font-size: 0.75rem;
        margin-top: 2rem;
        padding: 1rem;
        border-top: 1px solid #f1f5f9;
    }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero-banner">
    <div class="hero-title">IngestIQ</div>
    <div class="hero-subtitle">Stop writing ingestion scripts. Start getting insights.</div>
    <div class="badge-row">
        <span class="badge"><span class="badge-icon">&#10052;</span> 100% Snowflake Native</span>
        <span class="badge"><span class="badge-icon">&#9889;</span> AI-Powered (Cortex)</span>
        <span class="badge"><span class="badge-icon">&#9729;</span> Zero Infrastructure</span>
        <span class="badge"><span class="badge-icon">&#128736;</span> Built with COCO</span>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="step-flow">
    <div class="step-card">
        <div class="step-num">1</div>
        <div class="step-title">Browse</div>
        <div class="step-desc">Point to any stage. List & preview files instantly.</div>
    </div>
    <div class="step-card">
        <div class="step-num">2</div>
        <div class="step-title">Understand</div>
        <div class="step-desc">INFER_SCHEMA detects columns, types & formats.</div>
    </div>
    <div class="step-card">
        <div class="step-num">3</div>
        <div class="step-title">Generate</div>
        <div class="step-desc">Ready-to-run SQL: table, COPY INTO & Snowpipe.</div>
    </div>
    <div class="step-card">
        <div class="step-num">4</div>
        <div class="step-title">Load</div>
        <div class="step-desc">Data lands in Snowflake. QA clone to validate.</div>
    </div>
</div>
""", unsafe_allow_html=True)

if "generated_sql" not in st.session_state:
    st.session_state.generated_sql = ""
if "nl_result" not in st.session_state:
    st.session_state.nl_result = ""


def get_databases():
    return [r["name"] for r in session.sql("SHOW DATABASES").collect()]


def get_schemas(db):
    return [r["name"] for r in session.sql(f"SHOW SCHEMAS IN DATABASE {db}").collect()]


def get_stages(db, schema):
    try:
        return [r["name"] for r in session.sql(f"SHOW STAGES IN {db}.{schema}").collect()]
    except Exception:
        return []


def list_stage_files(stage_path):
    try:
        rows = session.sql(f"LIST {stage_path}").collect()
        return rows
    except Exception as e:
        st.error(str(e))
        return []


def get_tables(db, schema):
    try:
        return [r["name"] for r in session.sql(f"SHOW TABLES IN {db}.{schema}").collect()]
    except Exception:
        return []


tab_browse, tab_ingest, tab_docs, tab_qa, tab_profiler, tab_nl = st.tabs([
    "Browse",
    "Ingest",
    "Documents",
    "QA & Validate",
    "Profiler",
    "Ask IngestIQ",
])

with tab_browse:
    st.markdown('<div class="section-header">Browse Stage Files</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-desc">Select a stage to explore files. Preview CSV, JSON, and Parquet data instantly.</div>', unsafe_allow_html=True)

    dbs = get_databases()
    col1, col2, col3 = st.columns(3)
    with col1:
        browse_db = st.selectbox("Database", dbs, key="browse_db")
    with col2:
        browse_schemas = get_schemas(browse_db) if browse_db else []
        browse_schema = st.selectbox("Schema", browse_schemas, key="browse_schema")
    with col3:
        browse_stages = get_stages(browse_db, browse_schema) if browse_db and browse_schema else []
        browse_stage = st.selectbox("Stage", browse_stages, key="browse_stage")

    if browse_db and browse_schema and browse_stage:
        stage_path = f"@{browse_db}.{browse_schema}.{browse_stage}"
        files = list_stage_files(stage_path)
        if files:
            file_data = []
            for f in files:
                size_kb = round(f["size"] / 1024, 1) if isinstance(f["size"], (int, float)) else f["size"]
                file_data.append({
                    "File": f["name"].split("/")[-1],
                    "Size (KB)": size_kb,
                    "Last Modified": f["last_modified"],
                    "Full Path": f["name"],
                })

            sc1, sc2, sc3 = st.columns(3)
            with sc1:
                st.markdown(f'<div class="stat-box"><div class="stat-value">{len(file_data)}</div><div class="stat-label">Files Found</div></div>', unsafe_allow_html=True)
            with sc2:
                total_size = sum(fd["Size (KB)"] for fd in file_data if isinstance(fd["Size (KB)"], (int, float)))
                st.markdown(f'<div class="stat-box"><div class="stat-value">{round(total_size, 1)}</div><div class="stat-label">Total KB</div></div>', unsafe_allow_html=True)
            with sc3:
                exts = set(fd["File"].split(".")[-1].upper() for fd in file_data if "." in fd["File"])
                st.markdown(f'<div class="stat-box"><div class="stat-value">{", ".join(exts) if exts else "-"}</div><div class="stat-label">File Types</div></div>', unsafe_allow_html=True)

            st.markdown("")
            st.dataframe(file_data, use_container_width=True)

            file_names = [f["name"] for f in files]
            selected_file = st.selectbox("Select a file to preview", file_names)

            if selected_file and st.button("Preview file", key="preview_btn", type="primary"):
                ext = selected_file.lower().split(".")[-1]
                try:
                    if ext in ("csv", "tsv", "txt"):
                        file_key = selected_file.split('/')[-1]
                        schema_result = session.sql(f"""
                            SELECT COLUMN_NAME FROM TABLE(
                                INFER_SCHEMA(
                                    LOCATION => '{stage_path}/{file_key}',
                                    FILE_FORMAT => 'INGESTIQ.APP.CSV_INFER'
                                )
                            ) ORDER BY ORDER_ID
                        """).collect()
                        col_names = [r["COLUMN_NAME"] for r in schema_result]
                        col_refs = ", ".join([f'${i+1} AS "{name}"' for i, name in enumerate(col_names)])
                        preview = session.sql(f"""
                            SELECT {col_refs} FROM {stage_path}/{file_key}
                            (FILE_FORMAT => 'INGESTIQ.APP.CSV_PEEK')
                            LIMIT 50
                        """).collect()
                        st.session_state.file_preview = {"type": "csv", "data": preview}
                    elif ext == "json":
                        raw = session.sql(
                            f"SELECT $1 FROM {stage_path}/{selected_file.split('/')[-1]} (FILE_FORMAT => 'INGESTIQ.APP.JSON_PEEK') LIMIT 50"
                        ).collect()
                        rows = [json.loads(str(r[0])) for r in raw]
                        st.session_state.file_preview = {"type": "json", "rows": rows}
                    elif ext == "parquet":
                        preview = session.sql(
                            f"SELECT * FROM {stage_path}/{selected_file.split('/')[-1]} (FILE_FORMAT => 'INGESTIQ.APP.PARQUET_PEEK') LIMIT 50"
                        ).collect()
                        st.session_state.file_preview = {"type": "parquet", "data": preview}
                    elif ext == "pdf":
                        st.info("Use the **Documents** tab to parse PDF files with Cortex AI.")
                    else:
                        st.warning(f"Preview not supported for .{ext} files.")
                except Exception as e:
                    st.error(f"Preview error: {e}")

            if "file_preview" in st.session_state:
                pv = st.session_state.file_preview
                if pv["type"] == "csv":
                    st.dataframe(pv["data"], use_container_width=True)
                elif pv["type"] == "parquet":
                    st.dataframe(pv["data"], use_container_width=True)
                elif pv["type"] == "json":
                    rows = pv["rows"]
                    summary = []
                    for i, row in enumerate(rows):
                        flat = {}
                        for k, v in (row.items() if isinstance(row, dict) else enumerate([row])):
                            val = str(v)
                            flat[str(k)] = val[:80] + "..." if len(val) > 80 else val
                        flat["_row"] = i + 1
                        summary.append(flat)
                    st.markdown(f"**{len(rows)} records loaded** (values truncated to 80 chars)")
                    st.dataframe(summary, use_container_width=True)
                    row_idx = st.selectbox("Select row to inspect full JSON", range(len(rows)), format_func=lambda x: f"Row {x + 1}", key="json_row_select")
                    st.json(rows[row_idx])
        else:
            st.info("No files found in this stage. Upload files to get started.")

with tab_ingest:
    st.markdown('<div class="section-header">Ingest Data</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-desc">Auto-detect schema, generate SQL, and load data in one click. Supports CSV, JSON, and Parquet.</div>', unsafe_allow_html=True)

    st.markdown("**Source**")
    col1, col2, col3 = st.columns(3)
    with col1:
        ing_db = st.selectbox("Database", dbs, key="ing_db")
    with col2:
        ing_schemas = get_schemas(ing_db) if ing_db else []
        ing_schema = st.selectbox("Schema", ing_schemas, key="ing_schema")
    with col3:
        ing_stages = get_stages(ing_db, ing_schema) if ing_db and ing_schema else []
        ing_stage = st.selectbox("Stage", ing_stages, key="ing_stage")

    if ing_db and ing_schema and ing_stage:
        ing_stage_path = f"@{ing_db}.{ing_schema}.{ing_stage}"
        ing_files = list_stage_files(ing_stage_path)

        if ing_files:
            ing_file_names = [f["name"] for f in ing_files]
            selected_ing_file = st.selectbox("File to ingest", ing_file_names, key="ing_file")

            ext = selected_ing_file.lower().split(".")[-1] if selected_ing_file else ""

            st.markdown("")
            st.markdown("**Target**")
            target_col1, target_col2 = st.columns(2)
            with target_col1:
                target_db = st.selectbox("Target database", dbs, key="target_db")
            with target_col2:
                target_schemas = get_schemas(target_db) if target_db else []
                target_schema = st.selectbox("Target schema", target_schemas, key="target_schema")

            table_name = st.text_input("Target table name", value=re.sub(r'[^a-zA-Z0-9_]', '_', selected_ing_file.split("/")[-1].split(".")[0]).upper() if selected_ing_file else "")

            st.divider()
            st.markdown('<div class="section-header">Step 1: Analyze Schema</div>', unsafe_allow_html=True)

            json_as_variant = False
            if ext == "json":
                json_as_variant = st.checkbox("Load as single VARIANT column (recommended for nested JSON)", value=True, key="json_variant")

            if json_as_variant:
                st.session_state.inferred_columns = [
                    {"COLUMN_NAME": "RAW_DATA", "TYPE": "VARIANT", "NULLABLE": True},
                    {"COLUMN_NAME": "LOAD_TIMESTAMP", "TYPE": "TIMESTAMP_NTZ", "NULLABLE": False},
                ]
                st.session_state.json_variant_mode = True
                st.info("JSON will be loaded as a single VARIANT column with a LOAD_TIMESTAMP.")
            else:
                st.session_state.json_variant_mode = False
                if st.button("Detect schema", key="detect_schema_btn", type="primary"):
                    with st.spinner("Running INFER_SCHEMA..."):
                        try:
                            file_key = selected_ing_file.split("/")[-1]
                            if ext == "csv":
                                infer_ff = "'INGESTIQ.APP.CSV_INFER'"
                            elif ext == "json":
                                infer_ff = "'INGESTIQ.APP.JSON_INFER'"
                            elif ext == "parquet":
                                infer_ff = "'INGESTIQ.APP.PARQUET_INFER'"
                            else:
                                infer_ff = "'INGESTIQ.APP.CSV_INFER'"

                            schema_rows = session.sql(f"""
                                SELECT COLUMN_NAME, TYPE, NULLABLE, ORDER_ID
                                FROM TABLE(
                                    INFER_SCHEMA(
                                        LOCATION => '{ing_stage_path}/{file_key}',
                                        FILE_FORMAT => {infer_ff}
                                    )
                                ) ORDER BY ORDER_ID
                            """).collect()

                            st.session_state.inferred_columns = [
                                {"COLUMN_NAME": r["COLUMN_NAME"], "TYPE": r["TYPE"], "NULLABLE": r["NULLABLE"]}
                                for r in schema_rows
                            ]
                        except Exception as e:
                            st.error(f"Schema detection error: {e}")

            if "inferred_columns" in st.session_state and st.session_state.inferred_columns:
                cols_data = st.session_state.inferred_columns

                sc1, sc2 = st.columns([1, 4])
                with sc1:
                    st.markdown(f'<div class="stat-box"><div class="stat-value">{len(cols_data)}</div><div class="stat-label">Columns</div></div>', unsafe_allow_html=True)

                st.markdown("")
                all_varchar = st.checkbox("Override all datatypes to VARCHAR", key="all_varchar")

                sf_types = [
                    "VARCHAR", "NUMBER", "INT", "FLOAT", "DOUBLE", "BOOLEAN",
                    "DATE", "TIMESTAMP_NTZ", "TIMESTAMP_LTZ", "TIMESTAMP_TZ",
                    "VARIANT", "OBJECT", "ARRAY", "BINARY", "TEXT",
                ]

                edited_columns = []
                header_cols = st.columns([3, 3, 1])
                with header_cols[0]:
                    st.markdown("**Column Name**")
                with header_cols[1]:
                    st.markdown("**Data Type**")
                with header_cols[2]:
                    st.markdown("**Nullable**")

                for i, c in enumerate(cols_data):
                    row_cols = st.columns([3, 3, 1])
                    with row_cols[0]:
                        col_name = st.text_input(
                            "name", value=c["COLUMN_NAME"], key=f"col_name_{i}", label_visibility="collapsed"
                        )
                    with row_cols[1]:
                        if all_varchar:
                            st.text_input("type", value="VARCHAR", key=f"col_type_display_{i}", disabled=True, label_visibility="collapsed")
                            col_type = "VARCHAR"
                        else:
                            inferred = c["TYPE"].upper().split("(")[0].strip()
                            default_idx = sf_types.index(inferred) if inferred in sf_types else 0
                            col_type = st.selectbox(
                                "type", sf_types, index=default_idx, key=f"col_type_{i}", label_visibility="collapsed"
                            )
                    with row_cols[2]:
                        col_nullable = st.checkbox("null", value=bool(c["NULLABLE"]), key=f"col_null_{i}", label_visibility="collapsed")

                    edited_columns.append({"Column Name": col_name, "Data Type": col_type, "Nullable": col_nullable})

                st.session_state.edited_columns = edited_columns

                st.divider()
                st.markdown('<div class="section-header">Step 2: File Format</div>', unsafe_allow_html=True)

                use_existing_ff = False
                manual_ff = False
                chosen_ff = None

                ff_options = ["Auto-create", "Use existing", "Manual"]

                ff_choice = st.radio("File format option", ff_options, index=0, key="ff_choice", horizontal=True)

                if ff_choice == "Use existing":
                    use_existing_ff = True

                    all_ffs = []
                    try:
                        ff_rows = session.sql(f"SHOW FILE FORMATS IN {target_db}.{target_schema}").collect()
                        all_ffs = [r["name"] for r in ff_rows]
                    except Exception:
                        pass

                    if not all_ffs:
                        st.warning(f"No file formats found in **{target_db}.{target_schema}**. Try a different schema or use Auto-create.")
                    else:
                        chosen_ff = st.selectbox("Select file format", all_ffs, key="chosen_ff")

                        if st.button("Analyze compatibility", key="analyze_ff_btn"):
                            with st.spinner("Cortex AI analyzing file format compatibility..."):
                                try:
                                    file_key = selected_ing_file.split("/")[-1]
                                    sample = session.sql(
                                        f"SELECT $1 FROM {ing_stage_path}/{file_key} (FILE_FORMAT => 'INGESTIQ.APP.RAW_PEEK') LIMIT 5"
                                    ).collect()
                                    file_sample = "\n".join([str(r[0]) for r in sample])

                                    ff_desc = session.sql(f"DESCRIBE FILE FORMAT {target_db}.{target_schema}.{chosen_ff}").collect()
                                    ff_props = {r["property"]: r["property_value"] for r in ff_desc}
                                    ff_summary = "\n".join([f"  {k} = {v}" for k, v in ff_props.items()])

                                    ai_prompt = f"""You are a Snowflake expert. Analyze if this file format is compatible with the file sample below.

FILE SAMPLE (first 5 rows):
{file_sample[:2000]}

FILE EXTENSION: .{ext}

FILE FORMAT "{chosen_ff}" PROPERTIES:
{ff_summary[:3000]}

Respond in this exact JSON format:
{{"compatible": true or false, "confidence": "HIGH/MEDIUM/LOW", "reason": "one sentence explanation", "warnings": "any potential issues or empty string"}}

Only return the JSON, nothing else."""

                                    result = session.sql(f"""
                                        SELECT SNOWFLAKE.CORTEX.COMPLETE(
                                            'mistral-large2',
                                            '{ai_prompt.replace("'", "''")}'
                                        ) AS response
                                    """).collect()

                                    if result:
                                        resp_text = str(result[0]["RESPONSE"])
                                        try:
                                            json_match = re.search(r'\{.*\}', resp_text, re.DOTALL)
                                            ai_rec = json.loads(json_match.group()) if json_match else json.loads(resp_text)
                                        except Exception:
                                            ai_rec = {"compatible": False, "confidence": "LOW", "reason": resp_text, "warnings": ""}
                                        st.session_state.ff_recommendation = ai_rec
                                except Exception as e:
                                    st.error(f"Analysis error: {e}")

                        if "ff_recommendation" in st.session_state:
                            rec = st.session_state.ff_recommendation
                            is_compat = rec.get("compatible", False)
                            confidence = rec.get("confidence", "LOW")
                            reason = rec.get("reason", "")
                            warnings = rec.get("warnings", "")

                            conf_colors = {"HIGH": "#16a34a", "MEDIUM": "#d97706", "LOW": "#dc2626"}
                            conf_color = conf_colors.get(confidence, "#64748b")
                            bg_color = "#f0fdf4" if is_compat else "#fef2f2"
                            border_color = "#bbf7d0" if is_compat else "#fecaca"
                            status = "Compatible" if is_compat else "Not Compatible"

                            st.markdown(f"""
<div style="background:{bg_color}; border:1px solid {border_color}; border-radius:10px; padding:1rem; margin:0.5rem 0;">
    <div style="font-weight:700; font-size:1rem;">{status}: <code>{chosen_ff}</code>
        <span style="background:{conf_color}; color:white; padding:2px 8px; border-radius:10px; font-size:0.75rem; margin-left:0.5rem;">{confidence}</span>
    </div>
    <div style="color:#374151; font-size:0.85rem; margin-top:0.3rem;">{reason}</div>
    {"<div style='color:#d97706; font-size:0.8rem; margin-top:0.3rem;'>Warning: " + warnings + "</div>" if warnings else ""}
</div>""", unsafe_allow_html=True)
                        else:
                            st.caption("Click **Analyze compatibility** to check if this format works with your file.")
                elif ff_choice == "Manual":
                    manual_ff = True
                    st.markdown('<div class="section-desc">Configure file format options below.</div>', unsafe_allow_html=True)

                    manual_ff_name = st.text_input("File format name", value=f"FF_{table_name}", key="manual_ff_name")

                    if ext in ("csv", "tsv", "txt"):
                        mf_c1, mf_c2, mf_c3 = st.columns(3)
                        with mf_c1:
                            mf_compression = st.selectbox("Compression", ["AUTO", "GZIP", "BZ2", "BROTLI", "ZSTD", "DEFLATE", "RAW_DEFLATE", "NONE"], key="mf_compression")
                            mf_field_delimiter = st.text_input("Field delimiter", value=",", key="mf_field_delim")
                            mf_skip_header = st.number_input("Skip header lines", min_value=0, max_value=100, value=1, key="mf_skip_header")
                            mf_escape = st.text_input("Escape character", value="NONE", key="mf_escape")
                        with mf_c2:
                            mf_record_delimiter = st.text_input("Record delimiter", value="\\n", key="mf_record_delim")
                            mf_enclosed_by = st.selectbox("Field enclosed by", ["NONE", '"', "'"], key="mf_enclosed")
                            mf_skip_blank = st.checkbox("Skip blank lines", value=True, key="mf_skip_blank")
                            mf_null_if = st.text_input("NULL IF (comma-separated)", value="", key="mf_null_if")
                        with mf_c3:
                            mf_trim_space = st.checkbox("Trim space", value=False, key="mf_trim_space")
                            mf_error_on_col_count = st.checkbox("Error on column count mismatch", value=False, key="mf_err_col")
                            mf_encoding = st.selectbox("Encoding", ["UTF8", "UTF-16", "UTF-32", "WINDOWS1252", "ISO-8859-1"], key="mf_encoding")
                            mf_replace_invalid = st.checkbox("Replace invalid characters", value=False, key="mf_replace_inv")

                        enclosed_val = f"'{mf_enclosed_by}'" if mf_enclosed_by != "NONE" else "NONE"
                        escape_val = f"'{mf_escape}'" if mf_escape != "NONE" else "NONE"
                        null_if_clause = ""
                        if mf_null_if.strip():
                            null_vals = ", ".join([f"'{v.strip()}'" for v in mf_null_if.split(",")])
                            null_if_clause = f"\n  NULL_IF = ({null_vals})"

                        st.session_state.manual_ff_sql = f"""CREATE OR REPLACE FILE FORMAT {target_db}.{target_schema}.{manual_ff_name}
  TYPE = 'CSV'
  COMPRESSION = '{mf_compression}'
  FIELD_DELIMITER = '{mf_field_delimiter}'
  RECORD_DELIMITER = '{mf_record_delimiter}'
  SKIP_HEADER = {mf_skip_header}
  FIELD_OPTIONALLY_ENCLOSED_BY = {enclosed_val}
  ESCAPE = {escape_val}
  TRIM_SPACE = {str(mf_trim_space).upper()}
  SKIP_BLANK_LINES = {str(mf_skip_blank).upper()}
  ERROR_ON_COLUMN_COUNT_MISMATCH = {str(mf_error_on_col_count).upper()}
  ENCODING = '{mf_encoding}'
  REPLACE_INVALID_CHARACTERS = {str(mf_replace_invalid).upper()}{null_if_clause};"""
                        st.session_state.manual_ff_ref = f"{target_db}.{target_schema}.{manual_ff_name}"

                    elif ext == "json":
                        mf_c1, mf_c2 = st.columns(2)
                        with mf_c1:
                            mf_compression = st.selectbox("Compression", ["AUTO", "GZIP", "BZ2", "BROTLI", "ZSTD", "DEFLATE", "RAW_DEFLATE", "NONE"], key="mf_j_compression")
                            mf_strip_outer = st.checkbox("Strip outer array", value=True, key="mf_j_strip")
                            mf_strip_null = st.checkbox("Strip null values", value=False, key="mf_j_strip_null")
                        with mf_c2:
                            mf_ignore_utf8 = st.checkbox("Ignore UTF-8 errors", value=False, key="mf_j_utf8")
                            mf_allow_dup = st.checkbox("Allow duplicate keys", value=False, key="mf_j_dup")
                            mf_replace_inv = st.checkbox("Replace invalid characters", value=False, key="mf_j_replace")

                        st.session_state.manual_ff_sql = f"""CREATE OR REPLACE FILE FORMAT {target_db}.{target_schema}.{manual_ff_name}
  TYPE = 'JSON'
  COMPRESSION = '{mf_compression}'
  STRIP_OUTER_ARRAY = {str(mf_strip_outer).upper()}
  STRIP_NULL_VALUES = {str(mf_strip_null).upper()}
  IGNORE_UTF8_ERRORS = {str(mf_ignore_utf8).upper()}
  ALLOW_DUPLICATE = {str(mf_allow_dup).upper()}
  REPLACE_INVALID_CHARACTERS = {str(mf_replace_inv).upper()};"""
                        st.session_state.manual_ff_ref = f"{target_db}.{target_schema}.{manual_ff_name}"

                    elif ext == "parquet":
                        mf_c1, mf_c2 = st.columns(2)
                        with mf_c1:
                            mf_compression = st.selectbox("Compression", ["AUTO", "SNAPPY", "LZO", "NONE"], key="mf_p_compression")
                        with mf_c2:
                            mf_replace_inv = st.checkbox("Replace invalid characters", value=False, key="mf_p_replace")

                        st.session_state.manual_ff_sql = f"""CREATE OR REPLACE FILE FORMAT {target_db}.{target_schema}.{manual_ff_name}
  TYPE = 'PARQUET'
  COMPRESSION = '{mf_compression}'
  REPLACE_INVALID_CHARACTERS = {str(mf_replace_inv).upper()};"""
                        st.session_state.manual_ff_ref = f"{target_db}.{target_schema}.{manual_ff_name}"

                    with st.expander("Preview file format SQL", expanded=True):
                        st.code(st.session_state.get("manual_ff_sql", ""), language="sql")
                else:
                    st.info("A file format will be auto-created based on file type.")

                st.divider()
                st.markdown('<div class="section-header">Step 3: Generate & Load</div>', unsafe_allow_html=True)

                create_pipe = st.checkbox("Create Snowpipe for continuous loading", value=False)

                st.markdown("")
                if st.button("Generate SQL", key="gen_sql_btn", type="primary"):
                    file_key = selected_ing_file.split("/")[-1]
                    fqn = f"{target_db}.{target_schema}.{table_name}"

                    ff_sql = None
                    table_sql = None
                    copy_sql = None
                    pipe_sql = None
                    load_ff_sql = None

                    if use_existing_ff and chosen_ff:
                        ff_ref = f"{target_db}.{target_schema}.{chosen_ff}"
                        if ext == "csv":
                            load_ff_ref = f"{target_db}.{target_schema}.FF_{table_name}_LOAD"
                            load_ff_sql = f"CREATE OR REPLACE FILE FORMAT {load_ff_ref}\n  TYPE = 'CSV'\n  SKIP_HEADER = 1\n  FIELD_OPTIONALLY_ENCLOSED_BY = '\"';"  
                        else:
                            load_ff_ref = ff_ref
                    elif manual_ff:
                        ff_sql = st.session_state.get("manual_ff_sql")
                        ff_ref = st.session_state.get("manual_ff_ref", f"{target_db}.{target_schema}.FF_{table_name}")
                        load_ff_ref = ff_ref
                    else:
                        ff_ref = f"{target_db}.{target_schema}.FF_{table_name}"
                        if ext == "csv":
                            ff_sql = f"CREATE OR REPLACE FILE FORMAT {ff_ref}\n  TYPE = 'CSV'\n  PARSE_HEADER = TRUE\n  FIELD_OPTIONALLY_ENCLOSED_BY = '\"'\n  SKIP_BLANK_LINES = TRUE;"
                            load_ff_ref = f"{target_db}.{target_schema}.FF_{table_name}_LOAD"
                            load_ff_sql = f"CREATE OR REPLACE FILE FORMAT {load_ff_ref}\n  TYPE = 'CSV'\n  SKIP_HEADER = 1\n  FIELD_OPTIONALLY_ENCLOSED_BY = '\"';"
                        elif ext == "json":
                            ff_sql = f"CREATE OR REPLACE FILE FORMAT {ff_ref}\n  TYPE = 'JSON'\n  STRIP_OUTER_ARRAY = TRUE;"
                            load_ff_ref = ff_ref
                        elif ext == "parquet":
                            ff_sql = f"CREATE OR REPLACE FILE FORMAT {ff_ref}\n  TYPE = 'PARQUET';"
                            load_ff_ref = ff_ref

                    is_variant_mode = st.session_state.get("json_variant_mode", False)

                    if is_variant_mode:
                        table_sql = f"""CREATE OR REPLACE TABLE {fqn} (
    RAW_DATA VARIANT,
    LOAD_TIMESTAMP TIMESTAMP_NTZ DEFAULT CURRENT_TIMESTAMP()
);"""
                        copy_sql = f"""COPY INTO {fqn} (RAW_DATA)
  FROM {ing_stage_path}/{file_key}
  FILE_FORMAT = (FORMAT_NAME = '{load_ff_ref}')
  ON_ERROR = 'CONTINUE';"""
                    else:
                        edited_cols = st.session_state.get("edited_columns", [])
                        if edited_cols:
                            col_defs = ",\n    ".join([
                                f'"{c["Column Name"]}" {c["Data Type"]}' + ("" if c.get("Nullable", True) else " NOT NULL")
                                for c in edited_cols
                            ])
                            table_sql = f"CREATE OR REPLACE TABLE {fqn} (\n    {col_defs}\n);"
                        else:
                            table_sql = f"""CREATE OR REPLACE TABLE {fqn}
  USING TEMPLATE (
    SELECT ARRAY_AGG(OBJECT_CONSTRUCT(*))
    FROM TABLE(
      INFER_SCHEMA(
        LOCATION => '{ing_stage_path}/{file_key}',
        FILE_FORMAT => '{ff_ref}'
      )
    )
  );"""

                        if ext == "csv":
                            copy_sql = f"""COPY INTO {fqn}
  FROM {ing_stage_path}/{file_key}
  FILE_FORMAT = (FORMAT_NAME = '{load_ff_ref}')
  ON_ERROR = 'CONTINUE';"""
                        else:
                            copy_sql = f"""COPY INTO {fqn}
  FROM {ing_stage_path}/{file_key}
  FILE_FORMAT = (FORMAT_NAME = '{load_ff_ref}')
  MATCH_BY_COLUMN_NAME = CASE_INSENSITIVE
  ON_ERROR = 'CONTINUE';"""

                    if create_pipe:
                        pipe_name = f"{target_db}.{target_schema}.PIPE_{table_name}"
                        pipe_sql = f"""CREATE OR REPLACE PIPE {pipe_name}
  AUTO_INGEST = TRUE
  AS
  COPY INTO {fqn}
  FROM {ing_stage_path}
  FILE_FORMAT = (FORMAT_NAME = '{load_ff_ref}')
  {"MATCH_BY_COLUMN_NAME = CASE_INSENSITIVE" if ext != "csv" else ""}
  ON_ERROR = 'CONTINUE';"""

                    st.session_state.sql_ff = ff_sql
                    st.session_state.sql_load_ff = load_ff_sql
                    st.session_state.sql_table = table_sql
                    st.session_state.sql_copy = copy_sql
                    st.session_state.sql_pipe = pipe_sql
                    st.session_state.generated_sql = "done"

                if st.session_state.get("generated_sql") == "done":
                    has_ff = st.session_state.get("sql_ff") or st.session_state.get("sql_load_ff")
                    if has_ff:
                        with st.expander("File Format SQL", expanded=True):
                            if st.session_state.get("sql_ff"):
                                st.code(st.session_state.sql_ff, language="sql")
                            if st.session_state.get("sql_load_ff"):
                                st.code(st.session_state.sql_load_ff, language="sql")
                    else:
                        st.info(f"Using existing file format: **{chosen_ff}**")

                    with st.expander("Table Definition SQL", expanded=True):
                        st.code(st.session_state.sql_table, language="sql")

                    with st.expander("COPY INTO SQL", expanded=True):
                        st.code(st.session_state.sql_copy, language="sql")

                    if st.session_state.get("sql_pipe"):
                        with st.expander("Snowpipe SQL", expanded=True):
                            st.code(st.session_state.sql_pipe, language="sql")

                    st.markdown("")
                    if st.button("Execute All", key="exec_sql_btn", type="primary"):
                        with st.spinner("Running..."):
                            all_stmts = []
                            for key in ["sql_ff", "sql_load_ff", "sql_table", "sql_copy", "sql_pipe"]:
                                sql_val = st.session_state.get(key)
                                if sql_val:
                                    stmts = [s.strip() for s in sql_val.split(";") if s.strip() and not s.strip().startswith("--")]
                                    all_stmts.extend(stmts)

                            success_count = 0
                            for stmt in all_stmts:
                                try:
                                    session.sql(stmt).collect()
                                    success_count += 1
                                except Exception as e:
                                    st.error(f"Error: {e}")
                                    break
                            else:
                                st.success(f"All {success_count} statements executed successfully.")
                                st.balloons()
                                for key in ["sql_ff", "sql_load_ff", "sql_table", "sql_copy", "sql_pipe", "generated_sql", "inferred_columns"]:
                                    st.session_state.pop(key, None)
        else:
            st.info("No files found in this stage.")

with tab_docs:
    st.markdown('<div class="section-header">Extract Data from Documents</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-desc">Use Snowflake Cortex AI to parse PDFs, images, and documents into structured data.</div>', unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    with col1:
        doc_db = st.selectbox("Database", dbs, key="doc_db")
    with col2:
        doc_schemas = get_schemas(doc_db) if doc_db else []
        doc_schema = st.selectbox("Schema", doc_schemas, key="doc_schema")
    with col3:
        doc_stages = get_stages(doc_db, doc_schema) if doc_db and doc_schema else []
        doc_stage = st.selectbox("Stage", doc_stages, key="doc_stage")

    if doc_db and doc_schema and doc_stage:
        doc_stage_path = f"@{doc_db}.{doc_schema}.{doc_stage}"
        doc_files = list_stage_files(doc_stage_path)
        pdf_files = [f["name"] for f in doc_files if f["name"].lower().endswith((".pdf", ".docx", ".pptx", ".png", ".jpg", ".jpeg"))]

        if pdf_files:
            selected_doc = st.selectbox("Document to parse", pdf_files, key="doc_file")

            parse_mode = st.radio("Parse mode", ["LAYOUT", "OCR"], index=0, horizontal=True)

            parse_col1, parse_col2, _ = st.columns([1, 1, 3])
            with parse_col1:
                parse_btn = st.button("Parse document", key="parse_doc_btn", type="primary")
            with parse_col2:
                cancel_btn = st.button("Cancel", key="cancel_parse_btn")

            if cancel_btn:
                st.session_state.pop("parsing", None)
                st.session_state.pop("parsed_doc", None)
                st.info("Cancelled.")

            if parse_btn:
                file_key = selected_doc.split("/")[-1]

                cached = session.sql(f"""
                    SELECT content FROM INGESTIQ.APP.PARSED_DOCS_CACHE
                    WHERE stage_path = '{doc_stage_path}'
                      AND file_name = '{file_key}'
                      AND parse_mode = '{parse_mode}'
                """).collect()

                if cached:
                    content = json.loads(str(cached[0]["CONTENT"]))
                    if "errorInformation" in content:
                        session.sql(f"DELETE FROM INGESTIQ.APP.PARSED_DOCS_CACHE WHERE stage_path = '{doc_stage_path}' AND file_name = '{file_key}' AND parse_mode = '{parse_mode}'").collect()
                        st.warning("Previous parse had failed. Cleared cache. Click Parse again to retry.")
                    else:
                        st.success("Loaded from cache (instant)")
                        st.session_state.parsed_doc = content
                        st.session_state.parsed_doc_file = file_key
                        st.session_state.parsed_doc_stage = doc_stage_path
                else:
                    with st.spinner("Parsing with Cortex AI (first time, will be cached)..."):
                        try:
                            result = session.sql(f"""
                                SELECT SNOWFLAKE.CORTEX.PARSE_DOCUMENT(
                                    {doc_stage_path},
                                    '{file_key}',
                                    {{'mode': '{parse_mode}'}}
                                ) AS content
                            """).collect()

                            if result:
                                content = json.loads(str(result[0]["CONTENT"]))

                                if "errorInformation" in content:
                                    st.error(f"Parse failed: {content['errorInformation']}")
                                else:
                                    st.session_state.parsed_doc = content
                                    st.session_state.parsed_doc_file = file_key
                                    st.session_state.parsed_doc_stage = doc_stage_path

                                    content_str = str(result[0]["CONTENT"]).replace("'", "''")
                                    session.sql(f"""
                                        INSERT INTO INGESTIQ.APP.PARSED_DOCS_CACHE (stage_path, file_name, parse_mode, content)
                                        SELECT '{doc_stage_path}', '{file_key}', '{parse_mode}', PARSE_JSON('{content_str}')
                                    """).collect()
                                    st.success("Parsed and cached successfully.")
                        except Exception as e:
                            st.error(f"Parse error: {e}")

            if "parsed_doc" in st.session_state and st.session_state.get("parsed_doc_file") == selected_doc.split("/")[-1]:
                content = st.session_state.parsed_doc
                if "pages" in content:
                    st.markdown(f'<div class="stat-box" style="display:inline-block; margin: 0.5rem 0;"><div class="stat-value">{len(content["pages"])}</div><div class="stat-label">Pages Parsed</div></div>', unsafe_allow_html=True)
                    for page in content["pages"]:
                        with st.expander(f"Page {page['index'] + 1}"):
                            st.markdown(page["content"])
                elif "content" in content:
                    st.markdown(content["content"])

            st.divider()
            st.markdown('<div class="section-header">Extract to Table</div>', unsafe_allow_html=True)

            if "parsed_doc" in st.session_state and st.session_state.get("parsed_doc_file") == selected_doc.split("/")[-1]:
                extract_prompt = st.text_area(
                    "What data should be extracted?",
                    placeholder="e.g., Extract vendor name, invoice number, date, and total amount from each invoice",
                )

                ex_col1, ex_col2 = st.columns(2)
                with ex_col1:
                    doc_target_db = st.selectbox("Target database", dbs, key="doc_target_db")
                with ex_col2:
                    doc_target_schemas = get_schemas(doc_target_db) if doc_target_db else []
                    doc_target_schema = st.selectbox("Target schema", doc_target_schemas, key="doc_target_schema")
                doc_table_name = st.text_input("Target table name", key="doc_table_name")

                if extract_prompt and doc_table_name and st.button("Extract to table", key="extract_btn", type="primary"):
                    with st.spinner("Extracting with Cortex AI..."):
                        try:
                            file_key = selected_doc.split("/")[-1]
                            fqn = f"{doc_target_db}.{doc_target_schema}.{doc_table_name}"

                            parsed_content = st.session_state.parsed_doc
                            if "pages" in parsed_content:
                                doc_text = "\n\n".join([p["content"] for p in parsed_content["pages"]])
                            else:
                                doc_text = parsed_content.get("content", "")

                            doc_text_escaped = doc_text.replace("'", "''")[:15000]
                            prompt_escaped = extract_prompt.replace("'", "''")

                            extract_sql = f"""
CREATE OR REPLACE TABLE {fqn} AS
SELECT
    '{file_key}' AS source_file,
    SNOWFLAKE.CORTEX.COMPLETE(
        'mistral-large2',
        'Extract the following from this document: {prompt_escaped}. Return the result as a JSON object. Document: {doc_text_escaped}'
    ) AS extracted_data,
    CURRENT_TIMESTAMP() AS extracted_at;
"""
                            session.sql(extract_sql).collect()
                            st.success(f"Data extracted to **{fqn}**")
                            st.balloons()

                            preview = session.sql(f"SELECT * FROM {fqn} LIMIT 10").collect()
                            st.dataframe(preview)
                        except Exception as e:
                            st.error(f"Extraction error: {e}")
            else:
                st.info("Parse a document above first, then extract structured data here.")
        else:
            st.info("No supported documents found in this stage.")

with tab_qa:
    st.markdown('<div class="section-header">QA & Validate</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-desc">Clone tables for safe testing, run data quality checks, and clean up when done -- all at zero storage cost.</div>', unsafe_allow_html=True)

    qa_section = st.radio("", ["Create Clone", "Validate Data", "Manage Clones"], index=0, horizontal=True, key="qa_section")

    if qa_section == "Create Clone":
        clone_col1, clone_col2 = st.columns(2)

        with clone_col1:
            st.markdown("**Source**")
            src_db = st.selectbox("Database", dbs, key="src_db")
            src_schemas = get_schemas(src_db) if src_db else []
            src_schema = st.selectbox("Schema", src_schemas, key="src_schema")
            clone_type = st.radio("Clone level", ["Table", "Schema", "Database"], index=0, horizontal=True)
            if clone_type == "Table":
                src_tables = get_tables(src_db, src_schema) if src_db and src_schema else []
                src_table = st.selectbox("Table", src_tables, key="src_table")

        with clone_col2:
            st.markdown("**Target**")
            today = "20260323"
            if clone_type == "Database":
                clone_name = st.text_input("Clone name", value=f"{src_db}_QA_{today}")
            elif clone_type == "Schema":
                clone_name = st.text_input("Clone name", value=f"{src_schema}_QA_{today}")
            else:
                default_tbl = src_table if clone_type == "Table" and "src_table" in dir() and src_table else "TABLE"
                clone_name = st.text_input("Clone name", value=f"{default_tbl}_QA_{today}")

        if st.button("Create clone", key="clone_btn", type="primary"):
            with st.spinner("Creating zero-copy clone..."):
                try:
                    if clone_type == "Database":
                        sql = f"CREATE OR REPLACE DATABASE {clone_name} CLONE {src_db}"
                    elif clone_type == "Schema":
                        sql = f"CREATE OR REPLACE SCHEMA {src_db}.{clone_name} CLONE {src_db}.{src_schema}"
                    else:
                        sql = f"CREATE OR REPLACE TABLE {src_db}.{src_schema}.{clone_name} CLONE {src_db}.{src_schema}.{src_table}"
                    session.sql(sql).collect()
                    st.success(f"Clone created: **{clone_name}**")
                    st.balloons()
                    st.code(sql, language="sql")
                except Exception as e:
                    st.error(f"Clone error: {e}")

    elif qa_section == "Validate Data":
        st.markdown("**Select table to validate**")
        v_col1, v_col2, v_col3 = st.columns(3)
        with v_col1:
            v_db = st.selectbox("Database", dbs, key="v_db")
        with v_col2:
            v_schemas = get_schemas(v_db) if v_db else []
            v_schema = st.selectbox("Schema", v_schemas, key="v_schema")
        with v_col3:
            v_tables = get_tables(v_db, v_schema) if v_db and v_schema else []
            v_table = st.selectbox("Table", v_tables, key="v_table")

        if v_db and v_schema and v_table:
            v_fqn = f"{v_db}.{v_schema}.{v_table}"

            checks = st.multiselect("Validation checks", [
                "Row count",
                "Null check (all columns)",
                "Duplicate rows",
                "Column type summary",
                "AI quality assessment",
            ], default=["Row count", "Null check (all columns)", "Duplicate rows"], key="qa_checks")

            if st.button("Run validation", key="run_validation_btn", type="primary"):
                with st.spinner("Running checks..."):
                    results = []

                    if "Row count" in checks:
                        try:
                            rc = session.sql(f"SELECT COUNT(*) AS cnt FROM {v_fqn}").collect()
                            count = rc[0]["CNT"] if rc else 0
                            results.append({"Check": "Row Count", "Result": f"{count:,}", "Status": "PASS" if count > 0 else "WARN"})
                        except Exception as e:
                            results.append({"Check": "Row Count", "Result": str(e), "Status": "FAIL"})

                    if "Null check (all columns)" in checks:
                        try:
                            col_info = session.sql(f"""
                                SELECT COLUMN_NAME FROM {v_db}.INFORMATION_SCHEMA.COLUMNS
                                WHERE TABLE_SCHEMA = '{v_schema}' AND TABLE_NAME = '{v_table}'
                                ORDER BY ORDINAL_POSITION
                            """).collect()
                            cols = [r["COLUMN_NAME"] for r in col_info]
                            null_exprs = [f'SUM(CASE WHEN "{c}" IS NULL THEN 1 ELSE 0 END) AS "{c}_NULLS"' for c in cols]
                            null_sql = f"SELECT COUNT(*) AS total, {', '.join(null_exprs)} FROM {v_fqn}"
                            null_result = session.sql(null_sql).collect()
                            if null_result:
                                total = null_result[0]["TOTAL"]
                                for c in cols:
                                    nulls = null_result[0][f"{c}_NULLS"]
                                    pct = round(nulls / total * 100, 1) if total > 0 else 0
                                    status = "PASS" if pct == 0 else "WARN" if pct < 10 else "FAIL"
                                    results.append({"Check": f"Nulls: {c}", "Result": f"{nulls:,} ({pct}%)", "Status": status})
                        except Exception as e:
                            results.append({"Check": "Null Check", "Result": str(e), "Status": "FAIL"})

                    if "Duplicate rows" in checks:
                        try:
                            dup_result = session.sql(f"""
                                SELECT COUNT(*) AS total, COUNT(*) - COUNT(DISTINCT *) AS duplicates FROM (SELECT * FROM {v_fqn} LIMIT 50000)
                            """).collect()
                            if dup_result:
                                dups = dup_result[0]["DUPLICATES"]
                                total = dup_result[0]["TOTAL"]
                                pct = round(dups / total * 100, 1) if total > 0 else 0
                                status = "PASS" if dups == 0 else "WARN" if pct < 5 else "FAIL"
                                results.append({"Check": "Duplicate Rows", "Result": f"{dups:,} duplicates ({pct}%) in {total:,} sampled rows", "Status": status})
                        except Exception as e:
                            results.append({"Check": "Duplicate Rows", "Result": str(e), "Status": "FAIL"})

                    if "Column type summary" in checks:
                        try:
                            type_info = session.sql(f"""
                                SELECT COLUMN_NAME, DATA_TYPE, IS_NULLABLE
                                FROM {v_db}.INFORMATION_SCHEMA.COLUMNS
                                WHERE TABLE_SCHEMA = '{v_schema}' AND TABLE_NAME = '{v_table}'
                                ORDER BY ORDINAL_POSITION
                            """).collect()
                            for r in type_info:
                                results.append({"Check": f"Type: {r['COLUMN_NAME']}", "Result": f"{r['DATA_TYPE']} (nullable={r['IS_NULLABLE']})", "Status": "INFO"})
                        except Exception as e:
                            results.append({"Check": "Column Types", "Result": str(e), "Status": "FAIL"})

                    st.session_state.qa_results = results

                    if "AI quality assessment" in checks and results:
                        try:
                            checks_summary = "\n".join([f"- {r['Check']}: {r['Result']} [{r['Status']}]" for r in results])
                            ai_prompt = f"""You are a QA data engineer. Review these validation results for table {v_fqn} and provide:
1. A pass/fail verdict (1 sentence)
2. Top issues found (2-3 bullets)
3. Whether this data is safe to promote to production

VALIDATION RESULTS:
{checks_summary[:3000]}

Be concise. Use markdown."""

                            ai_result = session.sql(f"""
                                SELECT SNOWFLAKE.CORTEX.COMPLETE(
                                    'mistral-large2',
                                    '{ai_prompt.replace("'", "''")}'
                                ) AS response
                            """).collect()
                            if ai_result:
                                st.session_state.qa_ai_summary = str(ai_result[0]["RESPONSE"])
                        except Exception as e:
                            st.session_state.qa_ai_summary = f"AI assessment error: {e}"

            if "qa_results" in st.session_state:
                qa_r = st.session_state.qa_results
                pass_count = len([r for r in qa_r if r["Status"] == "PASS"])
                warn_count = len([r for r in qa_r if r["Status"] == "WARN"])
                fail_count = len([r for r in qa_r if r["Status"] == "FAIL"])

                m1, m2, m3 = st.columns(3)
                with m1:
                    st.markdown(f'<div class="stat-box"><div class="stat-value" style="color:#16a34a">{pass_count}</div><div class="stat-label">Passed</div></div>', unsafe_allow_html=True)
                with m2:
                    st.markdown(f'<div class="stat-box"><div class="stat-value" style="color:#d97706">{warn_count}</div><div class="stat-label">Warnings</div></div>', unsafe_allow_html=True)
                with m3:
                    st.markdown(f'<div class="stat-box"><div class="stat-value" style="color:#dc2626">{fail_count}</div><div class="stat-label">Failed</div></div>', unsafe_allow_html=True)

                st.markdown("")
                status_colors = {"PASS": "background:#f0fdf4;color:#16a34a", "WARN": "background:#fffbeb;color:#d97706", "FAIL": "background:#fef2f2;color:#dc2626", "INFO": "background:#f0f9ff;color:#0369a1"}
                for r in qa_r:
                    sc = status_colors.get(r["Status"], "")
                    st.markdown(f'<div style="display:flex;align-items:center;padding:0.4rem 0;border-bottom:1px solid #f1f5f9;"><span style="{sc};padding:2px 8px;border-radius:6px;font-size:0.7rem;font-weight:700;margin-right:0.8rem;min-width:40px;text-align:center;">{r["Status"]}</span><span style="font-weight:600;min-width:200px;">{r["Check"]}</span><span style="color:#64748b;font-size:0.85rem;">{r["Result"]}</span></div>', unsafe_allow_html=True)

                if "qa_ai_summary" in st.session_state:
                    st.divider()
                    st.markdown('<div class="section-header">AI Assessment</div>', unsafe_allow_html=True)
                    st.markdown(st.session_state.qa_ai_summary)

    elif qa_section == "Manage Clones":
        mg_col1, mg_col2 = st.columns(2)
        with mg_col1:
            mg_db = st.selectbox("Database", dbs, key="mg_db")
        with mg_col2:
            mg_schemas = get_schemas(mg_db) if mg_db else []
            mg_schema = st.selectbox("Schema", mg_schemas, key="mg_schema")

        if mg_db and mg_schema:
            if st.button("Find QA clones", key="find_clones_btn"):
                try:
                    clones_result = session.sql(f"""
                        SELECT TABLE_NAME, CREATED, ROW_COUNT, BYTES
                        FROM {mg_db}.INFORMATION_SCHEMA.TABLES
                        WHERE TABLE_SCHEMA = '{mg_schema}'
                          AND (TABLE_NAME LIKE '%QA%' OR TABLE_NAME LIKE '%_CLONE%')
                        ORDER BY CREATED DESC
                    """).collect()
                    if clones_result:
                        st.session_state.found_clones = [{"Table": r["TABLE_NAME"], "Created": r["CREATED"], "Rows": r["ROW_COUNT"], "Bytes": r["BYTES"]} for r in clones_result]
                    else:
                        st.session_state.found_clones = []
                        st.info("No QA clones found.")
                except Exception as e:
                    st.error(str(e))

            if "found_clones" in st.session_state and st.session_state.found_clones:
                st.dataframe(st.session_state.found_clones, use_container_width=True)

                clone_to_drop = st.selectbox("Select clone to drop", [c["Table"] for c in st.session_state.found_clones], key="clone_to_drop")
                confirm = st.checkbox(f"I confirm I want to DROP **{clone_to_drop}**", key="confirm_drop")

                if confirm and st.button("Drop clone", key="drop_clone_btn"):
                    try:
                        session.sql(f"DROP TABLE IF EXISTS {mg_db}.{mg_schema}.{clone_to_drop}").collect()
                        st.success(f"Dropped **{clone_to_drop}**")
                        st.session_state.pop("found_clones", None)
                    except Exception as e:
                        st.error(f"Drop error: {e}")

with tab_nl:
    st.markdown('<div class="section-header">Ask IngestIQ</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-desc">Describe what you want in plain English. IngestIQ generates the SQL for you.</div>', unsafe_allow_html=True)

    with st.expander("Example prompts"):
        ex1, ex2 = st.columns(2)
        with ex1:
            st.markdown("""
- *"Load my CSV files from @INGESTIQ.STAGING.UPLOAD_STAGE into a new table"*
- *"Parse the invoices PDF and extract vendor, amount, and date"*
""")
        with ex2:
            st.markdown("""
- *"Clone the SALES table for QA testing"*
- *"Show me what files are in @INGESTIQ.STAGING.UPLOAD_STAGE"*
""")

    user_input = st.text_input("What would you like to do?", key="nl_input", placeholder="e.g., Load my sales CSVs from S3 into a new table...")

    if user_input and st.button("Go", key="nl_go_btn", type="primary"):
        with st.spinner("Thinking..."):
            try:
                prompt = f"""You are IngestIQ, a Snowflake data ingestion assistant. Based on the user request below, generate the appropriate Snowflake SQL commands.

Available capabilities:
1. LIST files in stages
2. INFER_SCHEMA to detect column types
3. CREATE TABLE USING TEMPLATE to auto-create tables
4. COPY INTO to load data
5. CREATE PIPE for Snowpipe continuous loading
6. AI_PARSE_DOCUMENT to extract data from PDFs
7. CREATE TABLE ... CLONE for zero-copy clones
8. CREATE FILE FORMAT for CSV, JSON, Parquet

Rules:
- Use fully qualified names (database.schema.object)
- Default database: INGESTIQ, default schema: RAW
- Default stage: @INGESTIQ.STAGING.UPLOAD_STAGE
- For CSV: use INFER_SCHEMA with PARSE_HEADER=TRUE
- For PDFs: use AI_PARSE_DOCUMENT with LAYOUT mode
- For clones: append _QA_YYYYMMDD to the name
- Return ONLY valid Snowflake SQL, no explanations

User request: {user_input}

SQL:"""

                result = session.sql(f"""
                    SELECT SNOWFLAKE.CORTEX.COMPLETE(
                        'mistral-large2',
                        '{prompt.replace("'", "''")}'
                    ) AS response
                """).collect()

                if result:
                    response = str(result[0]["RESPONSE"])
                    st.session_state.nl_result = response

                    if "```sql" in response:
                        sql_match = re.search(r'```sql\s*(.*?)\s*```', response, re.DOTALL)
                        clean_sql = sql_match.group(1) if sql_match else response
                    elif "```" in response:
                        sql_match = re.search(r'```\s*(.*?)\s*```', response, re.DOTALL)
                        clean_sql = sql_match.group(1) if sql_match else response
                    else:
                        clean_sql = response

                    st.code(clean_sql, language="sql")

                    if st.button("Execute this SQL", key="nl_exec_btn", type="primary"):
                        stmts = [s.strip() for s in clean_sql.split(";") if s.strip() and not s.strip().startswith("--")]
                        for stmt in stmts:
                            try:
                                exec_result = session.sql(stmt).collect()
                                st.success("Executed successfully")
                                if exec_result:
                                    st.dataframe(exec_result)
                            except Exception as e:
                                st.error(f"Error: {e}")
            except Exception as e:
                st.error(f"Error: {e}")

with tab_profiler:
    st.markdown('<div class="section-header">AI Data Profiler</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-desc">One-click data quality report powered by Cortex AI. Uses sampling for instant results on any table size.</div>', unsafe_allow_html=True)

    prof_col1, prof_col2, prof_col3 = st.columns(3)
    with prof_col1:
        prof_db = st.selectbox("Database", dbs, key="prof_db")
    with prof_col2:
        prof_schemas = get_schemas(prof_db) if prof_db else []
        prof_schema = st.selectbox("Schema", prof_schemas, key="prof_schema")
    with prof_col3:
        prof_tables = get_tables(prof_db, prof_schema) if prof_db and prof_schema else []
        prof_table = st.selectbox("Table", prof_tables, key="prof_table")

    if prof_db and prof_schema and prof_table:
        prof_fqn = f"{prof_db}.{prof_schema}.{prof_table}"

        sample_col1, sample_col2 = st.columns([2, 3])
        with sample_col1:
            sample_size = st.selectbox("Sample size", [1000, 5000, 10000, 50000, "Full table"], index=2, key="prof_sample")

        if st.button("Run Profiler", key="run_profiler_btn", type="primary"):
            with st.spinner("Profiling..."):
                try:
                    col_info = session.sql(f"""
                        SELECT COLUMN_NAME, DATA_TYPE, IS_NULLABLE
                        FROM {prof_db}.INFORMATION_SCHEMA.COLUMNS
                        WHERE TABLE_SCHEMA = '{prof_schema}' AND TABLE_NAME = '{prof_table}'
                        ORDER BY ORDINAL_POSITION
                    """).collect()

                    if not col_info:
                        st.warning("No columns found.")
                    else:
                        columns = [r["COLUMN_NAME"] for r in col_info]
                        col_types = {r["COLUMN_NAME"]: r["DATA_TYPE"] for r in col_info}

                        if sample_size == "Full table":
                            sample_clause = ""
                            sample_label = "full table"
                        else:
                            sample_clause = f"LIMIT {sample_size}"
                            sample_label = f"{sample_size:,} row sample"

                        row_count_result = session.sql(f"SELECT COUNT(*) AS cnt FROM {prof_fqn}").collect()
                        total_rows = row_count_result[0]["CNT"] if row_count_result else 0

                        numeric_types = ("NUMBER", "DECIMAL", "NUMERIC", "INT", "INTEGER", "BIGINT", "SMALLINT", "TINYINT", "FLOAT", "DOUBLE", "REAL")
                        stat_parts = []
                        for col in columns:
                            safe_col = f'"{col}"'
                            dtype = col_types[col]
                            if dtype in numeric_types:
                                stat_parts.append(f"""SELECT '{col}' AS column_name, '{dtype}' AS data_type, COUNT(*) AS total, SUM(CASE WHEN {safe_col} IS NULL THEN 1 ELSE 0 END) AS nulls, COUNT(DISTINCT {safe_col}) AS distinct_vals, MIN({safe_col})::VARCHAR AS min_val, MAX({safe_col})::VARCHAR AS max_val, ROUND(AVG({safe_col}), 2)::VARCHAR AS mean_val FROM (SELECT {safe_col} FROM {prof_fqn} {sample_clause})""")
                            else:
                                stat_parts.append(f"""SELECT '{col}' AS column_name, '{dtype}' AS data_type, COUNT(*) AS total, SUM(CASE WHEN {safe_col} IS NULL THEN 1 ELSE 0 END) AS nulls, COUNT(DISTINCT {safe_col}) AS distinct_vals, MIN({safe_col})::VARCHAR AS min_val, MAX({safe_col})::VARCHAR AS max_val, NULL AS mean_val FROM (SELECT {safe_col} FROM {prof_fqn} {sample_clause})""")

                        full_query = " UNION ALL ".join(stat_parts)
                        stats = session.sql(full_query).collect()

                        profile_data = []
                        stats_summary = ""
                        for row in stats:
                            total = row["TOTAL"] or 0
                            nulls = row["NULLS"] or 0
                            null_pct = round((nulls / total * 100), 1) if total > 0 else 0
                            distinct = row["DISTINCT_VALS"] or 0
                            unique_pct = round((distinct / total * 100), 1) if total > 0 else 0
                            profile_data.append({
                                "Column": row["COLUMN_NAME"],
                                "Type": row["DATA_TYPE"],
                                "Nulls": nulls,
                                "Null %": null_pct,
                                "Distinct": distinct,
                                "Unique %": unique_pct,
                                "Min": row["MIN_VAL"],
                                "Max": row["MAX_VAL"],
                                "Mean": row["MEAN_VAL"] if row["MEAN_VAL"] else "-",
                            })
                            stats_summary += f"\n- {row['COLUMN_NAME']} ({row['DATA_TYPE']}): {null_pct}% nulls, {distinct} distinct, min={row['MIN_VAL']}, max={row['MAX_VAL']}"

                        st.session_state.profile_result = {
                            "data": profile_data,
                            "total_rows": total_rows,
                            "sample_label": sample_label,
                            "stats_summary": stats_summary,
                            "table": prof_fqn,
                            "col_count": len(columns),
                        }
                except Exception as e:
                    st.error(f"Profiling error: {e}")

        if "profile_result" in st.session_state:
            pr = st.session_state.profile_result

            m1, m2, m3, m4 = st.columns(4)
            with m1:
                st.markdown(f'<div class="stat-box"><div class="stat-value">{pr["total_rows"]:,}</div><div class="stat-label">Total Rows</div></div>', unsafe_allow_html=True)
            with m2:
                st.markdown(f'<div class="stat-box"><div class="stat-value">{pr["col_count"]}</div><div class="stat-label">Columns</div></div>', unsafe_allow_html=True)
            with m3:
                max_null = max([d["Null %"] for d in pr["data"]]) if pr["data"] else 0
                health_color = "#16a34a" if max_null < 5 else "#d97706" if max_null < 20 else "#dc2626"
                health_label = "Excellent" if max_null < 5 else "Good" if max_null < 20 else "Needs Attention"
                st.markdown(f'<div class="stat-box"><div class="stat-value" style="color:{health_color}">{health_label}</div><div class="stat-label">Data Health</div></div>', unsafe_allow_html=True)
            with m4:
                st.markdown(f'<div class="stat-box"><div class="stat-value">{pr["sample_label"]}</div><div class="stat-label">Profiled On</div></div>', unsafe_allow_html=True)

            st.markdown("")
            st.markdown("**Column Statistics**")
            st.dataframe(pr["data"], use_container_width=True)

            null_cols = [d for d in pr["data"] if d["Null %"] > 0]
            low_distinct = [d for d in pr["data"] if d["Unique %"] < 5 and d["Distinct"] > 0]

            if null_cols or low_distinct:
                flag_col1, flag_col2 = st.columns(2)
                with flag_col1:
                    if null_cols:
                        st.markdown("**Null Alerts**")
                        for nc in sorted(null_cols, key=lambda x: x["Null %"], reverse=True):
                            st.markdown(f'`{nc["Column"]}` -- **{nc["Null %"]}%** nulls ({nc["Nulls"]:,} rows)')
                with flag_col2:
                    if low_distinct:
                        st.markdown("**Low Cardinality** (potential categoricals)")
                        for lc in low_distinct:
                            st.markdown(f'`{lc["Column"]}` -- **{lc["Distinct"]}** distinct values ({lc["Unique %"]}%)')

            st.divider()
            st.markdown('<div class="section-header">AI Insights</div>', unsafe_allow_html=True)

            if st.button("Generate AI Summary", key="ai_profile_btn", type="primary"):
                with st.spinner("Cortex AI analyzing your data..."):
                    try:
                        ai_prompt = f"""You are a data quality expert. Analyze the profiling statistics below for the table {pr["table"]} and provide:
1. **Overall Assessment**: A 1-2 sentence quality summary
2. **Key Findings**: 3-5 bullet points about notable patterns
3. **Recommendations**: 2-3 actionable suggestions (data cleaning, indexing, clustering keys)
4. **PII Detection**: Flag any columns that might contain personally identifiable information based on column names and data patterns

TABLE: {pr["table"]}
TOTAL ROWS: {pr["total_rows"]:,}
COLUMN STATISTICS:
{pr["stats_summary"][:3000]}

Respond in clean markdown format."""

                        result = session.sql(f"""
                            SELECT SNOWFLAKE.CORTEX.COMPLETE(
                                'mistral-large2',
                                '{ai_prompt.replace("'", "''")}'
                            ) AS response
                        """).collect()

                        if result:
                            st.session_state.ai_profile_summary = str(result[0]["RESPONSE"])
                    except Exception as e:
                        st.error(f"AI analysis error: {e}")

            if "ai_profile_summary" in st.session_state:
                st.markdown(st.session_state.ai_profile_summary)

st.markdown("""
<div class="footer-text">
    <strong>IngestIQ</strong> &nbsp;|&nbsp; From files to insights, intelligently. &nbsp;|&nbsp; Cocothon 2026 &nbsp;|&nbsp; Built entirely with Cortex Code (COCO) &mdash; Snowflake Native, AI-Powered, Zero Infrastructure
</div>
""", unsafe_allow_html=True)
