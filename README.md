# BeatDance Studio

**Versão experimental 0.2.1**

Aplicativo Windows que transforma uma música importada em um videoclipe vertical de dança para redes sociais.

## Como converter sua música

1. Abra o BeatDance Studio.
2. Clique em **CONVERTER PARA VÍDEO • 1:10** no cabeçalho.
3. Escolha sua música.
4. Selecione de 1 a 6 personagens.
5. Escolha onde salvar o MP4, se necessário.
6. Clique novamente em **CONVERTER PARA VÍDEO • 1:10**. O botão inicia a geração e mostra o progresso na parte inferior.

Todo vídeo tem 70 segundos exatos, formato vertical 9:16, 720 × 1280 e 30 FPS:
- Música com menos de 70 segundos: áudio e ciclo visual se repetem até completar 1min10s.
- Música com mais de 70 segundos: são usados os primeiros 70 segundos.

## Protótipo atual

- Análise local de BPM, batidas e intensidade do áudio.
- Catálogo de 20 personagens fictícios originais.
- Seleção de até 6 personagens por vídeo.
- Coreografia procedural 2D que varia com ritmo e intensidade.

**Limitação:** os personagens são ilustrações 2D animadas por código, não modelos 3D completos. A sincronização rítmica ainda será aprimorada para drops, viradas e coreografias individuais.

## Instalação e desinstalação

A compilação usa PyInstaller e Inno Setup 6. O instalador cria uma entrada de desinstalação do Windows e atalhos.

No Windows, abra **Configurações → Aplicativos → Aplicativos instalados**, procure **BeatDance Studio** e escolha **Desinstalar**. O Painel de Controle → Programas e Recursos também pode ser usado.

O instalador ainda não tem assinatura digital Authenticode e pode aparecer como editor desconhecido no SmartScreen.

## Compilação

O código do protótipo está no pacote `source_package.b64`. O script `scripts/patch_conversion_button.py` aplica a correção de interface da versão 0.2.1 durante a compilação. O GitHub Actions executa os testes, compila o aplicativo e gera o instalador.

