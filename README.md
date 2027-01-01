
# vigit

> Minimal TUI application for exploring and analyzing Git repositories directly from the terminal.

![License](https://img.shields.io/badge/license-GPL%20v3-blue.svg)
![Python](https://img.shields.io/badge/python-3.12-blue?logo=python&logoColor=yellow)
![Status](https://img.shields.io/badge/status-early%20development-orange)

## About

**vigit** is a lightweight terminal user interface (TUI) for exploring Git repositories, inspecting commit history, and analyzing repository files.

Written in Python using curses, vigit provides a minimal, keyboard-driven interface focused on simplicity and repository inspection.

## Features

### Git Browser

- Interactive commit history navigation.
- Detailed commit information.
- Direct parent commit inspection.
- Changed files overview.
- File-based diff viewer.

### Repository Analyzer

- Analysis of Git-tracked files.
- Analysis of the local filesystem.
- Pattern-based detection of potentially sensitive or unwanted files.
- Separate results for Git and filesystem analysis.

### Interface

- Minimal terminal-based interface.
- Keyboard-driven navigation.
- Built-in help.

## Requirements

- Python 3.12
- Git
- A terminal with curses support

## Installation

Clone the repository:

```sh
git clone <repository-url>
cd vigit
chmod +x vigit
```

## Usage

Navigate to a Git repository and run vigit:

```sh
/path/to/vigit/vigit
```

## Keybindings

| Key | Action |
| --- | --- |
| `j` | Move down |
| `k` | Move up |
| `Enter` | Select |
| `p` | View parent commits |
| `d` | View changes |
| `a` | Open repository analyzer |
| `h` | Open help |
| `q` | Quit |

Some keybindings are context-dependent.

## Known Limitations

- Parent commit inspection is limited to direct parents.
- Repository analysis is based on file names and paths rather than file contents.
- Analyzer results are heuristic and may contain false positives.

## Project Status

vigit is a personal open-source project in early development.

The core functionality is implemented, but the architecture, interface, and feature set may change over time.

Development continues without a fixed release schedule.

## License

This project is licensed under the GNU General Public License v3.0.

See [LICENSE](LICENSE) for details.
