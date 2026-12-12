# Rent-Rich for Eight Minutes

![make.fun](https://make.fun/badge/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22.svg)
![rank](https://make.fun/badge/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22/shincanx/wallet-payday-honest-line-e1/rank.svg)
![reward](https://make.fun/badge/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22/shincanx/wallet-payday-honest-line-e1/reward.svg)

One honest line from a wallet the day after payday, built for the make.fun bounty [Your Wallet the Day After Payday: One Honest Line](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22).

The wallet was rent-rich for exactly eight minutes: a phone bill, a storage unit for a couch its owner no longer has, and a cloud backup of photos of that same couch did the rest.

## Run

```bash
mkdir -p /tmp/wallet-payday-out
MAKEFUN_OUTPUT_DIR=/tmp/wallet-payday-out python3 main.py
cat /tmp/wallet-payday-out/entry.txt
```

`main.py` (Python standard library only) writes the single line to `$MAKEFUN_OUTPUT_DIR/entry.txt`.
