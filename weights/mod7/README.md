# 固定表最小模數 43，重新配權最小模數 7

本包沿用 Pentagon-shared.md 的六區間折疊圖、一般位置與大尺度歸約。令 g 是化簡圖度數，T 為兩步終點度數平方之和，J 為每個第一步分支內度數之和先平方再跨支加總。允許每條邊依兩端 T 的無序對及兩端 J 之和模 m 查表。每點入射和必須恰為 1，邊權嚴格為正，且需滿足前稿半徑五的全部指定割。

## 不用任何舊權重的必要性

- 同一尺度 b=4φ，T 對 (750,828) 有兩種 J 對 (3326,4272)、(3508,4004)，總和 7598 與 7512 相差 86。模 43 已有碰撞。碰撞只要求這兩種邊同權，不能直接推出無解。
- (360,624) 在全尺度必拆，只有兩個 J 和 4208、4280，差 72。若強制同權，點和消元出現 4a=1 和含至少四項 a 的六度列。因此 72 的每個正因數均不可行。甚至只用 F 中的三個尺度就足夠，見 three.py。
- 對模 5 把 T 對及餘數相同的變數合併。兩條等式有相同的其餘項時，由 kx=ky 繼續合併。modulus_lower.py 的 proof 是合併後 58 條點和等式的列號和整數乘數，右邊總和為零，左邊剩 2w(439,677;0)+2w(466,649;0)+4w(636,656;1)。所有變數必須為正，矛盾。
- 合併以上兩項便排除所有小於 7 的正模數。全部必要性檢查都不讀權重。

## 存在性

shared.cert 是重新配權的模 7 證書。每行欄位依次為兩端 T 小值、大值、分子、分母，後續若有列出 J 值對，每兩個數是一對。驗證器檢查對所有完整型別，以 T 對及 J 的和模 7 作鍵均得到唯一權重。1,288 個原型拆開，總共 32,477 個權重項。這沒有要求保持舊表的 59 個例外，也沒有最小化模 7 時的例外數。

舊表 old.cert 由 old.py 逐一驗證模 1 到 42 有同型同餘異權的情況，模 43 可以區分。兩張表都可由相同的整數流驗證器檢查全部四點割。test.log 是模 7 的實跑紀錄，重用已生成的六區間半徑三與半徑五幾何檔。example.log 為幾何見證紀錄。

## 重驗

解壓後在此目錄下執行，使用 Python 3.10 以上並保留斷言。各檢查按順序執行，會共用產生的容量檔。

```sh
python -B must.py
python -B modulus_lower.py
python -B verify.py
python -B old.py --cert old.cert
```

以上核對下界、精確點和及壓縮規則。若要從幾何重新產生所有鄰域並驗證割，請預留至少 6 GB，使用支援 OpenMP 的 C++17 編譯器。下列為 GCC 範例。

```sh
g++ -O3 -std=c++17 search.cpp -o search
g++ -O3 -std=c++17 rows.cpp -o rows
g++ -O3 -std=c++17 -fopenmp checker.cpp -o checker
g++ -O3 -std=c++17 interval.cpp -o interval
./interval LC 3 F.cells 1 3 152002 0
python -B witness.py F.cells
python -B three.py F.cells
python -B verify.py --full
python -B old.py --cert old.cert --full --reuse .
```

Windows 可在 Visual Studio x64 Native Tools 命令列各自以 cl /O2 /EHsc /std:c++17 /DNOMINMAX 編譯上述四個 cpp，checker.cpp 另加 /openmp。若已有 A3.bin 到 F5.bin 的原始檔，可直接以 python -B verify.py --full --reuse . 重驗。verify.py 在半徑三比較幾何重建與所附無權資料，半徑五按前稿方法檢查容量。容量放大一百萬倍向下取整，外層資訊不全時採用相容權重的下界。

