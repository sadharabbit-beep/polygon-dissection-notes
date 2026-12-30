# 分支平方與正五邊形的局部配權

正文是 [Pentagon-branch.md](../../notes/Pentagon-branch.md)。驗證器不需線性規劃套件。解壓到一個獨立的目錄，在此目錄中執行。請保留 Python 和 C++ 的斷言。

## 快速核對兩個尺度的反例

使用 Python 3.10 或更新版。F.cells 是由附帶的 interval.cpp 從零生成的無權幾何分支，內含每一格的尺度範圍、五面界及兩層度數資訊。可直接執行

```sh
python -B counter.py F.cells
python -B verify_split.py
python -B boundaries.py
```

第一項檢查兩個單獨尺度各有正解，合起來 T 以及攤平兩層的度數均迫使負權。第二項檢查單次拆分的兩份分數證書 single.txt、other.txt，並排除 136 種其餘方案。各資料列為「較小 T、較大 T、分支位元、分子、分母」。第三項檢查前篇六條分界與第 47 級。

## 從幾何重算

Windows 可在 Visual Studio 的 x64 Native Tools 命令列依次執行

```cmd
cl /nologo /O2 /EHsc /std:c++17 /DNOMINMAX interval.cpp
cl /nologo /O2 /EHsc /std:c++17 /DNOMINMAX search.cpp
cl /nologo /O2 /EHsc /std:c++17 /DNOMINMAX /openmp check.cpp
python -B verify.py --full
```

在有 OpenMP 的 GCC 環境，可用

```sh
g++ -O3 -std=c++17 interval.cpp -o interval
g++ -O3 -std=c++17 search.cpp -o search
g++ -O3 -std=c++17 -fopenmp check.cpp -o check
python3 -B verify.py --full
```

不加 --full 時只重建 F.cells、兩個尺度與前篇分界檢查。完整重算需數分鐘以上，請預留數 GB 暫存空間。預設只在通過該組核對後刪去本次產生的大型原始鄰域資料。--keep 會保留各組的 3.bin 與 5.bin。若這些檔案全已在目前目錄，可用 --full --verify-only 再查分數與割。--jobs 可指定割檢查執行緒數。

A.cert 到 F.cert 每行為「較小 J、較大 J、權重分子、權重分母」。這六個檔案是新求出的公開證書，檢查時不需任何既有配權資料。幾何基本程式 basic.h、build.h、bfs.h、search.cpp 與 types.h 沿用本系列的圖生成器。interval.cpp 將尺度、深度與鄰域一起輸出。check.cpp 和 exact.h 從未加權的圖重新計算分支平方、核對每個點和以及所有指定割。最外層頂點的資訊不足時，用所有相容情形的最小容量。finaltest.log 是本次以新生成的原始鄰域重查分數證書的紀錄。

draw.py 僅供重畫配圖，需 Pillow 和微軟正黑體。其餘驗證程式不依賴繪圖套件。
