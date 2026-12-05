# Transcriptions Example

Transcribes a wav file with `create_transcription` (`POST /audio/transcriptions`) using the gateway's built-in local whisper engine (`local/whisper-tiny`), which needs no provider API key.

**Prerequisites:** the Inference Gateway must run with `AUDIO_ENABLED=true`. The first request downloads the engine and model - a `503` with a `Retry-After` header means it is still downloading, so retry after the given seconds.

## Usage

```bash
python main.py speech.wav
```

Prints the transcribed text.
