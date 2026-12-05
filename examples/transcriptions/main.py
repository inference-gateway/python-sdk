import sys

from inference_gateway import InferenceGatewayClient


def main() -> None:
    """Transcribe the wav file given on the command line with the local whisper engine."""
    client = InferenceGatewayClient("http://localhost:8080/v1")
    with open(sys.argv[1], "rb") as audio:
        print(
            client.create_transcription(audio, model="local/whisper-tiny", response_format="text")
        )


if __name__ == "__main__":
    main()
