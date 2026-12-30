# 全尺度共表的驗證包

研究範圍與證明見 Pentagon-shared.md。請解壓到獨立目錄，使用 Python 3.10 或更新版，保留 Python 和 C++ 斷言。無需 SciPy、外部求解器或預存幾何圖檔。

## 快速核對

```sh
python -B must.py
python -B certify.py 18
python -B verify.py
```

依序驗證必拆例、18 型下界、59 型上界的精確點和與餘數規則。快速檢查以附帶的 A.rows 到 F.rows 為無權輸入，不包含割。執行時會產生各區間的整數容量檔。

## 完整核對

在 Windows 的 Visual Studio x64 Native Tools 命令列執行

```bat
cl /nologo /O2 /EHsc /std:c++17 /DNOMINMAX search.cpp
cl /nologo /O2 /EHsc /std:c++17 /DNOMINMAX rows.cpp
cl /nologo /O2 /EHsc /std:c++17 /DNOMINMAX /openmp checker.cpp
python -B verify.py --full --jobs 8
```

有 OpenMP 的 GCC 可使用

```sh
g++ -O3 -std=c++17 search.cpp -o search
g++ -O3 -std=c++17 rows.cpp -o rows
g++ -O3 -std=c++17 -fopenmp checker.cpp -o checker
python3 -B verify.py --full --jobs 8
```

完整模式從幾何重建六組半徑三與半徑五原始鄰域，先確認重建的完整型別與點和方程和所附資料一致，再檢查共表及所有四點割。請預留約 6 GB 或更多暫存空間。原始鄰域會保留。已有原始檔時使用 `python -B verify.py --full --reuse . --jobs 8`。若重用其他位置，將點換成含 A3.bin、A5.bin 到 F3.bin、F5.bin 的路徑。audit.log 是在 Windows 用本包程式重編後重用本系列幾何檔的實跑輸出。

## 讀取資料

- shared.cert 每行先列 T 小值、T 大值、分子與分母。若後面無整數，整個 T 型同權。若有後續整數，每兩個是一對已排序的 J 值。任一對符合就使用該行的分數。共 31,191 行。verify.py 也獨立確認所有使用的 J 對可改由兩值之和模 43 選出相同權重。
- exceptions.tsv 是 59 個被拆 T 型的 126 筆子類規則，方便用試算表檢視。分數請以純文字匯入，避免大整數被自動截短。
- A.rows 到 F.rows 各含四區，依序記錄第一層度數資料、第二層分支、邊對、各頂點的入射邊。每區首行是列數，每列首項是長度，索引從零開始。
- lower18.json.xz 是壓縮的整數對偶暨分支樹，依附帶六個 rows 的原始列序編號。certify.py 逐葉核對整數不等式。重建時 verify.py 核對結構相等，允許生成器以不同順序列舉同一批型別。
- 幾何生成器由 basic.h、build.h、bfs.h、search.cpp 組成。types.h 與 rows.cpp 讀取結構。checker.cpp 與 sharedcheck.h 核對整數割。程式輸出中的 error 代表逐邊向下取整後的整數差，精確點和由 Python 在取整前驗證。

本包提供證書與重驗程式。尋解時的浮點啟發式及不合格的中間表均未納入。程式只核對文中範圍，不會求出全域最小值。

