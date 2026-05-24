# =============================================================================
# utils/exceptions.py — User-facing errors (no raw tracebacks in the UI)
# =============================================================================


class DataLoadError(Exception):
    """Raised when an uploaded file cannot be parsed as a valid dataset."""


class PreprocessingError(Exception):
    """Raised when preprocessing configuration or data quality blocks the pipeline."""
