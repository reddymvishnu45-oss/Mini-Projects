
import streamlit as st
import pandas as pd

from file_handler import process_files
from report_generator import generate_report


st.set_page_config(
    page_title="CodeLens",
    page_icon="🔍",
    layout="wide"
)


def clear_results():

    st.session_state.pop("results", None)


st.title("🔍 CodeLens")

st.caption("Python Static Code Analyzer")

st.divider()


uploaded_files = st.file_uploader(
    "Upload Python files or project ZIP files",
    type=["py", "zip"],
    accept_multiple_files=True,
    on_change=clear_results
)


if st.button(
    "Analyze Code",
    type="primary",
    disabled=not uploaded_files
):

    with st.spinner("Analyzing code..."):

        reports, errors = process_files(uploaded_files)

        st.session_state["results"] = (
            reports, errors
        )


if "results" in st.session_state:

    reports, errors = st.session_state["results"]

    if reports:

        st.success("Analysis completed.")

        total_functions = sum(
            len(r["Functions"]) for r in reports
        )

        total_lines = sum(
            r["Code Lines"] for r in reports
        )

        total_warnings = sum(
            len(r["Warnings"]) for r in reports
        )

        score = sum(
            r["Score"] for r in reports
        ) / len(reports)

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Files Analyzed", len(reports))
        col2.metric("Code Lines", total_lines)
        col3.metric("Functions", total_functions)
        col4.metric("Quality Score", f"{score:.1f}/100")

        st.divider()

        tab1, tab2, tab3 = st.tabs([
            "File Analysis",
            "Function Analysis",
            "Warnings"
        ])

        with tab1:

            records = [
                {
                    key: value
                    for key, value in report.items()
                    if key not in ("Functions", "Warnings")
                }
                for report in reports
            ]

            st.dataframe(pd.DataFrame(records))

        with tab2:

            functions = [
                function
                for report in reports
                for function in report["Functions"]
            ]

            if functions:

                df = pd.DataFrame(functions)

                st.dataframe(df)

                st.subheader("Function Complexity")

                top = df.nlargest(15, "Complexity").copy()

                top["Label"] = (
                    top["File"] + " : " + top["Function"]
                    + " (line " + top["Line"].astype(str) + ")"
                )

                st.bar_chart(
                    top.set_index("Label")["Complexity"]
                )

            else:

                st.info("No functions found.")

        with tab3:

            st.metric("Total Warnings", total_warnings)

            for report in reports:

                for warning in report["Warnings"]:

                    st.warning(
                        f"{report['File']} — {warning}"
                    )

            if total_warnings == 0:

                st.success("No warnings detected.")

    for error in errors:

        st.error(error)

    st.divider()

    report_text = generate_report(reports, errors)

    st.subheader("Download Report")

    st.download_button(
        "📥 Download TXT Report",
        data=report_text,
        file_name="analysis_report.txt",
        mime="text/plain"
    )

    with st.expander("Preview Report"):

        st.code(report_text, language="text")
