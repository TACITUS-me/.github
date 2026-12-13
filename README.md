# TACITUS organization documentation

This repository powers the [TACITUS GitHub organization profile](https://github.com/TACITUS-me) and provides the public entry point to our software, research and community policies.

- [Organization profile](profile/README.md) — what we are building and where to start.
- [System architecture](docs/SYSTEM.md) — product boundaries, workflow and evaluation principles.
- [Ecosystem directory](docs/ECOSYSTEM.md) — canonical links to GitHub and Hugging Face models, datasets and demos.
- [Evaluation guide](docs/ADVANTAGE.md) — compare the source, draft and proposed revision.
- [Contributing](CONTRIBUTING.md), [security](SECURITY.md), [support](SUPPORT.md) and [code of conduct](CODE_OF_CONDUCT.md).

[Website](https://tacitus.me/) · [Hugging Face organization](https://huggingface.co/tacitusme) · [Founder](https://github.com/sargonxg)

Each linked repository retains its own license and maturity status. This repository is documentation, not the application source.

## Verify the directory

Update [repositories.json](docs/repositories.json), [the organization profile](profile/README.md) and [the project directory](docs/ECOSYSTEM.md) together. Use Python 3.11+ and Node.js 22+ from this checkout.

```sh
python3 -I -m unittest discover -s scripts -p 'test_*.py' -v
node --test tacitus-demo/verify-engine.cjs
python3 -I scripts/check_profile.py --live
```

The first two commands run offline. The last reads GitHub's public listings without credentials and fails if an entry is missing, archived or outside the directory. Public archives count. The founder profile, music and poetry projects are independent. No command changes repository settings.
