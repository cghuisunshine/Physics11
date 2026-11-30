#!/usr/bin/env python3
"""Rebuild only the optics review, preserving the independently edited notes."""
from pathlib import Path
from tempfile import TemporaryDirectory

from bc_study_pages import build_review
from build_optics_notes import CHAPTER


if __name__ == '__main__':
    with TemporaryDirectory(prefix='optics-review-') as directory:
        build_review(CHAPTER, Path(directory))
