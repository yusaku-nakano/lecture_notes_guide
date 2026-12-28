# VS Code Setup for Lecture Notes

The lecture notes use colored callout blocks (key points, examples, derivations, and so on). VS Code needs two extensions to show them in its markdown preview.

## Extensions

| Extension | ID | What it does |
| --- | --- | --- |
| **Markdown GitHub Alerts & Obsidian Callouts** (v0.2.2) | `saeris.markdown-github-alerts` | Marketplace extension that turns `> [!key]`, `> [!example]` and so on into callout blocks |
| **Lecture Note Styles** (v1.1.1) | `local.lecture-note-styles` | Custom style-only extension that adds the colors, emoji, labels, highlights and spacing. Its files are in [vscode-extension/](vscode-extension/) |

Highlights (`<mark>…</mark>`) don't need an extension of their own. VS Code already supports them, and **Lecture Note Styles** (v1.1.0 or newer) sets their color. From v1.1.1, it also keeps highlights with equations from showing in bold. If you installed an older version, install the `.vsix` file again.

No Python, Homebrew or npm packages are needed to view the notes, and no VS Code settings need to change.

## Install on another computer

1. Copy this whole folder to the other computer.

2. Open a terminal in this folder and run:

   ```bash
   code --install-extension vscode-extension/lecture-note-styles.vsix
   ```

   This also installs the marketplace extension, so you need an internet connection.

3. If VS Code was already open, run **Developer: Reload Window** from the Command Palette (`Cmd+Shift+P`).

If the `code` command isn't found, open the Extensions panel in VS Code, click the `…` menu, choose **Install from VSIX…** and pick `vscode-extension/lecture-note-styles.vsix`.

## Preview a note

Open the note and press `Cmd+Shift+V`. To check that the setup works, preview [Sample_Lecture_Note_Aerodynamics.md](Sample_Lecture_Note_Aerodynamics.md): key points should have a red frame, examples should be blue, and highlights should be yellow and not bold.

## Change the styles

1. Edit `vscode-extension/lecture-notes.css`.
2. Increase the version number in `vscode-extension/package.json`.
3. Run `vscode-extension/build_vsix.py` with Python 3 to rebuild the `.vsix` file.
4. Install it again with the command above, then reload the window.

## Uninstall

Run these in order, because the first extension depends on the second:

```bash
code --uninstall-extension local.lecture-note-styles
```

```bash
code --uninstall-extension saeris.markdown-github-alerts
```

The notes still open without the extensions, but the callouts show as plain block quotes starting with `[!key]`, `[!example]` and so on. Highlights fall back to VS Code's default color, and the ones with equations turn bold.
