# rays-3d-rails-horizon

[Português](README.pt-BR.md)

> [!IMPORTANT]
> **FOR HORIZON ONLY.** This resource pack is made for [Horizon](https://playhorizon.dev), the Rust reimplementation of Minecraft: Java
> Edition. It is **not** meant for the original Minecraft, Fabric, Forge, NeoForge or Bedrock, and was not tested there.
>
> **Game version:** Minecraft **26.4.1**, on Horizon `nightly-2026-12-30-66610a2`.

The [RAY's 3D Rails](https://modrinth.com/resourcepack/rays-3d-rails) resource pack v3.8, converted with [Horizon Translator](https://github.com/merenotnoonereal/Horizon-Translator) 1.0.10 for
[Horizon](https://playhorizon.dev), the Rust reimplementation of Minecraft: Java Edition.

## Install

```bash
curl -fsSLO https://raw.githubusercontent.com/CaioSeniuk/rays-3d-rails-horizon/v1.0.0/RAYs_3D_Rails_v3.8-horizon.zip
horizon-launcher packs add RAYs_3D_Rails_v3.8-horizon.zip
```

In the game, open **Options → Resource Packs** and enable it.

## What the conversion changed

Only `pack.mcmeta`, out of 9,954 files. It now declares the pack formats in the form written by the converter
(`min_format` 15, `max_format` 999). Every model and texture is identical to the official pack.

## Known conflict

Vanilla Experience+ replaces the four rail types, so the 3D rails may not show up. Keep this pack above it.

## Compatibility

RAY's 3D Rails 3.8, Horizon `nightly-2026-12-30-66610a2`, Minecraft 26.4.1. Other versions were not tested.

## Is it safe?

[![Verify](https://github.com/CaioSeniuk/rays-3d-rails-horizon/actions/workflows/verify.yml/badge.svg)](https://github.com/CaioSeniuk/rays-3d-rails-horizon/actions/workflows/verify.yml)

Do not take our word for it: `python3 verify.py` compares this file with the author's download and fails if anything besides
`pack.mcmeta` differs. See [SECURITY.md](SECURITY.md).

## Tests

```bash
python3 -m unittest
```

## Credits and license

RAY's 3D Rails is by **xR4YM0ND** ([source](https://github.com/xR4YM0ND/RAYs-3D-Rails)), under the [MIT license](LICENSE). This project is not affiliated with the
author, Horizon or Horizon Translator.
