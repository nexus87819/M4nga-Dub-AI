# M4nga Dub AI

Open-source starter project for English-to-Hindi video dubbing with speaker diarization and multiple Hindi voices.

## Important reality check
This is a deployable starter, not a hosted service. Android is the control/upload device; AI processing runs on a server.
A 4-hour video needs substantial CPU/GPU, storage, and processing time. Free hosting providers generally impose time, memory, upload, or storage limits. No unlimited-free 4-hour processing is promised.

## Architecture
- FastAPI backend accepts MP4 uploads and creates jobs.
- FFmpeg extracts audio and later muxes the Hindi track with the original video.
- WhisperX transcribes and diarizes speakers (speaker labels such as SPEAKER_00).
- Translation is an adapter point: configure an open-source translation model/service.
- Piper TTS generates Hindi speech. Configure separate Hindi voice models for different speakers.
- Processing is chunk-oriented to avoid loading a 4-hour file into RAM.

## Android usage
Open the deployed frontend URL in Chrome on Android. Select an MP4 from Files, upload, and monitor job status.
For large files, use Wi-Fi and keep the browser open during upload. A resumable/chunked uploader is recommended before public production use.

## Run locally (server required)
1. Install Docker and Docker Compose on a Linux server with FFmpeg.
2. Put your chosen WhisperX, translation, and Hindi Piper model setup in the backend worker.
3. `docker compose up --build`
4. Open `http://SERVER-IP:8080`

This starter intentionally returns a clear "engine not configured" status until the model adapters are installed. It does not pretend that a frontend alone can dub video.

## Model / licensing notes
Check each model's license and usage terms before public or commercial deployment. Speaker diarization with pyannote may require a Hugging Face account/token and acceptance of model terms. Provide appropriate Hindi voice models and ensure you have rights to use any reference voices. Do not clone a real person's voice without permission.

## Production work still required
- Configure and test WhisperX + diarization.
- Configure an English-to-Hindi translation model.
- Install Hindi Piper voices and map one voice per speaker.
- Add resumable uploads, authentication, quotas, cleanup, job queue, and secure storage.
- Test long-video synchronization and subtitle timing.
