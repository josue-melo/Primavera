import whisper

def transcrever (caminho, saida=None, idioma=None):
    modelo = whisper.load_model("small")
    resultado = modelo.transcribe(caminho, language=idioma)

    texto = "\n".join(seg["text"].strip() for seg in resultado["segments"])

    if saida:
        with open(saida, "w", encoding="utf-8") as f:
            f.write(texto)

    return texto

