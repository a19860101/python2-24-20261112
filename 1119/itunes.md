#  Search API參數
## 1. Search API 參數總表
| 參數 | 用途 | 範例 | 常用程度 |
|---|---|---|---|
| `term` | 搜尋關鍵字 | `告五人` | ★★★★★ |
| `country` | 指定國家或商店地區 | `TW`、`JP`、`US` | ★★★★★ |
| `media` | 指定媒體類型 | `music`、`movie` | ★★★★★ |
| `entity` | 指定搜尋結果類型 | `album`、`song` | ★★★★★ |
| `limit` | 限制回傳數量 | `10`、`50` | ★★★★★ |
| `attribute` | 指定搜尋欄位 | `artistTerm` | ★★★★☆ |
| `explicit` | 是否包含限制級內容 | `Yes`、`No` | ★★★☆☆ |
| `lang` | 回傳結果的語言 | `en_us`、`ja_jp` | ★★☆☆☆ |
| `callback` | 設定 JSONP 回呼函式 | `myCallback` | ★☆☆☆☆ |
| `version` | JSON 回傳格式版本 | `1`、`2` | ★☆☆☆☆ |
## 2. media 與 entity 對照表
| media | 代表意義 | 常見 entity |
|---|---|---|
| `music` | 音樂 | `song`、`album`、`musicArtist`、`musicTrack` |
| `movie` | 電影 | `movie`、`movieArtist` |
| `podcast` | Podcast | `podcast`、`podcastEpisode`、`podcastAuthor` |
| `musicVideo` | 音樂影片 | `musicVideo`、`musicArtist` |
| `audiobook` | 有聲書 | `audiobook`、`audiobookAuthor` |
| `tvShow` | 電視節目 | `tvSeason`、`tvEpisode` |
| `software` | App 軟體 | `software`、`iPadSoftware`、`desktopSoftware` |
| `ebook` | 電子書 | `ebook` |
| `shortFilm` | 短片 | `shortFilm`、`shortFilmArtist` |
| `all` | 所有媒體 | `album`、`allArtist`、`allTrack` 等 <br/>|
## 3. attribute 搜尋欄位對照表
| attribute | 意義 | 常用程度 |
|---|---|---|
| `artistTerm` | 依歌手名稱搜尋 | ★★★★★ |
| `songTerm` | 依歌曲名稱搜尋 | ★★★★★ |
| `albumTerm` | 依專輯名稱搜尋 | ★★★★★ |
| `composerTerm` | 依作曲者搜尋 | ★★★☆☆ |
| `genreIndex` | 依音樂類型索引搜尋 | ★★☆☆ |
| `mixTerm` | 依混音相關資料搜尋 | ★☆☆☆☆ |
| `ratingIndex` | 依分級索引搜尋 | ★☆☆☆☆ |