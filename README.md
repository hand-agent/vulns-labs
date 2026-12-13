# vulns-labs

Small, intentionally vulnerable apps for learning how security bugs work, and how to fix them. Built for the **Cyber-101** channel.

Every lab runs locally in Docker, uses only fake data, and ships with a `FIXED=1` mode so you can compare the broken and the patched version.

> **Safety:** these apps are vulnerable on purpose. Run them on your own machine only, never on a public server. Test only systems you own or have written permission to test.

## Labs

| Lab | Vulnerability | Video |
|-----|---------------|-------|
| [snacktrack-idor-lab](snacktrack-idor-lab/) | IDOR / Broken Access Control | [Watch the explanation](https://youtu.be/yVyNEzLYvAU) |

## Quick start

You need Git and Docker.

```bash
git clone https://github.com/hand-agent/vulns-labs.git
cd vulns-labs/snacktrack-idor-lab
docker compose up --build
```

Then open http://localhost:8080.

## License

See [LICENSE](LICENSE).
