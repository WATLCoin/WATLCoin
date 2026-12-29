# Building Wattlecoin Core from source

Wattlecoin Core is **Dogecoin Core 1.14.9 plus `patches/wattlecoin.patch`** — the
patch changes only the chain parameters, reward schedule and branding. Licence: MIT
(see `LICENSE`). The patch is small and auditable: diff it to confirm there is
nothing in it but parameters and strings.

Base: `dogecoin/dogecoin` tag **`v1.14.9`**, pinned commit
`e0a1c157791544e818c901bd9341896965afbf9d`.

## Option A — Docker (what AUSMiningPool runs in production)

From the root of this bundle:

    docker build -f node/Dockerfile -t wattlecoind .

The Dockerfile clones Dogecoin v1.14.9, verifies the pinned commit, applies the
patch and builds `wattlecoind`, `wattlecoin-cli` and `wattlecoin-tx`.

## Option B — build directly

    git clone https://github.com/dogecoin/dogecoin
    cd dogecoin
    git checkout v1.14.9
    git rev-parse HEAD        # must be e0a1c157791544e818c901bd9341896965afbf9d
    git apply --whitespace=nowarn /path/to/patches/wattlecoin.patch
    ./autogen.sh
    ./configure --without-gui --disable-tests --disable-bench --with-incompatible-bdb --enable-zmq
    make -j$(nproc)

Binaries land in `src/`: `wattlecoind`, `wattlecoin-cli`, `wattlecoin-tx`.
Build dependencies are the same as Dogecoin Core 1.14.x — see Dogecoin's
`doc/build-unix.md` / `doc/build-windows.md`.

## Verify you built the real chain

The genesis block hash is the ground truth. Start the daemon and run:

    wattlecoin-cli getblockhash 0

It MUST return:

    3adf176e8708f1d11e3c6a17cfca067024dcfa70e8395aaedb69bca622aaa5e1

If it matches, you have genuine Wattlecoin Core on mainnet.

## Merge-mining (for pools)

Standard Dogecoin-style AuxPoW, chain ID **2026 (0x07ea)**:

    createauxblock <your payout address>      # get work
    submitauxblock <hash> <auxpow hex>        # submit a solved aux block

If your pool already merge-mines Dogecoin or Litecoin, adding Wattlecoin is only
a new node, a payout address and chain ID 2026. Full parameters, ports and magic
bytes are in `README.md` and at https://watlcoin.com/developers/

## Pre-built binaries

Linux / Windows builds and `SHA256SUMS`: https://watlcoin.com/wallet/
Block explorer and live network status: https://explorer.watlcoin.com/ ·
https://watlcoin.com/network/
