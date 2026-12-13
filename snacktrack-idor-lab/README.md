# SnackTrack IDOR Lab

A fictional food delivery app that is **vulnerable on purpose**, built for Cyber-101.

> Run it on your own machine only. Never put it on a public server.
> Test only systems you own or have written permission to test.

## Run

    git clone https://github.com/hand-agent/vulns-labs.git
    cd vulns-labs/snacktrack-idor-lab
    docker compose up --build

Open http://localhost:8080 and log in as `budi` / `snack123`.

## Mission
Video walkthrough of the bug: https://youtu.be/yVyNEzLYvAU

Find the hidden flag, format `SNACK{...}`. Post it in the comments of the article.

<details><summary>Hint 1</summary>Watch which URL the page calls when you click an order.</details>
<details><summary>Hint 2</summary>If your order has a number, so does everyone else's. Read the notes.</details>
<details><summary>Hint 3</summary>Orders are not the only thing with a number.</details>

## Try the fix
After solving it, stop the lab and run:

    FIXED=1 docker compose up --build

(PowerShell: `$env:FIXED=1; docker compose up --build`)

Spoiler warning: the source code gives away the answer. Try it black-box first.
