💸 分帳系統 (Split Bill App)
<img width="1020" height="559" alt="系統總覽流程圖" src="https://github.com/user-attachments/assets/00b929b6-17b9-417a-9765-a0b7d8caa025" />
本專案為一款支援多人協作的行動分帳 App 。旨在解決旅遊、聚餐或室友生活費中，多人輪流付款導致統計困難的痛點 。透過 Firebase 雲端整合，實現跨裝置的即時支出紀錄與自動化結算功能 。 

🚀 核心功能 (Core Features)

1. 會員驗證與資料同步 (Auth & Sync)帳號管理：使用 Firebase Authentication 進行 Email/密碼註冊與登入 。  即時同步機制：採用 Cloud Firestore 的 Snapshot Listener，讓所有群組成員在任何裝置上都能即時看到支出的新增、修改或刪除 。
2. 多人群組協作 (Group Management)精準加入成員：透過 Email 搜尋已註冊會員，將其加入特定群組 。  權限控管：利用 memberIds 陣列儲存成員 UID，確保只有群組內的人可讀取該群組資料 。
<img width="1016" height="565" alt="add" src="https://github.com/user-attachments/assets/5805b35b-ae82-403a-be75-3c9eb1d50e3a" />

3. 支出紀錄與自動結算 (Expense & Settlement)彈性分攤設計：新增支出時可自由指定一名付款人與多名分攤成員 。  自動化結算邏輯：系統會依據群組內所有支出的付款人與分攤權重，自動產出「誰該給誰多少錢」的結算清單，大幅降低人工計算成本 。
<img width="1019" height="561" alt="result" src="https://github.com/user-attachments/assets/b9392d86-b178-4f9b-8b55-5a842c2897d0" />
     
 🛠️ 技術架構 (Tech Stack)
 
 前端開發：Android Kotlin 。  介面組件：XML Layout 與 RecyclerView (用於高效呈現支出清單與群組列表) 。  雲端服務：Firebase Authentication：管理使用者權限與 UID 辨識 。  Cloud Firestore：非關聯式文件資料庫，儲存使用者、群組及支出子集合 。 
 
 🧱 資料架構設計
 
 (Data Architecture)本專案採用三層式的集合結構來組織數據 ：  users 集合：儲存 UID、姓名與 Email 。  groups 集合：儲存群組名稱、成員名單、總支出及建立者資訊 。  spends 子集合：巢狀存儲於 groups/{groupId}/ 下，記錄每一筆細目、金額、付款人與分攤者 。  
  <img width="1017" height="560" alt="firebase" src="https://github.com/user-attachments/assets/4256d1d8-e339-47ed-94d1-86860f847092" />

 🔮 未來展望 (Future Roadmap)
 
 群組邀請機制：規劃改用邀請碼功能，簡化加入群組的流程 。  安全性規則強化：撰寫 Firestore Security Rules，從伺服器端嚴格限制資料讀寫權限 。  視覺化圖表：新增支出分類標籤（如交通、餐飲），並生成比例圖表以便理財分析 。  付款狀態追蹤：加入「已結清」勾選功能，追蹤成員間的實際還款狀況 。<img width="1020" height="559" alt="系統總覽流程圖" src="https://github.com/user-attachments/assets/d747cb25-c37d-415d-bfac-edca7c803730" />

