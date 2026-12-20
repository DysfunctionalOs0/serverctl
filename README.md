# serverctl

Inspect and operate one Factorio world from a folder. Start with `bin/recipes` to browse the whole catalog or `bin/serverctl` for server commands. Linux, Python 3.8+ and the standard library are enough for the offline session. Use a supported Python release for new installations.

## First session, entirely offline

Run from the checkout. All changes below go to a new temporary directory. The ZIP contains synthetic metadata only. The fixture commands cannot apply changes.

```bash
export PATH="$PWD/bin:$PATH"
recipes
serverctl mod
serverctl mod add
serverctl show mod add
serverctl explain stop
lab=$(mktemp -d)
cp examples/lab/world.json "$lab/"
python3 -IB examples/demo_zip.py "$lab"
serverctl -C "$lab" render
serverctl -C "$lab" --fixture examples/cluster.json status
serverctl -C "$lab" --fixture examples/cluster.json stop
recipes -C "$lab" server mod add "$lab/Spitter-Blocking-Walls_0.1.1.zip"
serverctl -C "$lab" mod add "$lab/Spitter-Blocking-Walls_0.1.1.zip" --apply
serverctl -C "$lab" --fixture examples/cluster.json sync
serverctl --fixture examples/watch.json watch
recipes project test
```

**`mod add --apply` stages files and desired versions locally.** Only a separate `sync --apply` can activate them on a bound world. Changes preview by default. Read the identity, downtime and checks before applying. A copy starts as an unbound draft.

- [Trace a returning Pod, inspect source and add a recipe](docs/offline.md)
- [Run a disposable Kubernetes world](docs/lab.md)
- [Recover from a partial operation](docs/recovery.md)
- [Discover a standalone Docker server and rehearse migration](docs/legacy.md)
- [Architecture, assumptions and validation](docs/design.md)
