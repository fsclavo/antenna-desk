# SPDX-FileCopyrightText: 2026 Fernando Sclavo
# SPDX-License-Identifier: GPL-3.0-or-later
"""Construction sheet dialog."""

from __future__ import annotations

import base64
import tempfile
from pathlib import Path

from PySide6.QtCore import QUrl
from PySide6.QtGui import QImage, QTextDocument
from PySide6.QtWidgets import (
    QFileDialog,
    QHBoxLayout,
    QMessageBox,
    QPushButton,
    QTextBrowser,
    QWidget,
)

from ...domain.design.preflight import PreflightReport
from ...domain.projects.project import DesignVariant, Project
from ...domain.simulation.result import SimulationResult
from ...presentation.units import DisplayUnits
from ...reporting.construction_sheet import (
    render_construction_sheet,
    write_construction_sheet,
)
from ..construction_package import write_construction_package
from ..construction_pdf import write_construction_pdf
from ..help import apply_help
from ..i18n import Translator
from ..theme import LIGHT_PALETTE
from ..widgets.tool_dialog import ToolDialogFrame


def _png_data_uri(image: QImage) -> str | None:
    if image.isNull():
        return None
    with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as handle:
        path = Path(handle.name)
    try:
        if not image.save(str(path)):
            return None
        encoded = base64.b64encode(path.read_bytes()).decode("ascii")
        return f"data:image/png;base64,{encoded}"
    finally:
        path.unlink(missing_ok=True)


class ConstructionDialog(ToolDialogFrame):
    def __init__(
        self,
        translator: Translator,
        project: Project,
        design: DesignVariant,
        result: SimulationResult | None,
        parent: QWidget | None = None,
        *,
        figure_image: QImage | None = None,
        auxiliary_image: QImage | None = None,
        isometric_image: QImage | None = None,
        figure_svg: bytes | None = None,
        auxiliary_svg: bytes | None = None,
        isometric_svg: bytes | None = None,
        auxiliary_kind: str | None = None,
        preflight: PreflightReport | None = None,
        display_units: DisplayUnits | None = None,
    ) -> None:
        super().__init__(
            title=translator.t("construction.title"),
            initial_size=(820, 720),
            parent=parent,
        )
        self._translator = translator
        self._display_units = display_units
        self._project = project
        self._design = design
        self._result = result
        self._preflight = preflight
        self._figure_image = figure_image
        self._auxiliary_image = auxiliary_image
        self._isometric_image = isometric_image
        self._figure_svg = figure_svg
        self._auxiliary_svg = auxiliary_svg
        self._isometric_svg = isometric_svg
        self._auxiliary_kind = auxiliary_kind
        self._figure_data_uri = _png_data_uri(figure_image) if figure_image else None
        self._auxiliary_data_uri = _png_data_uri(auxiliary_image) if auxiliary_image else None
        self._isometric_data_uri = _png_data_uri(isometric_image) if isometric_image else None
        self._browser = QTextBrowser(self)
        self._browser.setPalette(LIGHT_PALETTE)
        self._browser.setStyleSheet("QTextBrowser { background: #ffffff; color: #222222; }")
        self._browser.setOpenExternalLinks(False)
        preview_uri = "construction-figure" if figure_image is not None else None
        auxiliary_preview = "installation-view" if auxiliary_image is not None else None
        document = QTextDocument(self._browser)
        if figure_image is not None:
            document.addResource(
                QTextDocument.ResourceType.ImageResource,
                QUrl("construction-figure"),
                figure_image,
            )
        if auxiliary_image is not None:
            document.addResource(
                QTextDocument.ResourceType.ImageResource,
                QUrl("installation-view"),
                auxiliary_image,
            )
        if isometric_image is not None:
            document.addResource(
                QTextDocument.ResourceType.ImageResource,
                QUrl("isometric-view"),
                isometric_image,
            )
        document.setHtml(
            render_construction_sheet(
                project,
                design,
                result,
                figure_png_data_uri=preview_uri,
                auxiliary_png_data_uri=auxiliary_preview,
                isometric_png_data_uri="isometric-view" if isometric_image is not None else None,
                auxiliary_kind=self._auxiliary_kind,
                labeler=translator.report,
                language=translator.language.value,
                preflight=self._preflight,
                display_units=self._display_units,
            )
        )
        self._browser.setDocument(document)

        self._save = QPushButton(translator.t("construction.save"), self)
        self._save_pdf = QPushButton(translator.t("construction.save_pdf"), self)
        self._save_package = QPushButton(translator.t("construction.save_package"), self)
        apply_help(self._save, translator, "construction.save_html")
        apply_help(self._save_pdf, translator, "construction.save_pdf")
        apply_help(self._save_package, translator, "construction.save_package")
        self._close = QPushButton(translator.t("action.close"), self)
        self._save.clicked.connect(self._save_html)
        self._save_pdf.clicked.connect(self._save_pdf_file)
        self._save_package.clicked.connect(self._save_package_file)
        self._close.clicked.connect(self.accept)
        buttons = QHBoxLayout()
        buttons.addStretch(1)
        buttons.addWidget(self._save)
        buttons.addWidget(self._save_pdf)
        buttons.addWidget(self._save_package)
        buttons.addWidget(self._close)

        self.content_layout.addWidget(self._browser, 1)
        self.footer_layout.addLayout(buttons)

    def _save_html(self) -> None:
        suggested = f"{self._project.name}-{self._design.name}-construction.html".replace(
            "/", "-"
        ).replace("\\", "-")
        filename, _ = QFileDialog.getSaveFileName(
            self,
            self._translator.t("dialog.construction_title"),
            str(Path.home() / suggested),
            self._translator.t("dialog.html_filter"),
        )
        if not filename:
            return
        path = Path(filename)
        if path.suffix.lower() not in {".html", ".htm"}:
            path = path.with_suffix(".html")
        try:
            write_construction_sheet(
                self._project,
                self._design,
                self._result,
                path,
                figure_png_data_uri=self._figure_data_uri,
                auxiliary_png_data_uri=self._auxiliary_data_uri,
                isometric_png_data_uri=self._isometric_data_uri,
                auxiliary_kind=self._auxiliary_kind,
                preflight=self._preflight,
                display_units=self._display_units,
            )
        except Exception as exc:
            QMessageBox.critical(
                self,
                self._translator.t("construction.title"),
                self._translator.t("error.export", message=str(exc)),
            )
            return
        QMessageBox.information(
            self,
            self._translator.t("construction.title"),
            self._translator.t("status.exported"),
        )

    def _save_pdf_file(self) -> None:
        suggested = f"{self._project.name}-{self._design.name}-construction.pdf".replace(
            "/", "-"
        ).replace("\\", "-")
        filename, _ = QFileDialog.getSaveFileName(
            self,
            self._translator.t("dialog.pdf_title"),
            str(Path.home() / suggested),
            self._translator.t("dialog.pdf_filter"),
        )
        if not filename:
            return
        path = Path(filename)
        if path.suffix.lower() != ".pdf":
            path = path.with_suffix(".pdf")
        try:
            write_construction_pdf(
                self._translator,
                self._project,
                self._design,
                self._result,
                path,
                figure_image=self._figure_image,
                auxiliary_image=self._auxiliary_image,
                isometric_image=self._isometric_image,
                figure_svg=self._figure_svg,
                auxiliary_svg=self._auxiliary_svg,
                isometric_svg=self._isometric_svg,
                auxiliary_kind=self._auxiliary_kind,
                preflight=self._preflight,
                display_units=self._display_units,
            )
        except Exception as exc:
            QMessageBox.critical(
                self,
                self._translator.t("construction.title"),
                self._translator.t("error.export", message=str(exc)),
            )
            return
        QMessageBox.information(
            self,
            self._translator.t("construction.title"),
            self._translator.t("status.exported"),
        )

    def _save_package_file(self) -> None:
        suggested = f"{self._project.name}-{self._design.name}-construction.zip".replace(
            "/", "-"
        ).replace("\\", "-")
        filename, _ = QFileDialog.getSaveFileName(
            self,
            self._translator.t("dialog.zip_title"),
            str(Path.home() / suggested),
            self._translator.t("dialog.zip_filter"),
        )
        if not filename:
            return
        path = Path(filename)
        if path.suffix.lower() != ".zip":
            path = path.with_suffix(".zip")
        try:
            write_construction_package(
                self._translator,
                self._project,
                self._design,
                self._result,
                path,
                figure_image=self._figure_image,
                auxiliary_image=self._auxiliary_image,
                isometric_image=self._isometric_image,
                figure_svg=self._figure_svg,
                auxiliary_svg=self._auxiliary_svg,
                isometric_svg=self._isometric_svg,
                auxiliary_kind=self._auxiliary_kind,
                preflight=self._preflight,
                display_units=self._display_units,
            )
        except Exception as exc:
            QMessageBox.critical(
                self,
                self._translator.t("construction.title"),
                self._translator.t("error.export", message=str(exc)),
            )
            return
        QMessageBox.information(
            self,
            self._translator.t("construction.title"),
            self._translator.t("status.exported"),
        )
