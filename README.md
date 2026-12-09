# RTK GCP for WebODM

A starter WebODM plugin for RTK ground control point (GCP) workflows. The current version provides a plugin menu entry and an authenticated landing page. It does not yet import, transform, validate, or export GCP data.

## Install in WebODM

1. Download or build a ZIP containing the `rtk-gcp` folder as the archive's single top-level folder.
2. In WebODM, open **Administration → Plugins**.
3. Choose **Load Plugin (.zip)** and select the archive.
4. Activate **RTK GCP**. The plugin page appears in the main menu.

## Develop

For local development, copy this folder into the WebODM checkout's `coreplugins/rtk-gcp` directory and run WebODM in development mode. See the [WebODM plugin development guide](https://docs.webodm.org/plugin-development-guide/).

## Project status

This is an initial project scaffold. The intended GCP file formats, coordinate reference system handling, and workflow are still to be defined.

## License

MIT. See [LICENSE](LICENSE).
