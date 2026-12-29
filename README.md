# Wattlecoin (WATL)

A fair-launch Scrypt coin, merge-mined with Litecoin (AuxPoW) from block 1. No premine.

| | |
|---|---|
| Base | Dogecoin Core v1.14.9 (signed tag, commit `e0a1c157`) + `patches/wattlecoin.patch` |
| Blocks | 60 s, Digishield retarget every block, AuxPoW chain ID 2026 (0x07ea) |
| Reward | 250 WATL, halving every 1,051,200 blocks; ≈525.6 M WATL total; coinbase maturity 100 |
| Addresses | P2PKH `W` (73), P2SH `w` (135), WIF 201; testnet/regtest `m`/`n`/`2` |
| Ports | main P2P 24556 / RPC 24555 · testnet 44576 / 44575 · regtest 18544 / 18545 |
| Magic | main `d7 a1 f2 b4` · testnet `e5 a6 c4 d9` · regtest `fa b7 c5 d7` |
| Genesis (main) | `3adf176e8708f1d11e3c6a17cfca067024dcfa70e8395aaedb69bca622aaa5e1`, time 1797724800, nonce 1059540 |

## Layout

- `core/`: git checkout of Dogecoin Core on branch `wattlecoin` (the patch is `git diff v1.14.9..wattlecoin`).
- `patches/wattlecoin.patch`: what the Docker build applies on top of the pinned Dogecoin tag.
- `node/Dockerfile`: builds `wattlecoind`, `wattlecoin-cli` and `wattlecoin-tx`.
- `explorer/`: website and block explorer server (Python standard library, SQLite index, JSON API).
- `site/`: the website (served by the explorer at `/`). One folder per page; `site/_partials/` holds the shared
  header and footer (inserted by the server). Edit `site/data/site.json` for official channels and contact emails,
  and `site/data/known-addresses.json` for the labelled addresses on the supply page and rich list.
- Hostnames: `watlcoin.com` (site; `/explorer/...` redirects), `explorer.watlcoin.com` (explorer at `/block/...`),
  `www.` redirects to the bare domain. Any other host (explorer.ausminingpool.com, the LAN) serves both the old way.
  Set with `SITE_HOST` / `EXPLORER_HOST`.
- `tools/genesis.py`: Scrypt genesis miner (checked against Dogecoin's genesis); `tools/genesis-*.txt` are the results.
- `tools/regtest-test.sh`: end-to-end test (node + explorer + merged-mining RPCs on regtest).
- `MARKETING.md`: launch and marketing plan.

## Changing the name or ticker before launch

Everything visible comes from the branch in `core/` and the site text. Before mainnet:
1. Edit the strings in `core/` (grep for Wattlecoin/wattlecoin/WATL) and in `site/`.
2. Re-mine genesis: `python3 tools/genesis.py <unix-time> 1e0ffff0 "<text>"`, then put the time, nonce, hash and
   merkle root in `core/src/chainparams.cpp`.
3. `cd core && git commit -a && git diff v1.14.9 > ../patches/wattlecoin.patch`, then rebuild.

## Run (inside ~/auspool)

    docker compose build wattlecoind wattlecoin-web
    docker compose up -d wattlecoind wattlecoin-web     # explorer on http://<server>:8090

Going live in the pool = append `wattlecoin` to the end of `merged_blockchain_order` in conf/ and pool/ config.json
(see the AUSMiningPool README), then restart mmpool.
