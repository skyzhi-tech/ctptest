"""PyInstaller entrypoint for ctptest Windows executable."""

from pathlib import Path
import sys
import traceback


def _run_self_test(report_path: str | None = None) -> int:
    try:
        import sqlite3  # noqa: F401
        import tkinter  # noqa: F401
        import exsdk
        from exsdk import CtpAccount, ExApi  # noqa: F401
        from ctptest.gui import main  # noqa: F401

        dll_path = Path(exsdk.__file__).resolve().parent / "thosttraderapi_se.dll"
        if not dll_path.is_file():
            raise FileNotFoundError(f"Missing native CTP DLL: {dll_path}")

        if report_path:
            Path(report_path).write_text(
                f"OK\nexsdk={exsdk.__file__}\ndll={dll_path}\n",
                encoding="utf-8",
            )
        return 0
    except BaseException:
        if report_path:
            Path(report_path).write_text(
                f"FAIL\n{traceback.format_exc()}",
                encoding="utf-8",
            )
        return 1


def run() -> None:
    if len(sys.argv) >= 2 and sys.argv[1] == "--self-test":
        report = sys.argv[2] if len(sys.argv) >= 3 else None
        raise SystemExit(_run_self_test(report))

    from ctptest.gui import main

    main()


if __name__ == "__main__":
    run()
