import sys
import sysconfig
import typing

import modern_di
import pytest
import typer

import modern_di_typer
from tests.dependencies import Dependencies


@pytest.fixture
def app() -> typing.Iterator[typer.Typer]:
    app_ = typer.Typer()
    with modern_di.Container(groups=[Dependencies]) as container:
        modern_di_typer.setup_di(app_, container=container)
        yield app_


@pytest.fixture(scope="session", autouse=True)
def _check_gil_after_tests() -> typing.Iterator[None]:
    yield
    assert (
        sys.version_info < (3, 13) or not sysconfig.get_config_var("Py_GIL_DISABLED") or not sys._is_gil_enabled()  # noqa: SLF001
    ), "GIL was enabled during the test session"
