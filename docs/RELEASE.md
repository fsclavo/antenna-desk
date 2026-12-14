# Release checklist

AntennaDesk is distributed as a Python wheel/sdist, a Linux AppImage, a Debian
package, a Windows NSIS installer, and a Windows portable onedir zip. `nec2c` is
bundled in the native packages and remains an external runtime dependency for
the wheel. The initial release is unsigned; signing is optional and deferred
until project keys are configured.

The frozen native bundles include the optional MoMWire worker. Build them
with Python 3.12+; the build scripts install the `solvers` extra
automatically. MoMWire stays experimental and is not the default.

## Versioning

The package version is single-sourced from `src/antennadesk/__init__.py`
through Hatchling. Update `__version__` before tagging. The release workflow is
triggered by a `v*` tag and publishes the artifacts to the GitHub release.

## Required checks and release preflight

The source of truth for required checks, advisory jobs, timeouts, coverage
floors, and the local gate is
[`QUALITY_GATES.md`](QUALITY_GATES.md). The branch protection and tag ruleset
settings are recorded there; the required check names live in
`.github/required_checks.json` and must match the CI workflow.

The release workflow starts with a `release-preflight` job. It resolves the tag
commit, reads the check runs for that commit through
`scripts/check_required_checks.py`, and fails unless every required check is
present, complete, and `success`. It also verifies that the
`ANTENNADESK_REQUIRE_SOLVER` gate remains configured in CI and that the solver
and coverage checks remain in the required manifest. The publish job depends on
`release-preflight`, so a tag whose required CI is red, pending beyond the
preflight window, or missing cannot publish. Do not bypass that gate for a
normal release.

## Desktop identity

The canonical desktop ID and icon name are both `antennadesk`, matching
`packaging/antennadesk.desktop`. `QGuiApplication.setDesktopFileName("antennadesk")`
runs after `QApplication(sys.argv)` and before the first window, so Wayland's
`app_id` and X11's `_GTK_APPLICATION_ID`/`_KDE_NET_WM_DESKTOP_FILE` resolve to
the installed entry for both source and frozen runs. Keep
`StartupWMClass=AntennaDesk` as the X11 fallback and `Icon=antennadesk` in the
entry. Do not pass the `.desktop` suffix to `setDesktopFileName()`.

Packaging must keep the desktop entry and icons aligned:

- Debian: `usr/share/applications/antennadesk.desktop`,
  `usr/share/icons/hicolor/scalable/apps/antennadesk.svg`, and
  `usr/share/icons/hicolor/256x256/apps/antennadesk.png`.
- AppImage: root `antennadesk.desktop`, `antennadesk.svg`, `antennadesk.png`,
  `.DirIcon`, plus the same application/icon paths under `usr/share/`.
- Keep `Exec=antennadesk`, `Icon=antennadesk`, and
  `StartupWMClass=AntennaDesk` in the desktop entry.

## Build the Python package

```bash
uv sync --locked --python 3.12
uv build --out-dir dist
```

Artifacts:

- `dist/antennadesk-<version>.tar.gz`
- `dist/antennadesk-<version>-py3-none-any.whl`

## Build the Linux AppImage

Requirements:

- `uv`
- `appimagetool` on `PATH`, or `APPIMAGETOOL=/path/to/appimagetool`
- a built `nec2c` at `spikes/phase0/build/nec2c`, or `NEC2C=/path/to/nec2c`
- PyInstaller, installed by `uv run --group packaging`
- optionally `APPIMAGE_RUNTIME_FILE=/path/to/runtime-x86_64` to pin the AppImage
  runtime instead of letting `appimagetool` download the current one

```bash
bash spikes/phase0/scripts/build_nec2c.sh
packaging/build_appimage.sh
```

The result is `dist/AntennaDesk-<version>-x86_64.AppImage` plus a `.sha256`
file. PyInstaller is a packaging-only dependency; its license (GPL-2.0-or-later
with the bootloader exception) is compatible with this project.

## Build the Debian package

Requirements:

- `uv`
- `dpkg-deb`
- a built `nec2c` at `spikes/phase0/build/nec2c`, or `NEC2C=/path/to/nec2c`
- PyInstaller, installed by `uv run --group packaging`

```bash
bash spikes/phase0/scripts/build_nec2c.sh
packaging/build_deb.sh
```

The result is `dist/antennadesk_<version>_<arch>.deb` plus a `.sha256` file.
Development versions are normalized with `~` (for example
`0.2.0.dev0` becomes `0.2.0~dev0`) so they sort before the final release. The
package installs the frozen bundle under `/opt/antennadesk`, with
`/usr/bin/antennadesk` as the launcher, the desktop entry, icons, copyright,
and a generated Debian changelog.

## License notices

Every native artifact includes:

- `COPYING`, the GPL-3.0 text;
- `licenses/THIRD_PARTY_NOTICES.md`;
- `licenses/LGPL-3.0.txt`;
- the installed license files for the bundled Python dependencies;
- `licenses/nec2c/` with the pinned source tarball and Windows patch, or a
  `SOURCE.txt` with the exact URL and commit.

`packaging/collect_bundle_licenses.py` collects them and
`packaging/check_bundle_licenses.py` fails the build if a required notice is
missing. The Debian package also installs the notices under
`/usr/share/doc/antennadesk`.

## Build the Windows bundle and installer

Requirements:

- `uv`
- MSYS2/UCRT64 for `nec2c.exe`
- NSIS (`makensis.exe`), for example `choco install nsis -y`
- PyInstaller, installed by `uv run --group packaging`

```powershell
bash spikes/phase0/scripts/build_nec2c_windows.sh
packaging\build_windows.ps1
```

The script builds the PyInstaller onedir bundle, the portable zip, and the NSIS
installer:

- `dist/AntennaDesk-<version>-windows-x86_64-setup.exe` plus `.sha256`;
- `dist/AntennaDesk-<version>-windows-x86_64.zip` plus `.sha256`.

The installer is defined in `packaging/windows/antennadesk.nsi`. It installs
under `Program Files\AntennaDesk`, creates Start Menu and Desktop shortcuts, and
registers an uninstaller in Add/Remove Programs. The zip contains the same
bundle for portable use.

## Smoke tests

Wheel:

```bash
python -m venv /tmp/antennadesk-release
/tmp/antennadesk-release/bin/pip install dist/*.whl
/tmp/antennadesk-release/bin/python -c "import antennadesk; print(antennadesk.__version__)"
/tmp/antennadesk-release/bin/python -m antennadesk.ui.app --version
```

AppImage:

```bash
APPIMAGE_EXTRACT_AND_RUN=1 dist/AntennaDesk-*.AppImage --version
APPIMAGE_EXTRACT_AND_RUN=1 dist/AntennaDesk-*.AppImage --check-solver
APPIMAGE_EXTRACT_AND_RUN=1 dist/AntennaDesk-*.AppImage --check-momwire
(cd dist && sha256sum -c *.AppImage.sha256)
```

For a headless launch check, run the GUI offscreen for a few seconds and
expect `timeout` to terminate it (exit code 124, not a crash):

```bash
QT_QPA_PLATFORM=offscreen APPIMAGE_EXTRACT_AND_RUN=1 \
  timeout 10s dist/AntennaDesk-*.AppImage
```

Debian package:

```bash
dpkg-deb --info dist/antennadesk_*.deb
dpkg-deb --contents dist/antennadesk_*.deb | less
rm -rf /tmp/antennadesk-deb
dpkg-deb --extract dist/antennadesk_*.deb /tmp/antennadesk-deb
/tmp/antennadesk-deb/opt/antennadesk/AntennaDesk --version
/tmp/antennadesk-deb/opt/antennadesk/AntennaDesk --check-solver
/tmp/antennadesk-deb/opt/antennadesk/AntennaDesk --check-momwire
(cd dist && sha256sum -c *.deb.sha256)
```

Windows:

```powershell
build\pyinstaller-dist\AntennaDesk\AntennaDesk.exe --version
build\pyinstaller-dist\AntennaDesk\AntennaDesk.exe --check-solver
build\pyinstaller-dist\AntennaDesk\AntennaDesk.exe --check-momwire
Get-FileHash dist\AntennaDesk-*-windows-x86_64.zip -Algorithm SHA256
Get-FileHash dist\AntennaDesk-*-windows-x86_64-setup.exe -Algorithm SHA256

$installer = (Get-ChildItem "dist\AntennaDesk-*-windows-x86_64-setup.exe" | Select-Object -First 1).FullName
Start-Process -FilePath $installer -ArgumentList "/S" -Wait
$installed = Join-Path $env:ProgramFiles "AntennaDesk\AntennaDesk.exe"
& $installed --version
& $installed --check-solver
& $installed --check-momwire
Start-Process -FilePath (Join-Path $env:ProgramFiles "AntennaDesk\Uninstall.exe") `
  -ArgumentList "/S" -Wait
```

The release workflow runs the same install, shortcut, installed-app smoke, and
uninstall check before uploading the installer.

## Clean local build artifacts

For clean-room validation, build outside the repository:

```bash
rm -rf /tmp/antennadesk-build /tmp/antennadesk-dist
BUILD_DIR=/tmp/antennadesk-build DIST_DIR=/tmp/antennadesk-dist \
  packaging/build_deb.sh
# ...run the smoke tests...
rm -rf /tmp/antennadesk-build /tmp/antennadesk-dist
```

To remove artifacts produced in the repository, including orphan `.deb`,
AppImage, Windows installer and zip, wheel, sdist, and `build/` files, run:

```bash
packaging/clean_artifacts.sh
```

This leaves `spikes/phase0/build/nec2c` in place because the test suite and
local builds use it.

The GUI uses `nec2c` from `NEC2C`, `PATH`, or the directory next to the
application executable. The native bundles place `nec2c` next to the
executable; the wheel installer must provide it separately. Use
**Tools → Locate NEC2C...** if automatic discovery fails.

## Signing (optional, deferred)

Signing is optional, is not required for the initial release, and requires
project-owned keys. Unsigned releases still publish SHA-256 checksums for
integrity verification.

### GPG-signed release artifacts

The release workflow can import a GPG key and create detached ASCII-armored
signatures for the wheel, sdist, AppImage, `.deb`, Windows zip, and Windows
installer:

- `GPG_PRIVATE_KEY`: ASCII-armored private key.
- `GPG_KEY_ID`: fingerprint or email of the signing key.
- `GPG_PASSPHRASE`: optional passphrase.

When `GPG_PRIVATE_KEY` is configured, the workflow runs
`packaging/sign_artifacts.sh` before publishing and uploads the `.asc` files.
To sign locally:

```bash
GPG_KEY_ID=<fingerprint> packaging/sign_artifacts.sh
gpg --verify dist/AntennaDesk-*.AppImage.asc dist/AntennaDesk-*.AppImage
```

### AppImage embedded signature

Set `APPIMAGE_SIGN_KEY=<gpg-key-id>` when running
`packaging/build_appimage.sh` to also sign the AppImage with `appimagetool`.
This is independent of the detached `.asc` signatures.

### Windows Authenticode

Set `WINDOWS_SIGN_CERT` to a `.pfx` path, `WINDOWS_SIGN_PASSWORD`, and
optionally `WINDOWS_TIMESTAMP_URL` before running
`packaging/build_windows.ps1`. The script signs `AntennaDesk.exe`, `nec2c.exe`,
and the generated installer with SHA-256 and a timestamp server.

In the release workflow, set `WINDOWS_SIGN_CERT_BASE64` to the base64-encoded
`.pfx`; the job decodes it to a temporary file, signs the binaries, and removes
the certificate file.

### Debian repository signing

Individual `.deb` signing is not automated. Sign the repository `Release`
metadata for APT, or use `debsigs` if detached package signatures are required.
The detached GPG signatures from `packaging/sign_artifacts.sh` provide
artifact-level verification.

The release workflow builds unsigned artifacts when the corresponding secrets
are absent.

## Supported targets

- Linux with Python 3.11–3.13; the AppImage and `.deb` bundle their own Python
  runtime.
- Debian/Ubuntu systems with `libc6 >= 2.35` for the `.deb`.
- Windows with Python 3.11–3.13; the installer and zip bundle their own Python
  runtime.
- The UI uses PySide6 below 6.12; do not raise that pin without re-running the
  shutdown regression tests in ADR-0025.
- `ezdxf` is an optional export dependency but is installed with the package
  for DXF export.

## Release steps

1. Run the local quality gate from [`QUALITY_GATES.md`](QUALITY_GATES.md):
   `uv run ruff check .`, `uv run ruff format --check .`, `uv run mypy`,
   `uv run mypy --config-file mypy_ui.ini`, and
   `NEC2C=... ANTENNADESK_REQUIRE_SOLVER=1 uv run pytest`.
2. Run the coverage gate from [`QUALITY_GATES.md`](QUALITY_GATES.md) with
   branch coverage and `--precision=2`; keep the package and critical-file
   floors green and upload `coverage.xml` even on failure. The
   `ANTENNADESK_REQUIRE_SOLVER=1` flag makes skipped or deselected solver tests
   fail instead of producing a green gate; the tag preflight verifies that the
   required solver checks are configured.
3. Update the current-state block in `docs/STATUS.md` (release, schema,
   container, baseline) and `CHANGELOG.md`; update `__version__`; run
   `uv run pytest tests/unit/test_documentation_truth.py -q`.
4. Build and test the wheel, AppImage, Debian package, Windows installer, and
   Windows zip.
5. Tag `v<version>` and push the tag. Wait for the tag's CI checks and the
   `release-preflight` job to pass; publish depends on both.
6. Verify the release workflow attached all artifacts and checksums.
7. Record the candidate gate, visual QA, artifact smoke tests, and checksums in
   `docs/archive/releases/RELEASE_QA_<version>.md`, and record known limitations and
   experimental templates in the release notes.
8. For the initial release, signing may be skipped; keep the SHA-256 checksums
   and note that signatures are deferred.

## Current limitations

- The initial native packages are unsigned. Verify the published SHA-256
  checksums. GPG and Windows Authenticode signing remain available as an
  optional later step when project-owned keys are configured.
- No live VNA/hardware control.
- Some template families remain experimental or published/heuristic rather than
  strictly reference-backed. See `docs/VALIDATION_PLAN.md`.
