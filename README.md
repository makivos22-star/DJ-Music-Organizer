# DJ Music Organizer

Organizador de coleção de música eletrônica para Windows.

## Gerar o instalador automaticamente

O workflow **Build DJ Music Organizer for Windows** já foi configurado em `.github/workflows/build-windows.yml`.

1. Baixe o arquivo **DJ-Music-Organizer-Source.zip** disponibilizado nesta conversa.
2. Abra a página principal deste repositório: https://github.com/makivos22-star/DJ-Music-Organizer
3. Clique em **Add file → Upload files**.
4. Arraste o ZIP para a página. Não descompacte o arquivo.
5. Clique em **Commit changes** para salvar na branch `main`.
6. O GitHub Actions iniciará a compilação automaticamente. Abra a aba **Actions**.
7. Na execução concluída, baixe o artefato **DJ-Music-Organizer-Windows-Installer**.

O artefato terá:
- `DJ Music Organizer Setup.exe`: instalador tradicional do Windows, com entrada em Aplicativos Instalados/Programas e Recursos, atalho no Menu Iniciar, desinstalador e opção de atalho na Área de Trabalho.
- `DJ-Music-Organizer-Portable.zip`: versão portátil.

## Aviso sobre SmartScreen e assinatura

O instalador é um pacote Inno Setup válido, mas isso não equivale a ter um editor verificado. Sem um certificado Authenticode confiável, o Windows pode mostrar “Editor desconhecido” ou um aviso do SmartScreen. Mesmo assinando, a reputação de um aplicativo novo pode levar tempo para acumular. A documentação atual da Microsoft explica esse comportamento:

- https://learn.microsoft.com/pt-br/windows/apps/package-and-deploy/smartscreen-reputation
- https://learn.microsoft.com/windows/apps/package-and-deploy/code-signing-options

O workflow aceita assinatura opcional por meio dos GitHub Actions Secrets `WINDOWS_CERTIFICATE_BASE64` e `WINDOWS_CERTIFICATE_PASSWORD`. Nunca coloque o certificado PFX ou sua senha no repositório.
