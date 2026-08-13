import io
import importlib
import streamlit as st

# Support both PyPDF2 and pypdf installations in a way that satisfies
# linters when the optional packages are not installed.
PdfReader = None
for _mod in ("PyPDF2", "pypdf"):
    try:
        module = importlib.import_module(_mod)
        PdfReader = getattr(module, "PdfReader")
        break
    except Exception:
        continue


# ============================================================
# PDF TEXT EXTRACTION
# ============================================================

def extract_pdf_text(uploaded_file):

    if uploaded_file is None:
        return ""

    if PdfReader is None:
        return "PDF Error: No PDF library available."

    try:

        pdf_bytes = uploaded_file.getvalue()

        if not pdf_bytes:
            return "PDF Error: Empty PDF file."

        reader = PdfReader(
            io.BytesIO(pdf_bytes)
        )

        if len(reader.pages) == 0:
            return "PDF Error: No pages found."

        pages = []

        for page_number, page in enumerate(
            reader.pages,
            start=1
        ):

            try:

                text = page.extract_text()

                if text:
                    pages.append(
                        f"\n--- Page {page_number} ---\n{text}"
                    )

            except Exception:
                continue

        result = "\n".join(pages).strip()

        if not result:

            return (
                "PDF Error: No readable text was found. "
                "If this is a scanned/image PDF, OCR is required."
            )

        return result

    except Exception as error:

        return (
            f"PDF Error: {error}"
        )


# ============================================================
# PDF INFORMATION
# ============================================================

def get_pdf_info(uploaded_file):

    if uploaded_file is None:
        return {
            "pages": 0,
            "size_mb": 0
        }

    if PdfReader is None:
        return {
            "pages": 0,
            "size_mb": 0
        }

    try:

        data = uploaded_file.getvalue()

        reader = PdfReader(
            io.BytesIO(data)
        )

        return {
            "pages": len(reader.pages),
            "size_mb": round(
                len(data) / (1024 * 1024),
                2
            )
        }

    except Exception:

        return {
            "pages": 0,
            "size_mb": 0
        }