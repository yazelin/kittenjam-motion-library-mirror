# kittenjam-motion-library-mirror

網頁動態效果收藏「Motion Library 動態收藏」的每日快取，附上讓 AI 直接查詢、取用的 skill。

- 原站：<https://motion.kittenjam.com/>
- 原作者作品集：[hannahchao-portfolio.vercel.app](https://hannahchao-portfolio.vercel.app/)（原站頁尾連結）
- 快取版網站：<https://yazelin.github.io/kittenjam-motion-library-mirror/>

## 這個版本多了什麼

原站是給人瀏覽、按按鈕複製提示詞的網頁。這個版本保留同一個網頁，另外提供 AI 能直接使用的入口：

| 入口 | 內容 |
|---|---|
| [`skills/motion-library/`](skills/motion-library/) | AI agent 的 skill。`SKILL.md` 寫明何時使用、怎麼搜尋、怎麼把效果搬進專案；`motion.py` 負責搜尋，並取出單一效果的提示詞、JS 與 CSS，只用 Python 標準函式庫 |
| [`effects.json`](https://yazelin.github.io/kittenjam-motion-library-mirror/effects.json) | 全部 三百多種效果的資料：名稱、說明、元件、時機、技術、情境、提示詞，以及原站「複製提示詞」的完整內容 |
| [`llms.txt`](https://yazelin.github.io/kittenjam-motion-library-mirror/llms.txt) | 給 AI 讀的網站簡介，指向上面兩項與原始碼 |

### 給 AI 用

原站現在有官方 MCP（`https://motion.kittenjam.com/mcp`，設定方式見[原站 Q&A](https://motion.kittenjam.com/faq/)），一般情況接那個就好。需要預覽動畫的 JS、CSS 原始碼時再用下面的 skill。

把 skill 裝進 agent 的 skill 目錄（Claude Code 為例）：

```bash
git clone https://github.com/yazelin/kittenjam-motion-library-mirror.git
ln -s "$PWD/kittenjam-motion-library-mirror/skills/motion-library" ~/.claude/skills/motion-library
```

其他 agent 直接讀 `skills/motion-library/SKILL.md` 照著做即可。不想安裝的話，對 AI 說「讀 https://yazelin.github.io/kittenjam-motion-library-mirror/llms.txt，幫我的按鈕挑一個 hover 效果」也可以。

```bash
python3 skills/motion-library/motion.py search button hover
python3 skills/motion-library/motion.py show 1
```

## 和原站相比改了什麼

GitHub Actions 每天台灣時間 03:17 執行 `build.py`，抓一次原站中文版並部署到 GitHub Pages：

1. 快取站放在子目錄，所以把根路徑改寫成相對路徑；沒有快取的頁面（英文版、FAQ、單一效果頁）連回原站。原作者的流量統計（Vercel Analytics、GoatCounter）拿掉，避免快取站的瀏覽算進原站。GSAP 與 Google Fonts 照原站從 CDN 載入。
2. 多產出 `effects.json` 和 `llms.txt`（見上一節）。`effects.json` 是從原站 `data.js` 轉出來的，內容相同，只多一個 `copy_prompt` 欄位。

要手動更新，到 Actions 分頁對 mirror 按 Run workflow。內容版權歸原作者所有。
