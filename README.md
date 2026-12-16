# AI Studio

An open-source, local-first AI animation and production studio.

## Project Status

**Early development — Phase 0.5 completed.**

The first technical prototype successfully generated an 11.33-second vertical video using:

- Python 3.13
- Blender 5.2.5
- FFmpeg
- Windows built-in speech synthesis

Video output: 1080x1920, H.264 video, AAC audio.

This is an initial technical milestone, not a finished animation production system.

## Architecture

- studio-engine/ — Core engine and production pipeline.
- control-room/ — Planned management interface.
- docs/ — Project documentation.

## Development Principles

- Local-first architecture.
- Modular components.
- One heavy GPU task at a time.
- Verify tasks before declaring them complete.
- Protect original files and prevent silent overwrites.
- Human approval for sensitive operations.
- Original creative content and intellectual property.

## Planned Development

1. Core engine foundation.
2. Production task management and event logging.
3. Control Room interface.
4. Audio-first production pipeline.
5. Blender rendering integration.
6. AI-assisted creative workflows.
7. Automated short-video production.

Planned features are not implemented unless explicitly documented as completed.

## Requirements

The current prototype was tested on Windows with Python 3.13, Blender 5.2.5, and FFmpeg with H.264 support.

## License

MIT License. See [LICENSE](LICENSE).

## Disclaimer

AI Studio is an experimental project under active development. Features, architecture, and requirements may change.

## Current Prototype Limitations

- The initial voice-generation step uses Windows PowerShell and System.Speech.
- The initial Blender scene uses the factory-startup Cube and camera.
- These are prototype implementations and will be made configurable as development progresses.
