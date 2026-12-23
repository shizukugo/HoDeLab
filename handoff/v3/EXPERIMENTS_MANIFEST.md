# Experiments manifest, Phases AK–BA

**Scope.** Every committed script and output in `research/experiments/` whose name begins with a phase prefix ak … az or ba: 24 scripts and 32 outputs. The manifest script itself is listed separately at the end, because it cannot hash its own output.

**How the table was produced.** It was computed on 2026-12-23 by the committed script `research/experiments/ba3-handoff-manifest.py` (integers and strings only):

```
python3 research/experiments/ba3-handoff-manifest.py > research/experiments/ba3-handoff-manifest.out
```

The script was run twice, once with `PYTHONHASHSEED=777`, and the two outputs are byte-identical. Every sha256, byte count and flagged line below is copied from that output.

**Floating-point audit.**
- *Mechanical part.* `ba3-handoff-manifest.py` parses every script with Python's `ast` module and prints, with line numbers and source text, every construct that can produce a floating-point value in Python: float literals; `float()`; true division `/`; negative powers; non-integer `math`/`cmath` functions; numpy float functions, constants and dtypes (including `np.linalg`); `round()`; float-valued random draws; wall-clock timing calls.
- *Classification by reading.* Each flagged line was classified by the orchestrator by reading the line and the types of its operands. The results are in the last column of the table.
- *Not parsed.* GAP code embedded in strings is not parsed. GAP's `/` is exact on its integers, rationals and cyclotomics.
- *Outputs.* An output inherits the audit of its script.

**Result: no floating point in the mathematics of any listed script.**
- The only float-valued computations are wall-clock timings, which are written to stderr only and never to the `.out` files.
- Two scripts (`ak2`, `ay2`) also contain a seeded coin flip `rng.random() < 0.5`. It chooses the direction of a random Hurwitz move in a witness scramble; it is a deterministic pseudo-random choice, not a mathematical quantity.

**Reproducibility.**
- Every listed output is byte-reproducible across PYTHONHASHSEED values.
- The orchestrator reran the AX–BA scripts with a fresh hash seed:
  - AX: the eleven `ax1` runs and `ax2` (seed 4242);
  - AY: seeds 27182, 31337, 16180;
  - AZ: seeds 27183, 16181;
  - BA: `ba1`, seed 24680.

  All reruns were byte-identical (records in `research/state/ax-run.md` … `ba-run.md`).
- Reproduction commands are in each note or review and in §9 of the Q(√−2) note.

| file | sha256 | bytes | floating-point audit (scripts) |
|---|---|---|---|
| `ak1-qi-we8-survey.out` | `f50620512337f3c316a4afa367d40011cec46bce4e952226feb3b708acc7e665` | 102409 | — |
| `ak1-qi-we8-survey.py` | `79a8696966deb7f88c53a39ec2b1602e1d2d17d035a26ed208442ea7d977bcf2` | 48572 | `/` on Fractions only (lines 222, 716, 720, 796); timing to stderr |
| `ak2-qi-18pt-eightfold.out` | `6f49a6c417b5a20405625849833fc66ab2be62e64a881ef0491e4403cc6329ee` | 11615 | — |
| `ak2-qi-18pt-eightfold.py` | `148c745b5cf5771379b4113d9a5e62dcf6bba3c738cd030aa3986c94d90843b1` | 36116 | `/` on Fractions (53, 132); seeded coin flip `rng.random() < 0.5` choosing a braid direction (270; `rng = random.Random(20261220 + k)`); timing to stderr |
| `al2-qsqrt5-scout.out` | `4b2ba2b3b749006a965a7a790a633fffc95c11eacb15ae42b0c3fcd88f53b3e5` | 31362 | — |
| `al2-qsqrt5-scout.py` | `edced26b822b709bb8e3e6ddf9df3ff88576896af6c6aadc078f995e934e1b45` | 51180 | `/` on Fractions (342); timing to stderr |
| `al3-qsqrt15-scout.out` | `f31577dde968f1b0e38be8ac572f0beb00f36f5f338ff3653e1cbd406bf0960c` | 80819 | — |
| `al3-qsqrt15-scout.py` | `892c1fa9d3094cb8b34450ef1b95a5eb5cd58f2f7059fbfcccfa5b0d9685308c` | 41588 | timing to stderr only |
| `am2-q15-components.out` | `3741516cf93db596fae6bf167bb3da1acc0c79b7a97c75a3c594015b47d783ab` | 14203 | — |
| `am2-q15-components.py` | `286fd3a3bc9897d7124af8297b7104f0e8d76e0e65603fa88f119e106703cfec` | 43378 | timing to stderr only |
| `am3-q5-components.out` | `f7e7afb0778cd08828ed8f59e18033045a9d42cc49f2da357a43546f3289a232` | 23338 | — |
| `am3-q5-components.py` | `d1fd42a1c4f89603639c9ce690166fcae8efee40d3e1106e84bee3ea2c135184` | 52327 | `/` on Fractions (68); timing to stderr |
| `an3-q15-reimpl.out` | `9e9584b565884ec43ca50c02e6230b920251cd3b95351b87e207a2e582de6f2d` | 20134 | — |
| `an3-q15-reimpl.py` | `a54d553d51b6958b9a9681721e2a79370d928eb79466edc7f4abfca74b887fbb` | 66668 | `1 / fmpq` (python-flint rational, 346); timing to stderr |
| `an5-divisor-boundary.out` | `f3df4af8d9042c36b0cf8f2351d9f1fe36e372499970528bc8da127893554804` | 287025 | — |
| `an5-divisor-boundary.py` | `f5a4a8e6edabcfe5834a376fcef9b90c03f2cbd7e623d20682b4aa9a75b833fc` | 23614 | timing to stderr only |
| `au2-g27-silent-infinitesimal.out` | `df17b5f11669bc0778bbaca148b4a9d83c6105fc68ab5688c6820f31d0e92c1a` | 7923 | — |
| `au2-g27-silent-infinitesimal.py` | `47792cb0a8e1ba82605f6b2fc8099b5e4db048ca961bf5740a071211362cc4a8` | 23808 | timing to stderr only |
| `au3-divisor-global-obstruction.out` | `b651284b7134ef30ff723bfbeacd7071f90d9f4e00dbd6ae99beff58a611040b` | 256 | — |
| `au3-divisor-global-obstruction.py` | `ca931e041c652769b66a46c5a261a422828c6fa7e5d42fae0849cd07880ad20f` | 3436 | `/` on Fractions (51; matrices built with `Fr`, random entries from `random.randint`) |
| `av2-g27-explicit-point.out` | `b333c570cec1d7b63e90e15e8be46030b411267f84f0b0a4156c2d4d05edbbfe` | 25009 | — |
| `av2-g27-explicit-point.py` | `5440c8dbba7c3144c15088e6ece9bffeb730a62c8149a537f6dc38125896a683` | 10924 | timing to stderr only |
| `av3-h1h2-r6-check.out` | `f99d4a24825827e1edbc1b24f9b57b2440fc73d55d232034347ba0dc45adac77` | 17679 | — |
| `av3-h1h2-r6-check.py` | `aaa6e21a5580a8c78d8d30aa9ed872259acf55fd26640d82ab7e1f664df62636` | 29608 | timing to stderr only |
| `aw2-new-cover-families.out` | `3be5fefcbef99ff2b089217cfa19c3304c85d8755489c4cbc85d1576650426a6` | 9826 | — |
| `aw2-new-cover-families.py` | `a7137b54c3962511417ce6dba758d5b40ec5ff6f62b5e2f751584da7c0943bf3` | 17673 | timing to stderr only |
| `aw3-transfer-and-geometric.out` | `e6a1a39a283487ffe7b91162e4cfb80fa8b417a085e702a25c208dca450cbfab` | 8562 | — |
| `aw3-transfer-and-geometric.py` | `e598d0d8acc5276bf52badba6b12f65cfced04ff922809370bc36d586b14df98` | 29095 | `/` on Fractions (46, 120, 449); timing to stderr |
| `ax1-d-g31mu8-I.out` | `b576548d48b80f20422b8369f0664a638ecaf042d62507402bdde661f208baef` | 52507 | — |
| `ax1-d-g31mu8-II.1.out` | `3709bcc1620e82a492f36bc5efc5866690272381d3cc41fc98b4000877399c3f` | 360148 | — |
| `ax1-d-g31mu8-II.2.out` | `3015d4fbb7f36de300ea25133297f8671371f75a1e58a4d773ccf9d9bc96e999` | 108191 | — |
| `ax1-d-g31mu8-II.3.out` | `63dd3da0c98a32fb9df21ec354aa8844f311ce82792a033e56aabe2d06247948` | 49702 | — |
| `ax1-d-g31mu8-II.4.out` | `546302cfd696de5a64b9d8fe53029eb1b5120cec250ad8e20432f6bdf755beeb` | 34096 | — |
| `ax1-d-g31mu8-III.1.out` | `6d74565b07297ccabb2e86e1b79d3d96ef96c60d1dae14d64e1f275c073131ba` | 49140 | — |
| `ax1-d-g31mu8-III.2.out` | `be83f43ac3a0fd39bbc64761f538529c30f6867301ea8c02fe7f55ded1b76001` | 25865 | — |
| `ax1-d-g31mu8-III.3.out` | `14786da420767d7b18242492b1905c28ebcf73b99d73d6ebdf54e72813491525` | 51573 | — |
| `ax1-d-g31mu8-III.4.out` | `eaf8879909d64ce7f79ecf48f292cb4df6210fcdbf29b9a21303a3ab88d2a9c4` | 15614 | — |
| `ax1-d-g31mu8.py` | `bd743baa81abc378235a5f10cf1673d1adc5390b7360239276e49717b4dcf48f` | 50674 | timing to stderr only |
| `ax1-f-f4mu4.out` | `4c3084fb6b1d9a41469fbd3818e7590b2e55003a51ab59f38f391991e534fa6c` | 6555 | — |
| `ax1-f-f4mu4.py` | `80cb564d859a95342ee0c697c1e8cf8e07ba0e53feff0734157ed171335e6b8b` | 22208 | timing to stderr only |
| `ax1-q2-certificates.out` | `bb8896f9120d2c1c550e953942b5de15f548598089a72601e09000fa16c2bd6f` | 153417 | — |
| `ax1-q2-certificates.py` | `4e4df778bfc5101b73b413b1bc9c634b43acd0def868aa8a365204b2a29c0582` | 36787 | timing to stderr only |
| `ax2-q2-descent-discriminants.out` | `eb9d0212fb36f480157dc53f5004e8c716a507fb750697013a2e8b4a2533d6dd` | 118813 | — |
| `ax2-q2-descent-discriminants.py` | `c4f95a54c912eb162a577089f350f114019db4de84828c317eb7dfccdf5033cd` | 65413 | `/` on Fractions (76: `1 / n[0]` with n[0] a Fraction; 260: Fraction / int, asserted divisible); integer-nanosecond timing to stderr |
| `ay1-ax1-reimpl.out` | `f736293ba8f377ccb68a97aa1a1718eda31da349c55861354924bd6b7d618b74` | 72079 | — |
| `ay1-ax1-reimpl.py` | `03d30d03d5997fda941ba3e967b9e744677b8ee1eab0dc707a74adbbe866a58f` | 82849 | `/` on Fractions (36, 97); numpy integer arrays only; timing to stderr (including the per-configuration time returned by workers, logged by `elog`) |
| `ay2-ax2-reimpl.out` | `4654343f29a6fe995ca1fb3385b3601f8d2c5f06e8e03ba7554e971ec576de5a` | 26241 | — |
| `ay2-ax2-reimpl.py` | `ccff9fc00c6953d9b12024b11c8aa79f4a5c02b8e80fe20ed9d974d27dd4dbaa` | 92448 | `/` on Fractions (872; 996 in the class `FP`, whose fields are Fractions); seeded coin flip `rng.random() < 0.5` choosing a braid direction (1622); timing to stderr |
| `ay3-e-we8mu8-components.out` | `633908b7736e41b37b2fbe87cf9aecc56bd3e30642ba5e69315d607e094ddb31` | 68552 | — |
| `ay3-e-we8mu8-components.py` | `384ae7ee373896614c690a674c5ce9ae3fba2f4b9d1f8dd8a7a9f79bd9526fe3` | 55919 | numpy integer arrays only; timing to stderr |
| `az1-ay3-reimpl.out` | `17509aa032b68c75f2ac3a67ed43b3ccce50332c1d01cd32fefc2bc3d662eae4` | 59844 | — |
| `az1-ay3-reimpl.py` | `9b81769a822a13c9ca2395b87e88c258e403d14cceed400d234eac1d0657aa5c` | 68520 | `/` on Fractions (162; 548 with a Fraction denominator); numpy integer arrays only; timing to stderr |
| `az2-e2-components.out` | `c8b6e13f07fae7b17e4adbcf6efe54ab5f8ff43678be62c8069a42337c48229c` | 42202 | — |
| `az2-e2-components.py` | `9a8f84a6aaeba535d1597eab5e48ca0159a364ca48fda0c2f4f18862a26cdfd5` | 69755 | numpy integer arrays only; the `/` signs are inside GAP code strings; timing to stderr |
| `ba1-az2-reimpl.out` | `c9ad14a17ecad25c1bd43366acfc7dff93b1bf3f078fe0031fcb5b2989879d39` | 39418 | — |
| `ba1-az2-reimpl.py` | `3a379ba68d4a36a784fc1a51dd3fecda7a7036497921e49a6879ab2a112967f4` | 85008 | `/` on Fractions (88, 218, 259; 441 Newton identities starting from `Fraction(1)`); `np.linalg.matrix_power` of an `int64` matrix (1472); timing to stderr only (the branch at 1290 only logs a slow case to stderr) |

**The manifest script itself.**

| file | sha256 | bytes |
|---|---|---|
| `ba3-handoff-manifest.py` | `7b08b8011f9b263d36e28771718175843d31f74cf3771938ab3e4fb6a7c8664c` | 8235 |
| `ba3-handoff-manifest.out` | `cf989c6674392d6d390b4561a7d3618e14a064b19aea797ff340b51be0e38f79` | 18355 |

It uses integers and strings only, with no floating point, and it ends with `ALL ASSERTIONS PASSED`. It also asserts that every listed output belongs to a listed script, and that every listed script has a committed output.

Paths in the tables are relative to `research/experiments/`.

The handoff v2 manifest listed AK–AN only. Its sha256 values are unchanged here, and its grep-based audit is superseded by the AST audit above.
