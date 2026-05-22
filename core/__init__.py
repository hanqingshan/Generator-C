# core/__init__.py
"""
Core novel generation module.
Contains the main logic for architecture, blueprint, chapter generation and finalization.
"""
from .architecture import Novel_architecture_generate
from .blueprint import Chapter_blueprint_generate
from .chapter import (
    get_last_n_chapters_text,
    summarize_recent_chapters,
    get_filtered_knowledge_context,
    build_chapter_prompt,
    generate_chapter_draft
)
from .finalization import finalize_chapter, enrich_chapter_text
from .knowledge import import_knowledge_file
from .vectorstore import clear_vector_store

__all__ = [
    'Novel_architecture_generate',
    'Chapter_blueprint_generate',
    'get_last_n_chapters_text',
    'summarize_recent_chapters',
    'get_filtered_knowledge_context',
    'build_chapter_prompt',
    'generate_chapter_draft',
    'finalize_chapter',
    'enrich_chapter_text',
    'import_knowledge_file',
    'clear_vector_store'
]