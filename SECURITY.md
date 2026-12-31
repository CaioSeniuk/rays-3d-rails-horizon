# Security

[Português](SECURITY.pt-BR.md)

This repository publishes a resource pack: models, textures and text. Installing it runs no script from here.

- **Check it yourself:** clone the repository, read `verify.py` and run `python3 verify.py`. It downloads the official pack
  from Modrinth, checks its SHA-512 and lists every file that differs. It installs and changes nothing.
- **Public checks:** [GitHub Actions](https://github.com/CaioSeniuk/rays-3d-rails-horizon/actions/workflows/verify.yml) runs the same
  comparison on every change and every week.
- **What this does not prove:** it shows that we only changed `pack.mcmeta`; it does not review the original pack.

Found a problem? [Open an issue](https://github.com/CaioSeniuk/rays-3d-rails-horizon/issues).
