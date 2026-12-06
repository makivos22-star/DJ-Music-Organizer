# BeatDance Studio

**Versão experimental 0.1.0**

Aplicativo Windows que transforma uma música importada em um vídeo vertical de dança para redes sociais.

## O que está no protótipo

- Análise local de BPM, batidas e intensidade do áudio.
- Catálogo de 20 personagens fictícios originais.
- Seleção de até 6 personagens por vídeo.
- Exportação MP4 vertical em 720 × 1280, 30 FPS, com a música original.
- Coreografia procedural 2D que varia com o ritmo e a intensidade.

**Limitação desta versão:** os personagens são ilustrações 2D animadas por código, não modelos 3D completos. A sincronização rítmica é uma primeira versão e ainda precisa ser aprimorada para transições, viradas e drops mais complexos.

## Instalador para Windows

A compilação usa PyInstaller e Inno Setup 6. O instalador tem um identificador de aplicação estável e cria uma entrada de desinstalação do Windows, além de um atalho no Menu Iniciar e uma opção de atalho na Área de Trabalho.

Quando a compilação do GitHub Actions terminar com sucesso, baixe o artefato **BeatDance-Studio-Windows-Installer** na aba Actions. Ele contém:
- `BeatDance Studio Setup.exe`: instalador tradicional.
- `BeatDance-Studio-Portable.zip`: versão portátil.

### Como desinstalar

No Windows 10/11, abra **Configurações → Aplicativos → Aplicativos instalados**, procure **BeatDance Studio** e escolha **Desinstalar**. Também é possível remover pelo **Painel de Controle → Programas e Recursos** ou pelo atalho de desinstalação criado pelo Inno Setup.

O instalador pode aparecer como editor desconhecido porque ainda não tem assinatura digital Authenticode. Isso não impede a entrada na lista de aplicativos instalados, mas o Windows SmartScreen pode exibir um aviso.

## Desenvolvimento

O código-fonte está no pacote do projeto e é compilado por `.github/workflows/build-windows.yml`. O fluxo valida o ZIP por SHA-256, executa os testes, constrói o aplicativo e depois o instalador.

## Próximas etapas

1. Validar o instalador em uma máquina Windows limpa.
2. Melhorar a detecção de batidas, viradas e drops.
3. Criar mais coreografias específicas para cada personagem.
4. Evoluir gradualmente os personagens 2D para modelos 3D articulados.
