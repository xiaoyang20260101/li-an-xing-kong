// Free setup: website on Cloudflare Pages (*.pages.dev), PC downloads on GitHub Releases.
// Replace xiaoyang20260101 and li-an-xing-kong after creating the public GitHub repository
// (run: python tools/configure_github.py --username <name> --repo li-an-xing-kong).
// Set downloadReady to true only after the first GitHub Release with real files is uploaded;
// until then the download buttons point to the roadmap section instead of a 404 release page.
const SITE_CONFIG = {
  version: "免費測試版 0.1.0",
  size: "依版本公布（大檔會分段下載）",
  downloadReady: false,
  downloadUrl: "https://github.com/xiaoyang20260101/li-an-xing-kong/releases/latest",
  mirrors: {
    github: "https://github.com/xiaoyang20260101/li-an-xing-kong/releases/latest",
    itch: ""
  }
};

const CHARACTERS = {
  lixi: {
    name: "漓曦 × 雪夜",
    meta: "4.5★ · 暗影 · 雙刀刺客",
    image: "assets/characters/lixi.webp",
    alt: "漓曦立繪",
    desc: "星語鎮的夜巡人，外冷內熱。與雪狐星伴雪夜一起收集星光碎片，影瞬斬繞背暴擊，影舞千刃在敵人倒地時打出最高爆發。",
    quote: "「星落無聲，影隨心動。」",
    skill1: "流星技：影瞬斬",
    skill2: "星河傾瀉：影舞千刃"
  },
  xingyao: {
    name: "星遙",
    meta: "5★ · 星光 · 增益法師",
    image: "assets/characters/xingyao.webp",
    alt: "星遙立繪",
    desc: "觀星塔的守護者，優雅溫柔。能為全隊帶來攻擊與暴擊增益，星河天幕展開時，夜空會重新亮起星雨。",
    quote: "「星星不會說謊，只是沉默得比較久。」",
    skill1: "流星技：星軌祝福",
    skill2: "星河傾瀉：星河天幕"
  },
  qingluo: {
    name: "青蘿",
    meta: "4★ · 風 · 弓箭手",
    image: "assets/characters/qingluo.webp",
    alt: "青蘿立繪",
    desc: "活潑的森林巡林人，與櫻花小鹿櫻璃一起長大。擅長連射與弱點狙擊，敵人星勢崩壞倒地時能打出精準追擊。",
    quote: "「風說了，今天適合出門！」",
    skill1: "流星技：風語連射",
    skill2: "星河傾瀉：森嵐箭雨"
  },
  miyin: {
    name: "澪音",
    meta: "4★ · 水 · 治療與護盾",
    image: "assets/characters/miyin.webp",
    alt: "澪音立繪",
    desc: "清泉神社的祭司，軟萌愛睡，卻是最可靠的守護者。治療與護盾會依她的生命值放大，守住整支夜巡小隊。",
    quote: "「慢慢來……水會記得每一條路。」",
    skill1: "流星技：清泉護盾",
    skill2: "星河傾瀉：清泉聖域"
  },
  feili: {
    name: "緋璃",
    meta: "5★ · 火 · 大劍騎士",
    image: "assets/characters/feili.webp",
    alt: "緋璃立繪",
    desc: "星語鎮守備隊長，帥氣直率。重斬能大量削減星勢條，緋焰崩山在敵人倒地時化作處決般的火焰衝擊。",
    quote: "「站我後面。——不，是跟我一起上。」",
    skill1: "流星技：緋焰重斬",
    skill2: "星河傾瀉：緋焰崩山"
  },
  xueli: {
    name: "雪璃",
    meta: "5★ · 冰 · 鐮刀收割",
    image: "assets/characters/xueli.webp",
    alt: "雪璃立繪",
    desc: "尋找極光的雪原旅人，甜美又帶一點小腹黑。雪月迴旋覆蓋大範圍冰霜，萬雪歸寂讓凍結的敵人承受更高暴擊傷害。",
    quote: "「雪落無聲，鐮影如月——開玩笑的，別怕嘛。」",
    skill1: "流星技：雪月迴旋",
    skill2: "星河傾瀉：萬雪歸寂"
  }
};

document.querySelectorAll("[data-version]").forEach((el) => { el.textContent = SITE_CONFIG.version; });
document.querySelectorAll("[data-size]").forEach((el) => { el.textContent = SITE_CONFIG.size; });
const downloadIsReady = SITE_CONFIG.downloadReady && !SITE_CONFIG.downloadUrl.includes("YOUR_");
document.querySelectorAll("[data-download]").forEach((el) => {
  if (downloadIsReady) {
    el.href = SITE_CONFIG.downloadUrl;
    return;
  }
  el.href = "#updates";
  el.classList.add("not-ready");
  const strong = el.querySelector("strong");
  if (strong) {
    strong.textContent = "開發中 · 敬請期待";
  } else {
    el.textContent = "開發中 · 敬請期待（看開發進度）";
  }
  el.setAttribute("aria-label", "PC 版開發中，敬請期待；點此看開發進度");
});
document.querySelectorAll("[data-mirror]").forEach((el) => {
  const key = el.getAttribute("data-mirror");
  if (SITE_CONFIG.mirrors[key]) el.href = SITE_CONFIG.mirrors[key];
});

const characterImage = document.querySelector("#characterImage");
const characterMeta = document.querySelector("#characterMeta");
const characterName = document.querySelector("#characterName");
const characterDesc = document.querySelector("#characterDesc");
const characterQuote = document.querySelector("#characterQuote");
const characterSkill1 = document.querySelector("#characterSkill1");
const characterSkill2 = document.querySelector("#characterSkill2");

function selectCharacter(key) {
  const character = CHARACTERS[key];
  if (!character || !characterImage) return;
  characterImage.src = character.image;
  characterImage.alt = character.alt;
  characterMeta.textContent = character.meta;
  characterName.textContent = character.name;
  characterDesc.textContent = character.desc;
  characterQuote.textContent = character.quote;
  characterSkill1.textContent = character.skill1;
  characterSkill2.textContent = character.skill2;
  document.querySelectorAll("[data-character]").forEach((button) => {
    const active = button.getAttribute("data-character") === key;
    button.classList.toggle("active", active);
    if (button.classList.contains("character-tab")) button.setAttribute("aria-selected", String(active));
  });
}

document.querySelectorAll("[data-character]").forEach((button) => {
  button.addEventListener("click", () => selectCharacter(button.getAttribute("data-character")));
});
