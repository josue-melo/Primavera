import whisper


def transcribe(path, exit=None, language=None):
    model = whisper.load_model("small")
    result = model.transcribe(path, language=language)

    text = "\n".join(
        seg["text"].strip()
        for seg in result["segments"]
    )

    if exit:
        with open(exit, "w", encoding="utf-8") as f:
            f.write(text)

    return text