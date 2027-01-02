# Wattlecoin (WATL)

A fair-launch Scrypt coin, merge-mined with Litecoin and Dogecoin (AuxPoW) from block 1. No premine, no ICO, no founder allocation.

- **Website:** https://watlcoin.com
- **Block explorer:** https://explorer.watlcoin.com
- **How to mine WATL:** https://watlcoin.com/mine/ (merge-mined at https://ausminingpool.com)
- **FAQ:** https://watlcoin.com/faq/
- **Community (Discord):** https://discord.gg/KHVxCH4xZ

## Chain parameters

| | |
|---|---|
| Base | Dogecoin Core v1.14.9 (signed tag, commit `e0a1c157`) + `patches/wattlecoin.patch` |
| Algorithm | Scrypt proof of work, merge-mined (AuxPoW) with Litecoin and Dogecoin |
| Blocks | 60 s, Digishield retarget every block, AuxPoW chain ID 2026 (0x07ea) |
| Reward | 250 WATL, halving every 1,051,200 blocks; ≈525.6 M WATL total; coinbase maturity 100 |
| Addresses | P2PKH `W` (73), P2SH `w` (135), WIF 201; testnet/regtest `m`/`n`/`2` |
| Ports | main P2P 24556 / RPC 24555 · testnet 44576 / 44575 · regtest 18544 / 18545 |
| Magic | main `d7 a1 f2 b4` · testnet `e5 a6 c4 d9` · regtest `fa b7 c5 d7` |
| Genesis (main) | `3adf176e8708f1d11e3c6a17cfca067024dcfa70e8395aaedb69bca622aaa5e1`, time 1797724800, nonce 1059540 |

## What's in this repository

- `patches/wattlecoin.patch` — the changes applied on top of the pinned Dogecoin Core v1.14.9 tag to produce Wattlecoin.
- `node/Dockerfile` — builds `wattlecoind`, `wattlecoin-cli` and `wattlecoin-tx`.
- `tools/genesis.py` — Scrypt genesis miner (checked against Dogecoin's genesis); `tools/genesis-*.txt` are the results.
- `tools/regtest-test.sh` — end-to-end test (node + explorer + merged-mining RPCs on regtest).
- `BUILD.md` — how to build the node from source.

## Build

See [BUILD.md](BUILD.md). In short: the build applies `patches/wattlecoin.patch` to the Dogecoin Core v1.14.9 tag and compiles with `node/Dockerfile`.

## Mining

Wattlecoin is merge-mined with Litecoin and Dogecoin, so any Scrypt miner can earn it alongside LTC and DOGE at no extra power cost. See [how to mine WATL](https://watlcoin.com/mine/). Pool operators can add Wattlecoin the same way as Dogecoin — see the [developer notes](https://watlcoin.com/developers/).

## Licence

MIT. See [LICENSE](LICENSE).
