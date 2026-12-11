# 使用 AI 與 MiniLib 學習 Lean 4 數學證明

> 本專題以 [ccc-lean/lean-minilib](https://github.com/ccc-lean/lean-minilib) 作為教材，透過 AI 協助閱讀定理、理解證明策略與排除錯誤，再由 Lean 4 核心檢查器確認證明是否成立。重點不只是讓程式通過，而是理解「數學命題如何變成 Lean 的型別」以及「為什麼完成的證明值得信任」。

## 目錄

1. [研究動機與目的](#1-研究動機與目的)
2. [Lean 4、形式化證明與 MiniLib](#2-lean-4形式化證明與-minilib)
3. [環境建置與執行](#3-環境建置與執行)
4. [Lean 證明的基本觀念](#4-lean-證明的基本觀念)
5. [經典案例：尼各馬可斯定理](#5-經典案例尼各馬可斯定理)
6. [從程式碼看懂證明策略](#6-從程式碼看懂證明策略)
7. [MiniLib 的學習地圖](#7-minilib-的學習地圖)
8. [AI 如何協助學習](#8-ai-如何協助學習)
9. [如何判斷證明真的完成](#9-如何判斷證明真的完成)
10. [常見問題與除錯](#10-常見問題與除錯)
11. [學習心得與結論](#11-學習心得與結論)
12. [參考資料](#12-參考資料)

---

## 1. 研究動機與目的

傳統數學證明通常以文字、公式和推理步驟呈現。讀者需要自行判斷每一步是否合理；若證明很長，容易忽略條件、跳過細節，甚至在不知不覺中使用尚未證明的結論。

Lean 4 是一套可檢查數學證明的程式語言與定理證明器。我們可以把數學命題寫成 Lean 能理解的形式，再逐步提供推理依據。Lean 會檢查每一步是否符合規則，不會只因為解釋「看起來合理」就接受證明。

本專題的目的如下：

- 認識 Lean 4 的命題、型別、定理與證明區塊。
- 以 MiniLib 的實際程式碼學習數學定理如何被拆解。
- 理解歸納法、等式改寫、代數推導及算術自動化。
- 使用 AI 協助解讀程式碼與錯誤訊息，但不把 AI 的回答當成正確性保證。
- 說明 Lean 為何能判斷證明已完成，以及如何檢查證明依賴的公理。

## 2. Lean 4、形式化證明與 MiniLib

### 2.1 什麼是形式化證明？

形式化證明（Formal Proof）是把數學命題和推理步驟，轉換成明確、可由機器檢查的語法與規則。

例如，日常數學會說：

「對所有自然數 n，n 加上 0 等於 n。」

Lean 可以寫成：

```lean
example (n : Nat) : n + 0 = n := by
  rfl
```

其中：

- `example`：建立一個示範定理。
- `(n : Nat)`：宣告 n 是自然數。
- `:` 後面：要證明的命題。
- `by`：開始撰寫 tactic 證明。
- `rfl`：使用自反性，當等式兩邊可化簡成相同表達式時完成證明。

### 2.2 Lean 的核心觀念：命題是型別，證明是值

Lean 使用依賴型別理論（Dependent Type Theory）的觀念：

- 一個命題會被表示成一個型別（Prop）。
- 一份證明則是一個具有該命題型別的項（term）。
- 如果某個證明項的型別正好是目標命題，Lean 的型別檢查器就能接受它。

可以把它想成：命題是題目，證明是答案；但 Lean 不只檢查答案文字，而是檢查答案是否依照型別規則構造出來。

### 2.3 為什麼選擇 MiniLib？

[MiniLib](https://github.com/ccc-lean/lean-minilib) 是一個精簡型數學函式庫，設計目標類似小型 mathlib。它以 Lean core 為基礎，不需要依賴 Mathlib，並將數學內容拆分成多個主題模組。

依照教材專案 README 的說明，MiniLib 約有 13,000 行程式碼與 1,200 個宣告，涵蓋：

| 數學領域 | 主要內容 |
|---|---|
| 邏輯 | 命題、否定、排中律、反證法 |
| 集合與函數 | 聯集、交集、補集、映射 |
| 數論 | 質數、整除、最大公因數、同餘 |
| 代數 | 群、環、域、矩陣、多項式 |
| 實數與分析 | 實數、極限、連續、微分 |
| 積分與級數 | Riemann 積分、級數判別 |
| 拓撲 | 開集、閉集、緊緻性 |
| 機率與測度 | 機率空間、測度、收斂 |
| 複數與幾何 | 複數、複變函數、幾何定理 |

MiniLib 的優點是內容比大型數學函式庫集中，適合從範例開始閱讀，再追蹤定理背後的定義和引理。

> 注意：MiniLib 並不是 Mathlib 的縮小版相容替代品。兩者可用的定理名稱與 tactic 不一定相同。使用 AI 詢問時，必須明確指定「Lean 4 + MiniLib，不是 Mathlib」。

## 3. 環境建置與執行

### 3.1 需要的工具

| 工具 | 用途 |
|---|---|
| Git | 下載教材 |
| elan | 管理 Lean 工具鏈版本 |
| Lean 4 | 撰寫及檢查證明 |
| Lake | 建置 Lean 專案 |
| Visual Studio Code | 編輯程式碼 |
| Lean 4 Extension | 顯示即時證明狀態與錯誤 |

### 3.2 下載 MiniLib

在終端機依序執行：

```bash
git clone https://github.com/ccc-lean/lean-minilib.git
cd lean-minilib
lake build
```

第一次建置時，elan 可能需要下載專案指定的 Lean 版本，請等待完成。

### 3.3 在 VS Code 查看證明

1. 使用 VS Code 開啟 `lean-minilib` 專案資料夾。
2. 安裝 Lean 4 擴充套件。
3. 開啟 `Examples/Logic.lean` 或 `Examples/Algebra.lean`。
4. 等待 Lean server 啟動。
5. 將游標放在證明程式碼中，查看 InfoView 的 Proof State。

InfoView 會顯示目前要證明的目標（Goal）、已知假設（Context），以及是否還有未完成的子目標。

### 3.4 建立自己的練習檔

在 MiniLib 專案根目錄新增 `Playground.lean`：

```lean
import Minilib

-- 最簡單的自然數等式
example (n : Nat) : n + 0 = n := by
  rfl

-- 線性自然數算術
example (n : Nat) : n ≤ n + 1 := by
  omega
```

執行：

```bash
lake env lean Playground.lean
```

如果沒有錯誤，代表 Lean 成功檢查這個檔案。練習時應以實際專案的 Lean 版本與匯入環境為準。

## 4. Lean 證明的基本觀念

### 4.1 定理的基本格式

```lean
theorem 定理名稱 (條件或變數) : 要證明的命題 := by
  證明步驟
```

例如：

```lean
theorem add_zero_example (n : Nat) : n + 0 = n := by
  rfl
```

Lean 會先建立目標 `n + 0 = n`，接著檢查 `rfl` 是否能證明這個等式。

### 4.2 常見的證明語法

| 語法 | 功能 | 初學者理解方式 |
|---|---|---|
| `intro h` | 引入前提或全稱變數 | 把題目給的條件拿進來 |
| `exact h` | 使用完整符合目標的證明 | 手上已有正確答案 |
| `apply theorem` | 使用定理來解決目前目標 | 把大問題轉成該定理需要的條件 |
| `rw [h]` | 依等式改寫 | 把等式一邊換成另一邊 |
| `simp` | 使用化簡規則 | 自動整理簡單表達式 |
| `cases h` | 分析不同情況 | 把可能情況分開處理 |
| `induction n` | 對自然數等型別做歸納 | 證明起始情況，再證明下一步 |
| `calc` | 列出連續等式或不等式 | 像紙筆證明一樣逐行推導 |
| `omega` | 處理線性整數／自然數算術 | 交給算術程序處理這類目標 |
| `grind` | 自動化處理多種邏輯與代數目標 | 讓 Lean 嘗試整合目前可用的事實 |

可用 tactic 取決於匯入的模組與 Lean 版本。不要假設 Mathlib 教學中的每個 tactic 都存在於 MiniLib。

### 4.3 什麼是 Goal？

假設 Lean 顯示：

```text
n : Nat
⊢ n ≤ n + 1
```

這表示：

- `n : Nat`：目前已知 n 是自然數。
- `⊢`：後面是目前尚未證明的目標。
- `n ≤ n + 1`：要證明 n 不大於 n 加 1。

當執行 `omega` 後，若 Lean 顯示沒有剩餘目標，代表這個子證明已經完成。

## 5. 經典案例：尼各馬可斯定理

本專題使用 MiniLib 中的 `Minilib/Nicomachus.lean` 作為核心案例。它展示如何先定義數列的部分和，再透過數學歸納法證明立方和公式。

### 5.1 定理在說什麼？

尼各馬可斯定理（Nicomachus' theorem）指出：

[
1^3 + 2^3 + 3^3 + \cdots + n^3
=
(1 + 2 + 3 + \cdots + n)^2
]

也就是：

**前 n 個正整數的立方和，等於前 n 個正整數總和的平方。**

例如 n = 3：

[
1^3 + 2^3 + 3^3 = 1 + 8 + 27 = 36
]

而：

[
(1 + 2 + 3)^2 = 6^2 = 36
]

兩邊相等。這個例子只能幫助我們理解公式，不能單靠 n = 3 就證明所有自然數都成立；要證明「對所有 n」，必須使用一般性的推理。

### 5.2 MiniLib 中的遞迴定義

教材中的核心定義如下：

```lean
def triSum : Nat → Nat
  | 0 => 0
  | n + 1 => triSum n + (n + 1)

def cubeSum : Nat → Nat
  | 0 => 0
  | n + 1 => cubeSum n + (n + 1) * (n + 1) * (n + 1)
```

解釋：

- `triSum n`：從 1 加到 n 的總和。
- `cubeSum n`：從 1 的立方加到 n 的立方。
- 當 n = 0 時，兩個總和都是 0。
- 當計算 n + 1 時，就把前 n 項的總和加上新的一項。

這種定義稱為遞迴定義（Recursive Definition）。

### 5.3 先證明兩個輔助定理

MiniLib 並不是直接硬推最終結論，而是先建立兩個有用的公式。

**輔助定理一：自然數總和公式**

[
2(1+2+\cdots+n)=n(n+1)
]

Lean 中的形式：

```lean
theorem two_mul_triSum (n : Nat) :
    2 * triSum n = n * (n + 1) := by
  induction n with
  | zero => rfl
  | succ n ih =>
      show 2 * (triSum n + (n + 1)) = (n + 1) * (n + 1 + 1)
      grind
```

**輔助定理二：立方和的四倍公式**

[
4(1^3+2^3+\cdots+n^3)=[n(n+1)]^2
]

Lean 中的形式：

```lean
theorem four_mul_cubeSum (n : Nat) :
    4 * cubeSum n = (n * (n + 1)) * (n * (n + 1)) := by
  induction n with
  | zero => rfl
  | succ n ih =>
      show 4 * (cubeSum n + (n + 1) * (n + 1) * (n + 1)) =
        ((n + 1) * (n + 1 + 1)) * ((n + 1) * (n + 1 + 1))
      grind
```

### 5.4 最後完成主定理

```lean
theorem nicomachus (n : Nat) :
    cubeSum n = triSum n * triSum n := by
  have h1 := two_mul_triSum n
  have h2 := four_mul_cubeSum n
  rw [← h1] at h2
  have : 4 * cubeSum n = 4 * (triSum n * triSum n) := by
    rw [h2]
    grind
  omega
```

### 5.5 主定理逐步解釋

| 程式碼 | 意義 |
|---|---|
| `have h1 := two_mul_triSum n` | 取得自然數總和公式，記為 h1。 |
| `have h2 := four_mul_cubeSum n` | 取得立方和的四倍公式，記為 h2。 |
| `rw [← h1] at h2` | 把 h2 中的 `n * (n + 1)` 改寫成 `2 * triSum n`。 |
| `have : ... := by` | 建立一個中間結論，讓證明拆成較小的步驟。 |
| `rw [h2]` | 使用 h2 改寫立方和的部分。 |
| `grind` | 整理乘法與等式，完成中間目標。 |
| `omega` | 根據已建立的自然數算術等式，完成最後的等式推理。 |

這個證明的數學想法是：

1. 已知 `2 * triSum n = n * (n + 1)`。
2. 也已知 `4 * cubeSum n = (n * (n + 1))^2`。
3. 將第一個公式代入第二個公式，可得到 `4 * cubeSum n = 4 * triSum n^2`。
4. 在自然數中，乘以 4 可以消去，因此得到 `cubeSum n = triSum n * triSum n`。

Lean 不只是看到這段文字，而是檢查每個改寫與算術步驟是否真的成立。

## 6. 從程式碼看懂證明策略

### 6.1 數學歸納法（Induction）

對自然數證明「每個 n 都成立」，常用數學歸納法：

1. **基礎情況**：證明 n = 0 成立。
2. **歸納假設**：假設 n 成立。
3. **歸納步驟**：利用 n 成立，證明 n + 1 也成立。

Lean 寫法：

```lean
induction n with
| zero => ...
| succ n ih => ...
```

其中：

- `zero`：處理 n = 0。
- `succ n`：處理下一個自然數 n + 1。
- `ih`：induction hypothesis，代表已假設前一個 n 的命題成立。

歸納法重要的原因，是它把無限多個自然數的命題，轉換成有限個可檢查的證明責任。

### 6.2 `have`：建立中間結論

`have` 可以先證明一個小結論，再把它當作後續證明的已知條件。

```lean
have h : n + 0 = n := by
  rfl
```

這種寫法與數學證明先寫「由前述可知……」的概念相似。把複雜定理拆成數個小引理，也能讓程式更容易閱讀與除錯。

### 6.3 `rw`：等式改寫

如果已知：

```lean
h : a = b
```

就可以使用 `rw [h]`，將目標中符合的 a 改寫成 b。若要反方向改寫，可使用 `rw [← h]`。

改寫不會憑空創造新的事實，而是利用已經成立的等式，將同一個數學對象換成另一種表示方式。

### 6.4 `calc`：把推理寫成等式鏈

```lean
example (a b : Nat) : a + b = b + a := by
  omega
```

對較長的推導，也可以使用 `calc` 逐行寫出等式，並為每一步提供理由。這種形式很適合把紙筆證明轉換成 Lean 程式。

### 6.5 自動化 tactic 的角色

`omega` 和 `grind` 可以協助處理特定類型的目標，減少手動展開運算的工作。不過它們不是「不用證明就通過」的捷徑：tactic 需要產生符合目標的證明內容，而 Lean 核心仍會檢查結果。

## 7. MiniLib 的學習地圖

建議從簡單到困難，不要一開始就挑戰大型分析定理。

| 學習順序 | 建議檔案 | 學習重點 |
|---|---|---|
| 1 | `Examples/Logic.lean` | 命題、否定、合取、析取、反證法 |
| 2 | `Minilib/Logic.lean` | 了解邏輯定理如何從基本原理建立 |
| 3 | `Examples/Set.lean` | 集合運算與集合關係 |
| 4 | `Examples/Algebra.lean` | 群、環與代數等式 |
| 5 | `Minilib/NumberTheory.lean` | 質數、整除、同餘與數論定理 |
| 6 | `Examples/Calculus.lean` | 極限、連續、微分等分析概念 |
| 7 | `Examples/Topology.lean` | 開集、閉集與緊緻性 |
| 8 | `Examples/ProbStat.lean` | 機率與統計相關命題 |

閱讀時可以採取「先看範例，再追原始定義」的方式：

1. 先看定理要證明什麼。
2. 找出程式碼中的假設與結論。
3. 觀察每個 tactic 執行前後的 Goal。
4. 回到 `Minilib/` 中尋找被使用的定義或引理。
5. 嘗試遮住原始證明，自己重寫一次。

## 8. AI 如何協助學習

### 8.1 AI 的定位

AI 可以協助解釋 Lean 語法、提出可能的證明策略、分析錯誤訊息，以及把數學文字轉成 Lean 的初稿。

但是 AI 可能產生不存在的定理名稱、混用 Mathlib tactic，或給出不符合目前 Lean 版本的程式碼。因此，AI 的輸出只能當作建議，最後必須交給 Lean 檢查。

| 工作 | AI 可以協助 | 最後由誰確認 |
|---|---|---|
| 解釋定理 | 用自然語言拆解數學意義 | 學習者確認理解 |
| 提出證明策略 | 建議 induction、rw、calc 等方法 | Lean 檢查 |
| 修正錯誤 | 解讀錯誤訊息並提出修改 | Lean 重新編譯 |
| 解釋 tactic | 說明 Goal 如何改變 | 對照 InfoView |
| 判斷證明是否成立 | 協助閱讀檢查結果 | Lean kernel 與公理稽核 |

### 8.2 建議的 AI 學習流程

1. **先選定一個定理**：例如 `Nicomachus.lean` 中的 `nicomachus`。
2. **先讀懂數學敘述**：確認變數代表什麼、要證明什麼。
3. **請 AI 給提示**：要求先給策略，不要直接給完整答案。
4. **自己寫 Lean 程式**：依照提示完成一小段。
5. **使用 InfoView 或 Lake 檢查**：查看錯誤與剩餘目標。
6. **請 AI 解釋錯誤**：提供完整錯誤訊息，不要只說「不能執行」。
7. **完成後自己重寫**：確認自己真的理解每一步。

### 8.3 可直接使用的提示詞

**提示一：先理解數學命題**

```text
請用繁體中文解釋以下 Lean 4 定理的數學意義。
請指出變數、前提、結論，並用一個簡單數字例子說明。
先不要提供完整證明。
```

**提示二：逐步學習證明**

```text
我正在使用 Lean 4 + ccc-lean/lean-minilib，不是 Mathlib。
請解釋以下證明目前的 Goal、每個 tactic 的作用，以及下一步的數學理由。
請優先提供提示，不要直接替我完成全部程式碼。
若不確定某個名稱是否存在，請提醒我用 #check 查證。
```

**提示三：協助除錯**

```text
以下是我在 Lean 4 + MiniLib 遇到的錯誤訊息與程式碼。
請先說明錯誤代表什麼，再提供最小幅度的修改。
不要使用 MiniLib 沒有提供的 Mathlib tactic。
```

## 9. 如何判斷證明真的完成

這是本專題最重要的問題之一：**為什麼 Lean 顯示沒有剩餘目標，就能說證明完成？**

### 9.1 從 Goal 到證明項

當我們開始證明一個定理時，Lean 會建立一個目標型別。每個 tactic 都必須把目前的目標轉換成更小的子目標，或直接提供可檢查的證明項。

當所有子目標都被解決，Lean 就能組合出一個完整的證明項。核心型別檢查器會確認這個證明項的型別與原本的命題相符。

所以「證明完成」不是因為畫面沒有紅字，也不是因為 AI 說答案正確，而是因為 Lean 的核心檢查器確認：這個證明項確實符合所要求的命題型別。

### 9.2 為什麼 tactic 可以幫忙？

像 `rfl`、`rw`、`omega`、`grind` 這些 tactic，是協助建構證明的工具。它們負責把證明步驟轉成 Lean 可以檢查的形式。

真正值得信任的關鍵，是最終產生的證明仍要通過 Lean 核心的型別檢查。不能因為某個 tactic 名稱聽起來很強，就假設它一定正確。

### 9.3 公理與證明的信任邊界

形式化證明不是完全不依賴任何基本假設。數學系統需要明確的公理，才能從基礎規則建立理論。

MiniLib 的專案說明列出其自訂數學基礎假設，包括排中律 `em`、實數 `Real`、實數的有序域結構，以及 Dedekind 完備性；另外也會依賴 Lean 的標準公理或型別理論原則。實際某個定理依賴哪些公理，應以該定理的檢查結果為準。

可以用：

```lean
#print axioms Minilib.nicomachus
```

查看定理依賴的公理（請依實際命名空間與匯入情況調整名稱）。

### 9.4 `sorry` 為什麼不能當成完成？

`sorry` 是 Lean 中用來暫時填補尚未完成證明的佔位方式。它可以讓開發者先繼續撰寫其他程式，但不代表數學證明已經完成。

正式成果應確認沒有依賴 `sorryAx`，也沒有偷偷加入未經允許的自訂公理。可以用 `#print axioms` 檢查單一定理；若專案提供公理稽核腳本，也應執行整體稽核。

### 9.5 完成證明的檢查清單

- [ ] Lean 對檔案沒有報告錯誤。
- [ ] InfoView 顯示沒有剩餘 Goal。
- [ ] 沒有用 `sorry` 取代未完成的證明。
- [ ] 使用 `#print axioms` 檢查定理依賴。
- [ ] 能解釋證明中的主要引理與 tactic。
- [ ] 能在不看原始答案的情況下重新寫出或說明證明。

## 10. 常見問題與除錯

### 10.1 `unknown tactic`

原因可能是使用了目前環境沒有載入的 tactic，或誤用了 Mathlib 的語法。

處理方式：

- 確認檔案有正確的 `import`。
- 確認目前是在 MiniLib 專案中。
- 用 `#check` 或查閱教材確認名稱。
- 請 AI 改用 Lean core / MiniLib 確實提供的工具。

### 10.2 `unknown identifier`

代表 Lean 找不到某個名稱。可能是拼字錯誤、命名空間不同、沒有匯入相關模組，或該名稱本來就不存在。

### 10.3 `unsolved goals`

代表證明還有未完成的子目標。回到 InfoView，逐一確認目前目標與可用假設，不要只在程式碼最後面隨意加 tactic。

### 10.4 `lake` 無法辨識

若 Windows PowerShell 顯示找不到 `lake`，通常是 elan 的執行檔路徑沒有加入 PATH。確認已安裝 elan，並重新開啟終端機；也可以檢查：

```powershell
elan --version
lake --version
```

### 10.5 建置時出現 warning

`warning` 通常是提醒，不一定代表建置失敗；`error` 才表示有錯誤需要處理。仍應閱讀警告內容，避免忽略真正重要的問題。

## 11. 學習心得與結論

透過 MiniLib 的教材，可以看到數學證明不只是把公式寫在紙上，也能被轉換成具有明確規則的程式。Lean 讓每個命題都有清楚的目標，每個推理步驟都需要提供依據；當證明完成時，核心檢查器會確認整份證明是否符合原本的命題。

尼各馬可斯定理讓我理解，證明一個看似複雜的公式時，不一定要直接處理最後的式子。可以先定義部分和，再透過歸納法建立輔助定理，最後利用等式改寫和算術推理完成主定理。這種把大問題拆成小問題的方式，也能應用在其他數學領域與程式設計。

AI 在學習過程中扮演助教角色，可以幫助解釋語法、理解錯誤與尋找證明方向；但 AI 的回答不等於正確證明。真正的驗證仍要交給 Lean。這也讓我理解到形式化證明的價值：它把原本可能含糊的推理，轉成可以逐步檢查的內容。

**本專題最重要的收穫是：AI 幫助我們學會如何思考與撰寫證明，而 Lean 負責檢查證明是否真的成立。能通過檢查、理解每個步驟，並清楚說明所依賴的公理，才算真正學會形式化數學證明。**

## 12. 參考資料

1. [ccc-lean/lean-minilib：MiniLib 原始碼與教材](https://github.com/ccc-lean/lean-minilib)
2. [MiniLib：Nicomachus.lean](https://github.com/ccc-lean/lean-minilib/blob/main/Minilib/Nicomachus.lean)
3. [MiniLib：Examples 範例目錄](https://github.com/ccc-lean/lean-minilib/tree/main/Examples)
4. [Lean 4 官方網站](https://lean-lang.org/)
5. [Lean 4 官方文件](https://lean-lang.org/doc/reference/latest/)
6. [elan：Lean 工具鏈管理器](https://github.com/leanprover/elan)
