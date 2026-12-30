# 重驗順序

研究筆記見 Pentagon-DF.md。採用 Python 3.10 以上，請保留斷言，在解壓後的目錄中操作。所有檢查均使用標準函式庫。各驗證器共用產出的容量檔，依序執行。

## 只用附帶資料

```sh
python -B obstruction.py
python -B separate.py
python -B verify.py
```

第一項從 D、F 無權點和重建模 5 衝突，並用 F 排除 72 的所有正因數。第二項驗證 localA.cert 至 localF.cert 的模 5 分區配權，每列為 T 小值、T 大值、餘數、分子、分母。第三項驗證 shared.cert 的全域模 7 配權，包含以完整 J 值對儲存的項確能唯一化為模 7 餘數。未加 --full 時只核對類型與分數點和。

## 從原始幾何重建四尺度證明

```sh
g++ -std=c++17 -O3 interval.cpp -o interval
./interval LC 3 D.cells 7 -2 2 2
./interval LC 3 F.cells 1 3 152002 0
python -B four.py D.cells F.cells
python -B three.py F.cells
```

four.py 僅讀取原始幾何資料，篩出本文的四個尺度，經有理等式消元核對兩條投影等式。three.py 從另外三個尺度重驗 72 的因數障礙。輸出見 four.log。force.py 中的 eliminate 執行稀疏整數消元，certify.py 提供 merge 和 load。只需透過以上命令使用它們。

## 全部割條件重驗

```sh
g++ -std=c++17 -O3 search.cpp -o search
g++ -std=c++17 -O3 rows.cpp -o rows
g++ -std=c++17 -O3 -fopenmp checker.cpp -o checker
python -B separate.py --full
python -B verify.py --full --reuse .
```

預留至少 6 GB 暫存空間。若已有 A3.bin 至 F5.bin 的原始鄰域檔，可在兩個 --full 命令後都使用 --reuse 加檔案所在目錄。separate.log 和 seven.log 是重用本系列幾何檔的實跑結果。Windows 可在 Visual Studio x64 Native Tools 命令列中，各別以 cl /O2 /EHsc /std:c++17 /DNOMINMAX 編譯，checker.cpp 另加 /openmp。

