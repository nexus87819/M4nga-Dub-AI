# M4nga Dub AI — Phase 1

A mobile-first, clean white frontend for the M4nga Dub AI project.

## What Phase 1 includes
- Android-friendly responsive interface
- MP4/video file picker
- English → Hindi language selection
- Natural Hindi male/female voice preference display
- Backend health-check against the Render API
- Starter job/status/download UI hooks

## Important limitations
This is a frontend milestone, not a completed dubbing product.
The currently deployed backend reports `engine: starter-not-configured`.
Automatic transcription, translation, speaker diarization, Hindi voice generation, synchronization, and final MP4 rendering are NOT implemented by this frontend.
The `/api/jobs` request contract may need to be adapted to the backend's actual schema. The UI reports errors instead of pretending a job succeeded.

## Deploy frontend on Render
1. Push the contents of this project to your GitHub repository.
2. In Render, choose **New + → Static Site**.
3. Connect `nexus87819/M4nga-Dub-AI`.
4. Branch: `main`.
5. Root Directory: `frontend`.
6. Build Command: leave empty.
7. Publish Directory: `.` (a single dot).
8. Create Static Site.
9. Open the generated `.onrender.com` URL.

The existing backend Web Service stays separate. Do not replace it with this Static Site.

## Run locally
Open `frontend/index.html` in a browser, or serve the folder with any static file server.

## API URL
The interface defaults to `https://m4nga-dub-ai.onrender.com`. Change it in the API URL field if your service URL changes.
