# main.py
# -*- coding: utf-8 -*-
"""
AI Novel Generator - Main Entry Point
A powerful novel generation tool powered by Large Language Models.
"""
import customtkinter as ctk
from ui import NovelGeneratorGUI


def main() -> None:
    """Initialize and run the Novel Generator application."""
    app = ctk.CTk()
    gui = NovelGeneratorGUI(app)
    app.mainloop()


if __name__ == "__main__":
    main()
