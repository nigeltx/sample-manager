"""Start the app: python -m dsm"""
import logging
import sys


def main() -> int:
    if len(sys.argv) >= 3 and sys.argv[1] == "--selftest":     # the clean-PC check run by the release workflow
        from dsm.selftest import run
        return run(sys.argv[2])
    from dsm import APP_NAME, __version__
    from dsm.logs import install_excepthook, setup
    setup()
    logging.getLogger("dsm").info("Starting %s %s", APP_NAME, __version__)
    install_excepthook()
    from PySide6.QtWidgets import QApplication
    from dsm.settings import Settings
    from dsm.ui.main_window import MainWindow
    app = QApplication(sys.argv)
    app.setApplicationName(APP_NAME)
    app.setStyle("Fusion")
    w = MainWindow(Settings.load())
    w.show()
    import os
    from PySide6.QtWidgets import QMessageBox
    from dsm.settings import app_dir
    moved = os.path.join(os.path.dirname(app_dir()), "StudioManager", "Samples", "library.db")
    if os.path.exists(moved):             # 1.1.1: Studio Manager 0.6 has its own copy of this library
        QMessageBox.information(w, APP_NAME, "Samples has moved into Studio Manager (its SAMPLES section).\n\n"
                                "This Sample Manager still works, as a fallback, on the same Drive library — but types, "
                                "tags and History you change here aren't seen in Studio Manager, or the other way round.")
    w.updates.start()           # checks GitHub for a new version, as set in Help ▾ › Update settings
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
