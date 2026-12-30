# Verification guide · 重現與審閱清單

These checks run locally, with no network access or external optimizer. Use 64-bit Python 3.10 or later with assertions enabled. All commands in this file start at the repository root. For the C++ stages, use a C++17 compiler with OpenMP. On Windows use an x64 Visual Studio developer command prompt. On Linux the default compiler is `g++`. The recorded run used Python 3.13 and MSVC on Windows.

## 1. Quick independent checks

```sh
python -B examples/verify.py 2
python -B checks/quick.py
```

The first command checks only the first outward construction. The second includes it, the heptagon and nonagon numerical bounds, both third-layer formulas, the contact lookups, a geometric obstruction and the Lucas rounding example. See [the certificate format and proof](examples/README.md) and [the two hand proofs](notes/Polygon-pairing-and-area.md). Optional larger tests are

```sh
python -B examples/verify.py 3
python -B examples/verify.py 4
python -B classification/examples/verify.py
python -B notes/pentagon_cut_check.py
python -B checks/far/reproduce.py
```

The $m=4$ certificate expands to 661,886 convex cells per copy. Prefer a machine with several GB of free RAM. The [optional external comparison](examples/README.md) is separate from the quick tests.

## 2. Rebuild the finite part of the classification

```sh
python -B classification/verify.py --examples --jobs 8
```

Allow at least 4 GB of free memory and 3 GB of temporary storage for this stage. The driver compiles in a new temporary directory, runs the auxiliary lemmas, generates local neighborhoods, reads the supplied weight data and checks the required cuts. It also verifies the five rational examples with `--examples`. A smaller run such as `--cases C --skip-lemmas` is partial.

| Group | Radius-five neighborhoods | Cut tests | Failed | Missing |
|---|---:|---:|---:|---:|
| A | 81,139 | 8,650,149 | 0 | 0 |
| B | 22,467 | 2,852,774 | 0 | 0 |
| C | 15,813 | 1,674,588 | 0 | 0 |
| D | 254,852 | 26,282,661 | 0 | 0 |
| E | 140,429 | 10,011,262 | 0 | 0 |
| F | 453,432 | 28,173,206 | 0 | 0 |
| **Total** | **968,132** | **77,644,640** | **0** | **0** |

These totals count the six runs, including any overlap between them. The terminal line of the full run is `PASS: all finite checks for the classification`. [Selected output](records/classification.txt) omits machine-specific paths. The [draft](classification/Pentagon-classification.md) explains why the finite tests are relevant. A program cannot by itself check the mathematical reductions in that text.

## 3. Separate experiments on shared weights

```sh
python -B checks/weights.py
```

The script runs the exact local arithmetic, lower-bound and compression checks in temporary directories. It uses the included unweighted rows, with no C++ and no cut tests in this mode.

For regeneration from geometry, use the full commands in [shared](weights/shared/README.md), [mod7](weights/mod7/README.md) and [DF](weights/DF/README.md) in clean working copies. Allow at least 6 GB of temporary space per generation. If a trusted complete collection of `A3.bin`, `A5.bin` through `F3.bin` already exists, the following rebuilds the checkers and checks all three distinct weight assignments on that collection.

```sh
python -B checks/weights.py --reuse PATH_TO_GENERATED_BALLS --jobs 8
```

For this release, the three weight assignments were rechecked this way on earlier neighborhood files. Each has 968,132 neighborhoods and **77,154,596** tests. The test sets differ from Section 2 in group B. The two copies of the 59-split certificate agree byte for byte, as do the two copies of the modulus-7 certificate. Each distinct assignment was tested once. [Selected output](records/weights.txt)

The [far-neighborhood](checks/far/README.md) and [branch-square](checks/branch/README.md) supplements have separate drivers. They are not prerequisites for the classification run. For the far-neighborhood supplement we rebuilt the C++ program and ran `reproduce.py --global` over all six listed intervals. [Selected output](records/far.txt)

The branch-square supplement comes with its earlier full log. Its short counterexample, split and boundary checks were rerun here. Historical logs in individual subfolders describe their own runs.

## 4. What a reviewer can check on paper

| 優先順序 | 位置 | 可以嘗試推翻的敘述 |
|---|---|---|
| 1 | 分類稿第 2.4 節、附錄 A | 五個方向的端點貢獻在摺疊後仍為奇數，每條使用的路徑都合法。 |
| 2 | 第 3 節、附錄 B | 六組開區間、算術排除的端點和大尺度歸約，確實涵蓋每一個待證參數。重設根與化簡沒有漏掉鄰域。 |
| 3 | 第 4 節、附錄 C | 首次接近另一奇分量時，可套用已驗的指定割。有限 Tutte 障礙逼出的增長和多項式球體積矛盾。 |
| 4 | 第 5 節 | 修復能以一致有限半徑和有限次直線判斷安排，展開化簡、取閉包後，四份是同一母片的全等像。 |

若找到問題，最有幫助的是註明版本、最早失效的式子或程式輸入，以及它會影響具體構造、局部證書或一般分類中的哪一項。請將本庫的驗算視為作者端重跑。使用上游驗證器不代表上游作者已覆核。
