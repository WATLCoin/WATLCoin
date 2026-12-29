# Wattlecoin Core: Dogecoin Core v1.14.9 (signed tag, pinned commit) + patches/wattlecoin.patch.
# Build from the wattlecoin/ folder:  docker build -f node/Dockerfile -t wattlecoind .
FROM debian:12-slim@sha256:8fc23199a66929a35c183c2592c022cd5a99f07fd512fc0e1b9cee4b7329fe2c AS build
ARG TAG=v1.14.9
ARG COMMIT=e0a1c157791544e818c901bd9341896965afbf9d
RUN apt-get update && apt-get install -y --no-install-recommends git ca-certificates build-essential libtool \
    autotools-dev automake pkg-config bsdmainutils python3 libssl-dev libevent-dev libboost-system-dev \
    libboost-filesystem-dev libboost-chrono-dev libboost-program-options-dev libboost-thread-dev \
    libdb5.3++-dev libzmq3-dev
RUN git clone --depth 1 --branch ${TAG} https://github.com/dogecoin/dogecoin /src \
 && cd /src && [ "$(git rev-parse HEAD)" = "${COMMIT}" ] || { echo "Dogecoin: tag does not point to the pinned commit"; exit 1; }
WORKDIR /src
COPY patches/wattlecoin.patch /tmp/wattlecoin.patch
RUN git apply --whitespace=nowarn /tmp/wattlecoin.patch
# BDB 5.3 (Debian) instead of 4.8: wallets made here open in this build, not in 4.8-based builds.
RUN ./autogen.sh && ./configure --without-gui --disable-tests --disable-bench --with-incompatible-bdb \
    --enable-zmq --without-miniupnpc CXXFLAGS="-O2 -std=c++14 -Wno-deprecated-declarations" \
 && make -j3 \
 && strip src/wattlecoind src/wattlecoin-cli src/wattlecoin-tx \
 && cp src/wattlecoind src/wattlecoin-cli src/wattlecoin-tx /usr/local/bin/

FROM debian:12-slim@sha256:8fc23199a66929a35c183c2592c022cd5a99f07fd512fc0e1b9cee4b7329fe2c
RUN apt-get update && apt-get install -y --no-install-recommends libevent-2.1-7 libevent-pthreads-2.1-7 \
    libboost-system1.74.0 libboost-filesystem1.74.0 libboost-chrono1.74.0 libboost-program-options1.74.0 \
    libboost-thread1.74.0 libssl3 libdb5.3++ libzmq5 \
 && rm -rf /var/lib/apt/lists/*
COPY --from=build /usr/local/bin/wattlecoind /usr/local/bin/wattlecoin-cli /usr/local/bin/wattlecoin-tx /usr/local/bin/
ENTRYPOINT ["wattlecoind","-datadir=/data","-printtoconsole"]
