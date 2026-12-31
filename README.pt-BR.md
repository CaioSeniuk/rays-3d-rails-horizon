# rays-3d-rails-horizon

[English](README.md)

> [!IMPORTANT]
> **SOMENTE PARA O HORIZON.** Este pacote de textura é para o [Horizon](https://playhorizon.dev), a reimplementação do Minecraft: Java Edition em
> Rust. **Não** é para o Minecraft original, Fabric, Forge, NeoForge ou Bedrock, e não foi testado neles.
>
> **Versão do jogo:** Minecraft **26.4.1**, no Horizon `nightly-2026-12-30-66610a2`.

O pacote de textura [RAY's 3D Rails](https://modrinth.com/resourcepack/rays-3d-rails) v3.8, convertido com o [Horizon Translator](https://github.com/merenotnoonereal/Horizon-Translator) 1.0.10 para o
[Horizon](https://playhorizon.dev), a reimplementação do Minecraft: Java Edition em Rust.

## Instalar

```bash
curl -fsSLO https://raw.githubusercontent.com/CaioSeniuk/rays-3d-rails-horizon/v1.0.0/RAYs_3D_Rails_v3.8-horizon.zip
horizon-launcher packs add RAYs_3D_Rails_v3.8-horizon.zip
```

No jogo, abra **Opções → Pacotes de recursos** e ative-o.

## O que a conversão mudou

Só o `pack.mcmeta`, de 9,954 arquivos. Ele agora declara os formatos do pacote do jeito que o conversor grava
(`min_format` 15, `max_format` 999). Todos os modelos e texturas são idênticos aos do pacote oficial.

## Conflito conhecido

O Vanilla Experience+ substitui os quatro tipos de trilho, e os trilhos 3D podem não aparecer. Deixe este pacote acima dele.

## Compatibilidade

RAY's 3D Rails 3.8, Horizon `nightly-2026-12-30-66610a2`, Minecraft 26.4.1. Outras versões não foram testadas.

## É seguro?

[![Verify](https://github.com/CaioSeniuk/rays-3d-rails-horizon/actions/workflows/verify.yml/badge.svg)](https://github.com/CaioSeniuk/rays-3d-rails-horizon/actions/workflows/verify.yml)

Não acredite só na nossa palavra: `python3 verify.py` compara este arquivo com o download do autor e falha se algo além do
`pack.mcmeta` for diferente. Veja o [SECURITY.pt-BR.md](SECURITY.pt-BR.md).

## Testes

```bash
python3 -m unittest
```

## Créditos e licença

O RAY's 3D Rails é de **xR4YM0ND** ([código](https://github.com/xR4YM0ND/RAYs-3D-Rails)), sob a [licença MIT](LICENSE). Este projeto não tem ligação com o autor,
com o Horizon nem com o Horizon Translator.
