# AssetBy Privacy Policy

Effective: 2 December 2026. Developer: BIDARVFX. Website and contact route: https://bidarvfx.com

AssetBy helps you retain digital asset sources, license evidence and project credits. There is no mandatory account, telemetry, advertising, data sale or developer-operated backend.

## Local information

AssetBy stores your projects, asset titles, authors/profile links, source/license links, excerpts, download basenames (not full computer paths), timestamps, tags, notes, manual edits and evidence in IndexedDB. Settings and permissions-related capture state are stored in chrome.storage.local. Explicit screenshots can contain whatever is visible on the selected source page; inspect it first to avoid capturing account information.

When automatic capture is enabled, content scripts on the individual sites you authorize read asset metadata following relevant download clicks. The downloads permission is used to correlate those clicks with completed downloads, including CDN redirects. The extension does not save your general download history or collect passwords, private messages, personal documents or unrelated browsing. Minimal unmatched click intents expire after two minutes; associated pending-download state is removed when the download completes or is interrupted. Cleanup occurs on relevant events/hourly maintenance and startup, not by continuous polling.

Same-origin asset preview images may be fetched without credentials after saving an asset, using the site permission you granted. The image server receives the network request (including the usual IP/connection metadata); no browsing or asset library is sent. Preview requests are bounded and resized locally. Cross-origin thumbnails are not fetched. The dashboard renders local previews and does not request remote image URLs.

## Optional support

AssetBy does not process payments. External support pages open only when requested and have their own privacy practices.

## Your controls and retention

You can disable capture, revoke each site's access, edit/delete records and export/import JSON backups. Records persist until you remove them or the browser deletes the extension's storage. Delete All Data removes AssetBy assets, projects, settings, and pending metadata. It never deletes downloaded files. Backups and exported credits are files you control, and may contain your notes and captured evidence. Uninstalling the extension can erase local data; back up first.

License evidence reflects observations at capture time. It is not legal advice, a certificate or a guarantee of rights. No user data is sent to BIDARVFX for analytics, advertising or resale. External source and support pages open only when requested and have their own privacy practices.

For a recognized Sketchfab archive download, AssetBy can use the exact model ID in its file URL to read metadata from a matching open Sketchfab model page if no click intent is available. The feature requires automatic capture and Sketchfab access. It checks matching Sketchfab tabs only when a recognized download occurs.
