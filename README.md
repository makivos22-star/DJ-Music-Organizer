# BeatDance Studio

**Versão experimental 0.2.0**

Aplicativo Windows que transforma uma música importada em um videoclipe vertical de dança para redes sociais.

## Duração fixa de 1 minuto e 10 segundos

Todo vídeo é exportado com **70 segundos exatos**, em MP4 vertical 9:16, 720 × 1280 e 30 FPS.

- Se a música tiver menos de 70 segundos, o áudio e o ciclo visual se repetem até completar 1min10s.
- Se a música tiver mais de 70 segundos, o vídeo usa os primeiros 70 segundos.

A análise de BPM, batidas e intensidade faz os movimentos reagirem ao ritmo. Para manter o tempo de exportação razoável em computadores comuns, a animação é renderizada internamente em resolução menor e convertida ao formato final.

## O que está no protótipo

- Análise local de BPM, batidas e intensidade do áudio.
- Catálogo de 20 personagens fictícios originais.
- Seleção de até 6 personagens por vídeo.
- Coreografia procedural 2D que varia com ritmo e intensidade.

**Limitação desta versão:** os personagens são ilustrações 2D animadas por código, não modelos 3D completos. A sincronização rítmica ainda é uma primeira versão e será aprimorada para drops, viradas, transições e coreografias individuais.

## Instalador para Windows

A compilação usa PyInstaller e Inno Setup 6. O instalador tem um identificador de aplicação estável e cria uma entrada de desinstalação do Windows, um atalho no Menu Iniciar e uma opção de atalho na Área de Trabalho.

Quando a compilação do GitHub Actions terminar com sucesso, baixe o artefato **BeatDance-Studio-Windows-Installer** na aba Actions. Ele contém:
- `BeatDance Studio Setup.exe`: instalador tradicional.
- `BeatDance-Studio-Portable.zip`: versão portátil.

### Como desinstalar

No Windows 10/11, abra **Configurações → Aplicativos → Aplicativos instalados**, procure **BeatDance Studio** e escolha **Desinstalar**. Também é possível remover pelo **Painel de Controle → Programas e Recursos**.

O instalador ainda não tem assinatura digital Authenticode e pode aparecer como editor desconhecido no SmartScreen.

## Desenvolvimento

O pacote-fonte compactado está guardado como `source_package.b64`; o workflow confere seu tamanho e SHA-256 antes de extrair, executar testes, compilar o programa e criar o instalador.

## Próximas etapas

1. Testar o instalador em uma máquina Windows limpa.
2. Melhorar a detecção de batidas, viradas e drops.
3. Criar coreografias mais distintas para cada personagem.
4. Evoluir gradualmente os personagens 2D para modelos 3D articulados.
