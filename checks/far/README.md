# 同一條四步路與六條分界

本文見 [Pentagon-far.md](../../notes/Pentagon-far.md)，配圖見 images 目錄。計算只需本包程式。所有數值判斷都用整數，繪圖才使用浮點數。不需要原驗證表或最佳化套件。

## 快速驗證

請用一般模式的 Python 3.9 或更新版，保留 assert。

```sh
python -B reproduce.py
```

- contacts.py 從角落參數導出五深度，驗證路徑、最短半徑、全展開格的唯一性與第 13 級的反例。
- geo.py 在指定臨界位置按需生成原圖與化簡圖。臂號以四步終點為起點。
- switch.py 驗證第 46、47、48 級二度鏈的改變、化簡距離與三步、四步走法數。
- compare.py 對照每側可實現的符號集合，輸出局部缺邊與平方和。參數 --targets 另寫出由幾何生成的 6.in 等七個目標清單，供完整驗證使用。
- draw.py 只負責重畫示意圖。重畫需 Pillow 和微軟正黑體，驗證不需要這兩項。

## 完整區間驗證

以支援 C++17 的編譯器先編譯 scalar.cpp。Windows 可在 Visual Studio 的 x64 Native Tools 命令列執行

```cmd
cl /nologo /O2 /std:c++17 /EHsc /DNOMINMAX scalar.cpp
python -B reproduce.py --global
```

Linux 等環境可用

```sh
g++ -O3 -std=c++17 scalar.cpp -o scalar
python3 -B reproduce.py --global
```

完整驗證會在解壓目錄內重建目標清單，並重新計算所有比對區間，第一區間較慢。本次整套 C++ 計算約需數分鐘。程式單獨執行時的參數依序為化簡次序、半徑 3、目標檔、區間左端與右端的各兩個整數係數。用 (a,b) 表示 a+bφ。

basic.h 以整數對處理深度及開區間投影，也包含原配對圖和化簡。build.h 檢查根的類別，bfs.h 在化簡圖重定位並建出半徑三的鄰域。scalar.cpp 計算無權數對。所有有向邊都會檢查，因此每條目標邊可按任一固定方向存放。輸出的 absent 是完整 E2 缺邊數，test 0 一行自左起第 4 與第 5 個整數分別是 W 與 T 缺邊數。其餘欄是額外的整數矩測試，test 1、test 2 另附度數或鄰居度數和。完整入口會核對本文的三欄結果。

所有運算為局部幾何驗證，未求匹配權重。
