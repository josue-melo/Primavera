
# Primavera

Primavera é um aplicativo desktop que converte áudios (por enquanto, somente arquivos MP3) em textos, prontos para copiar e usar em suas legendas, trabalhos ou o que quiser.

![Status](https://img.shields.io/badge/status-em%20desenvolvimento-yellow)
![Version](https://img.shields.io/badge/version-0.1.0-green)

## Interface do Primavera

![Interface do Primavera](Primavera.png)

## Funcionalidades disponíveis

- Seleção de arquivos de áudio
- 5 idiomas de transcrição disponíveis
- Conversão do áudio em texto
- Cópia do texto transcrito
- Exportação do texto escrito (em .txt)

## Importante

- O Primavera ainda está em fase de testes, então pode apresentar MUITOS bugs que eu ainda não descobri. Alguns bugs já são conhecidos, e já pretendo corrigi-los e adicionar novas funcionalidades.

- Um detalhe é que o travamento enquanto o arquivo está sendo transcrito é esperado, já que o sistema usa a mesma thread para rodar o app e para transcrever, causando tipo um engarrafamento. Isso já é algo que pretendo corrigir na próxima versão.

- O Primavera foi escrito usando Python, CustomTkinter para a interface e Whisper, da OpenAI, para transcrever os arquivos.

## Sobre o Primavera

Gosto de criar programas que me ajudem com algo no dia a dia. O Primavera surgiu quando eu precisava transcrever vários áudios para um trabalho de escola e acabei travando no meio, pois as ferramentas disponíveis tinham um limite de arquivos que podiam ser transcritos.

Então, criei uma versão básica de terminal, usando o Whisper da OpenAI para transcrever, em que se escrevia o caminho do arquivo e o terminal te entregava o áudio transcrito. Só funcionava uma vez, depois tinha que fechar e abrir de novo, além de não ser nada prático ficar pegando o caminho de cada áudio.

Depois desse perrengue com o trabalho, criei essa versão do Primavera, usando CustomTkinter para a interface e a lógica que já tinha criado para o terminal. Minha ideia é continuar melhorando isso, já que vai ser útil para fazer legendas em vários trabalhos.

Minha ideia é que tudo isso continue evoluindo até que eu feche ele completamente e parta para outro projeto maluco que vá me ajudar. Talvez pare de mexer nele constantemente quando chegar à versão 1.0.0, ou seja, à versão estável e top top do projeto.
