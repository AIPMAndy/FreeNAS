// Localized interface, including text added by the app after the first render.
(() => {
  const article = document.querySelector('article.doc-article:not([lang])');
  if (article) {
    article.setAttribute('lang','zh-CN');
    article.querySelectorAll('p,li,table,blockquote').forEach(el => el.dataset.original = '');
  }
  const key = 'FreeNAS:language';
  const words = {
    "备份任务显示成功，能确认文件可恢复吗？": "Does a successful backup prove that I can restore a file?",
    "还不能。第 2 天的验收依据是有独立副本，且测试文件与恢复到另一目录的副本具有相同的 SHA-256 校验值。": "No. Day 2 calls for an independent backup and matching SHA-256 checksums for a test file and the copy restored to a separate folder.",
    "这里只读验收标准。一个文件通过，也不能说明整个资料库都能恢复。": "This is a reading exercise. One matching file cannot establish recoverability of an entire library.",
    "查看第 2 天的原文。记录缺失或校验值不同时，保留原件，把结果标为待核对。": "Read the Day 2 section. If records are missing or checksums differ, keep the original and mark the result unverified.",
    "定位第 2 天": "Show Day 2",
    "阅读验收标准": "Read the criteria",
    "第 23 章恢复实验": "Chapter 23 recovery lab",
    "AI 导读": "AI guide",
    "示例 JSON": "Example JSON",
  "咨询提纲 · 整理团队知识库需求": "Brief · Plan a team knowledge base",
  "如需 AI 工作流咨询，可先与 Andy 确认目标、交付和费用。使用本站无需咨询。": "For optional AI workflow consulting, agree on goals, deliverables and fees with Andy first. The site is free to use.",
  "编辑咨询提纲": "Edit your brief",
  "只在本页编辑。请勿填入密码、地址或内部资料。复制后可自行发给微信 AIPMAndy。": "Edited only on this page. Omit passwords, addresses and internal data. Copy and send it yourself to AIPMAndy on WeChat.",
  "复制提纲": "Copy brief",
  "查看咨询流程 ↗": "How consultations work ↗",
  "复制当天链接": "Copy day link",
  "标记完成": "Mark done",
  "已完成 · 撤销": "Done · Undo",
  "正在读取搜索索引…": "Loading the search index…",
  "核心亮点一览": "Highlights",
  "这不是一本普通 NAS 说明书": "What this guide covers",
  "从这里开始": "Where to start",
  "AI 时代的 NAS 四层架构": "Four layers of a NAS",
  "推荐的数据分工": "Where data belongs",
  "完整知识地图": "Topic map",
  "A. NAS 基础与硬件": "A. Hardware basics",
  "B. 网络、安全与可靠性": "B. Networks and recovery",
  "C. 服务与自动化": "C. Services and automation",
  "D. AI 与开发者工作流": "D. AI and development",
  "E. 实战、运维与持续维护": "E. Operations",
  "F. 平台专项与进阶实战": "F. Advanced topics",
  "覆盖的 8 大平台": "Eight platforms",
  "真实设备实验室：极空间 Z2 Pro": "Lab · ZSpace Z2 Pro",
  "安全红线": "Safety limits",
  "本地构建静态站与运行测试": "Build and test locally",
  "项目质量标准与维护规则": "Quality and maintenance",
  "作者与项目": "About the project",
  "第一天：先搞清楚现有资源": "Day 1 · Inventory",
  "第二天：先恢复，再增加应用": "Day 2 · Recovery",
  "第三天：让电脑和 NAS 形成可靠分工": "Day 3 · Connect a computer",
  "第四天：保住代码和开发成果": "Day 4 · Archive code",
  "第五天：让 AI 只读 NAS": "Day 5 · Read-only access",
  "第六天：私人知识库最小可行实验": "Day 6 · Document retrieval",
  "第七天：稳定自动化": "Day 7 · Automation",
  "三类场景的最小设备架构": "Example setups"
,
  "微信": "WeChat",
  "微信 AIPMAndy": "WeChat AIPMAndy",
  "微信号": "WeChat ID",
  "复制": "Copy",
  "复制微信号": "Copy WeChat ID",
  "已复制": "Copied",
  "已选中": "Selected",
  "请手动复制": "Select and copy",
  "复制微信号 AIPMAndy": "Copy WeChat ID AIPMAndy",
  "个人官网": "Personal site",
  "公司官网": "Company site",
  "星觉科技": "Company site",
  "个人官网 ↗": "Personal site ↗",
  "联系": "Contact",
  "问题反馈": "Feedback",
  "回到顶部 ↑": "Back to top ↑",
  "主导航": "Main navigation",
  "跳至正文": "Skip to content",
  "分享": "Share",
  "复制链接": "Copy link",
  "复制失败，请手动选中复制": "Copy manually",
  "复制链接失败，请手动复制": "Select the link to copy it",
  "已复制链接": "Link copied",
  "手动复制": "Copy manually",
  "切换到深色模式": "Switch to dark mode",
  "切换到浅色模式": "Switch to light mode",
  "切换深浅色模式": "Toggle theme",
  "深色": "Dark",
  "浅色": "Light",
  "全部": "All",
  "免费开源": "Free and open source",
  "联系作者": "Contact",
  "咨询与服务": "Consulting",
  "关于作者": "About Andy",
  "FreeNAS · AI 时代的 NAS 私有数据中心实战手册": "The NAS handbook",
  "FreeNAS — AI-Era NAS Playbook": "FreeNAS — AI-Era NAS Playbook",
  "Contributing to FreeNAS": "Contributing to FreeNAS",
  "Security Policy": "Security policy",
  "FreeNAS · 项目路线图": "00 · Roadmap",
  "01 · NAS 基础、硬件与选购": "01 · Choosing NAS hardware",
  "02 · 存储设计、文件系统与权限": "02 · Storage and permissions",
  "03 · AI 时代 NAS 架构：从文件柜到个人数据中心": "03 · Private data architecture",
  "04 · 网络、协议与远程访问": "04 · Networking and remote access",
  "05 · 备份、快照与灾难恢复": "05 · Backups and disaster recovery",
  "06 · NAS 安全基线": "06 · NAS security baseline",
  "07 · Docker、Compose 与自托管服务": "07 · Docker and self-hosting",
  "08 · AI Agent、MCP、Skill 与 NAS": "08 · AI agents and MCP",
  "09 · GitHub、Mac 与 NAS：AI Coding 数据协作": "09 · GitHub, Mac and NAS",
  "10 · 自托管应用地图：NAS 上值得部署什么": "10 · Self-hosted services",
  "11 · NAS 品牌与系统横向比较": "11 · Comparing NAS platforms",
  "12 · 极空间 Z2 Pro 实战：从家庭 NAS 到 AI 数据节点": "12 · ZSpace Z2 Pro case study",
  "13 · 家庭、影音、照片与团队场景": "13 · Photos, media and teams",
  "14 · 性能优化与容量规划": "14 · Capacity planning",
  "15 · NAS 故障排查手册": "15 · Troubleshooting",
  "16 · AI 知识库、索引与 RAG：让 AI 找到 NAS 中的资料": "16 · Search and RAG",
  "17 · 自动化工作流与任务编排": "17 · Automation",
  "18 · 模板、部署清单与验收表": "18 · Templates and checklists",
  "19 · NAS 术语表": "19 · Glossary",
  "20 · 官方资料、项目与参考来源": "20 · References",
  "21 · 自托管应用部署配方": "21 · Application recipes",
  "22 · NAS Homelab 实验项目清单": "22 · Homelab projects",
  "23 · 灾难恢复实验室": "23 · Recovery lab",
  "24 · NAS 性能测试与基准记录": "24 · Performance benchmarks",
  "25 · NAS 的 100 种玩法": "25 · 100 NAS use cases",
  "26 · 极空间官方 Agent Skill：安装、授权与验收": "26 · ZSpace agent skill",
  "27 · 7 天把 NAS 变成 AI 时代生产力基础设施": "27 · Seven-day plan",
  "28 · 对抗式审核台账": "28 · Review log",
  "平台实战指南": "Platform guides",
  "飞牛 fnOS 实战": "fnOS guide",
  "Debian / Ubuntu 自组 NAS": "Debian and Ubuntu NAS",
  "QNAP QTS / QuTS hero 实战": "QNAP QTS and QuTS hero",
  "Synology DSM 实战": "Synology DSM",
  "TrueNAS SCALE 实战": "TrueNAS SCALE",
  "UGREEN NAS / UGOS Pro 实战": "UGREEN NAS / UGOS Pro",
  "Unraid 实战": "Unraid",
  "极空间 ZSpace 实战": "ZSpace",
  "FreeNAS Examples": "FreeNAS examples",
  "备份示例": "Backup examples",
  "Docker Compose 模板说明": "Compose templates",
  "AI 时代 NAS 实战 · by AI酋长Andy": "NAS playbook by Andy",
  "随手查阅的 NAS 手册": "Practical NAS handbook",
  "NAS 实战手册": "The NAS handbook",
  "从第一块硬盘到第一次恢复，把每一步变成可以检查的结果。": "Plan your first drive, rehearse recovery and check each step. Chapters include an English overview and the original Chinese text.",
  "选购与硬件 →": "Choose hardware →",
  "100 种玩法": "100 projects",
  "7 天实战路线": "Seven-day plan",
  "打开完整路线 ↗": "Full plan ↗",
  "盘点设备与目录": "Take inventory",
  "记录型号、系统和可用空间，划出独立测试目录。": "Record the model, system and free space. Set aside a test directory.",
  "演练备份恢复": "Rehearse recovery",
  "恢复一份测试文件，核对原件与副本的校验值。": "Restore a test file and compare its checksum with the original.",
  "挂载与归档": "Connect a computer",
  "用普通账号检查本机共享目录的访问范围。": "Use a standard account to review share permissions.",
  "为代码留一份副本": "Archive your code",
  "记录提交版本和归档校验值，检查恢复记录。": "Record the revision, archive checksum and recovery result.",
  "给 AI 只读权限": "Review agent access",
  "确认指定资料可读，范围外的文件无法访问。": "Confirm that approved files are readable and others are out of scope.",
  "验证资料检索": "Check search results",
  "从样本文档中找回原文件和页码。": "Locate the original file and page for each sample answer.",
  "安排轻量自动化": "Plan small automations",
  "检查审批、运行日志和失败通知。": "Review approvals, run history and failure notifications.",
  "按天选择": "Choose a day",
  "阅读本节 →": "Read this step →",
  "首页": "Home",
  "首页总览": "Overview",
  "知识地图": "Handbook",
  "快速开始": "Quick start",
  "全部章节": "All chapters",
  "品牌专项": "Platforms",
  "模板与项目": "Templates and projects",
  "本页目录": "On this page",
  "搜索全站文档": "Search the handbook",
  "试试备份、SMB、Docker": "SMB, backups…",
  "快捷键": "Shortcuts",
  "或": "or",
  "清空搜索": "Clear search",
  "站内搜索": "Site search",
  "全站知识地图": "Site navigation",
  "暂时无法搜索。请展开知识地图浏览，或重新输入关键词再试。": "Search unavailable. Open the handbook list or type again to retry.",
  "代码已选中，请使用浏览器的复制功能。": "Code selected. Use Copy in your browser.",
  "没有找到匹配文档，试试更短的关键词（如 SMB、极空间、备份、Agent）。": "No matches. Try a shorter search such as SMB or backup.",
  "返回顶部": "Back to top",
  "免费开源 · MIT": "Open source · MIT",
  "按平台直达": "Platform guides",
  "飞牛 fnOS": "fnOS",
  "极空间 ZSpace": "ZSpace",
  "UGREEN 绿联": "UGREEN",
  "自组 Linux NAS": "Linux NAS",
  "品牌与项目": "Project links",
  "核心学习路径": "Reading paths",
  "覆盖的主流 NAS 平台": "Platform shortcuts",
  "从目录权限、3-2-1 备份、挂载到 AI 只读接入的每日清单": "Daily steps from access roles and backups to read-only AI.",
  "阅读指南 →": "Read guide →",
  "100 种 NAS 玩法": "100 NAS use cases",
  "覆盖家庭影音、开发者归档、AI Agent、自动化与 Homelab": "Media, developer archives, AI and home labs.",
  "AI Agent & MCP 接入": "AI agents & MCP",
  "让 Codex / Claude Code / WorkBuddy 安全检索并调用 NAS": "Controlled document access for coding assistants.",
  "极空间官方 Skill": "ZSpace skill",
  "极空间 Z2 Pro 实测、官方 Skill 安装、OAuth 与权限验收": "Z2 Pro notes, installation, OAuth and permissions.",
  "活跃分支放本机 SSD，归档校验放 NAS，拒绝 SMB 写坏仓库": "Local workspaces with verified NAS archives.",
  "安全基线与容灾": "Security and recovery",
  "零公网裸奔、最小权限、3-2-1 备份与真实恢复演练标准": "Least privilege, independent backups and recovery tests.",
  "分享本页": "Share page",
  "核心章节": "Chapter",
  "总览": "Overview",
  "配置示例": "Example",
  "项目说明": "Project",
  "面包屑导航": "Breadcrumbs",
  "上下篇导航": "Reading order",
  "← 上一篇": "← Previous",
  "下一篇 →": "Next →",
  "已复制 ✓": "Copied ✓",
  "代码已复制到剪贴板": "Code copied",
  "已复制微信号 AIPMAndy": "WeChat ID AIPMAndy copied",
  "复制失败，请手动选中微信号 AIPMAndy 复制": "Select and copy the WeChat ID AIPMAndy manually",
  "AI酋长Andy · 星觉科技": "Andy · Xingjue Technology",
  "个人官网 metaver.vip": "Personal site · metaver.vip",
  "公司官网 www.a6no1.cn": "Company site · www.a6no1.cn",
  "AI + IP / 陪跑服务": "Coaching",
  "醒觉知识库": "Knowledge base",
  "手册导读": "Reading guide (Chinese)",
  "GitHub 仓库": "GitHub repository",
  "在 GitHub 查看源码 ↗": "Source on GitHub ↗",
  "本文 Markdown 源文档及版本历史": "Source and history",
  "· 来源日期以正文和 Git 历史为准，不将构建日期视为事实核验日期。": "· Check the article and its history for verification dates.",
  "独立开源知识库 · 非旧版 FreeNAS 系统 · 不隶属于任何 NAS 硬件或系统厂商": "An independent handbook with no affiliation to the legacy FreeNAS OS or NAS vendors.",
  "面向企业做 AI + IP 获客，面向个人做高管 AI 陪跑，并把一线实战开源成免费中文手册。文档全部免费阅读，无需加微信；交流 NAS、AI 工作流与合作，微信备注": "Andy publishes free practical handbooks and offers AI coaching and consulting. To discuss NAS or AI workflows on WeChat, mention",
  "。": ".",
  "打开在线文档站 →": "Open the online handbook →",
  "GitHub 源码": "GitHub source",
  "前往阅读 →": "Read →",
  "打开本地完整版": "Open local build",
  "独立开源的 NAS 实战手册。可打开已构建的本地站点，或从源码生成完整文档。": "Open the local build of this independent NAS handbook, or build it from source.",
  "从备份、挂载到 AI Agent 只读接入": "From backup and shares to read-only agent access",
  "家庭、开发者、AI Agent 与 Homelab 全景图": "Ideas for home, development, AI and home labs",
  "安装、OAuth 授权与最小权限验收": "Setup, OAuth and permission checks",
  "篇系统章节": "Chapters",
  "种实用玩法": "Use cases",
  "大主流平台": "Platforms",
  "分享章节": "Share chapter"
};
  const toggle = document.getElementById('language');
  const root = document.documentElement;
  const originalTitle = document.title;
  let saved;
  try { saved = localStorage.getItem(key); } catch {}
  let english = saved ? saved === 'en' : !/^zh\b/i.test(navigator.language);
  const originals = new WeakMap();

  function translate(value) {
    if (Object.hasOwn(words, value)) return words[value];
        if (/^知识地图（/.test(value)) return 'Handbook (' + value.match(/\d+/)[0] + ' pages)';
    if (/^约 \d+ 分钟阅读/.test(value)) return value.match(/\d+/)[0]+' min read';
    if (/^找到 \d+ 条相关结果/.test(value)) {
      const count = value.match(/\d+/)[0];
      return count + (count === '1' ? ' result' : ' results') + ' · ↑↓ to select, Enter to open';
    }
    return value;
  }
  function localize(node, prop) {
    const initial = prop ? node.getAttribute(prop) : node.nodeValue;
    if (!initial) return;
    const memory = originals.get(node);
    const last = memory?.[prop];
    const source = last?.result === initial ? last.source : initial;
    const result = english ? source.replace(source.trim(), () => translate(source.trim())) : source;
    if (result === initial) return;
    if (prop) node.setAttribute(prop, result);
    else node.nodeValue = result;
    originals.set(node, {...memory, [prop]: {source, result}});
  }
  function visit(node) {
    if (node.nodeType === 3) {
      if (node.nodeValue.trim()) localize(node, '');
      return;
    }
    if (node.nodeType !== 1 || node.matches('script,style,pre,svg,[data-original],#language')) return;
    for (const attr of ['aria-label','placeholder','title','alt']) {
      if (node.hasAttribute(attr)) localize(node,attr);
    }
    node.childNodes.forEach(visit);
  }
  const updates = new MutationObserver(records => {
    if (!english) return;
    for (const change of records) {
      if (change.target.closest('pre,script,style,[data-original],#language')) continue;
      if (change.attributeName) localize(change.target,change.attributeName);
      else change.addedNodes.forEach(visit);
    }
  });
  function setLanguage() {
    updates.disconnect();
    root.lang = english ? 'en' : 'zh-CN';
    document.title = english ? "FreeNAS \u00b7 The NAS handbook" : originalTitle;
    toggle.textContent = english ? '中文' : 'EN';
    toggle.lang = english ? 'zh-CN' : 'en';
    toggle.setAttribute('aria-label',english ? '切换到中文' : 'EN · Switch to English');
    visit(document.body);
    if (english) updates.observe(document.body, {subtree:true,childList:true,attributeFilter:['aria-label','title','placeholder']});
    document.dispatchEvent(new CustomEvent('languagechange',{detail:root.lang}));
  }
  toggle.addEventListener('click', () => {
    english = !english;
    try { localStorage.setItem(key,english ? 'en' : 'zh'); } catch {}
    setLanguage();
  });
  setLanguage();
})();

(() => {
  const message = document.createElement('div');
  message.id = 'feedback';
  message.role = 'status';
  message.addEventListener('keydown', event => {
    if (event.key !== 'Escape') return;
    event.preventDefault();
    message.querySelector('button')?.click();
  });
  document.body.append(message);
  let timer;
  document.addEventListener('click', async event => {
    const button = event.target.closest('[data-andy], [data-share]');
    if (!button) return;
    const contact = button.hasAttribute('data-andy');
    const text = contact ? 'AIPMAndy' : button.dataset.share || document.querySelector('link[rel=canonical]').href;
    clearTimeout(timer);
    const en = document.documentElement.lang === 'en';
    try {
      await navigator.clipboard.writeText(text);
      if (!contact) document.dispatchEvent(new Event('freekit:copied'));
      message.textContent = contact ? (en ? 'WeChat ID copied' : '已复制微信号 AIPMAndy') : (en ? 'Link copied' : '已复制链接');
      timer = setTimeout(() => message.replaceChildren(), 2400);
    } catch {
      const input = document.createElement('input');
      const close = document.createElement('button');
      input.value = text;
      input.readOnly = true;
      const help = en ? 'Select and copy manually' : '请长按或选中后手动复制';
      input.setAttribute('aria-label',help);
      close.textContent = en ? 'Close' : '关闭';
      close.onclick = () => { message.replaceChildren(); button.focus(); };
      message.replaceChildren(help, input, close);
      input.focus(); input.select();
    }
  });
})();

const days = document.querySelectorAll('[data-day]');
days.forEach(day => day.addEventListener('click', () => {
  for (const item of days) {
    item.setAttribute('aria-pressed',String(day === item));
    document.getElementById(item.getAttribute('aria-controls')).hidden = day !== item;
  }
}));

(() => {
  const button = document.getElementById('day-done');
  if (!button) return;
  const key = 'FreeNAS:completedDays';
  const done = new Set();
  const tabs = [...document.querySelectorAll('[data-day]')];
  const active = () => tabs.find(el => el.ariaPressed === 'true').dataset.day;
  const note = document.getElementById('day-status');
  let temporary = false;
  try {
    const saved = JSON.parse(localStorage.getItem(key) || '[]');
    if (Array.isArray(saved)) saved.filter(day => /^[1-7]$/.test(day)).forEach(day => done.add(String(day)));
  } catch { temporary = true; }
  function updateDay() {
    const current = active();
    tabs.forEach(el => el.classList.toggle('done',done.has(el.dataset.day)));
    button.setAttribute('aria-pressed',String(done.has(current)));
    button.textContent = done.has(current) ? '已完成 · 撤销' : '标记完成';
    document.getElementById('day-total').textContent = done.size + ' / 7';
    const link = new URL(document.querySelector('[rel=canonical]').href);
    link.searchParams.set('day',current);
    document.getElementById('share-day').dataset.share = link.href;
    const en = document.documentElement.lang === 'en';
    note.textContent = temporary ? (en ? 'Progress lasts until this page closes.' : '当前浏览器无法保存进度，关闭页面后失效。') :
      done.size ? (en ? 'Progress stays on this device. The link shares only the day.' : '进度只保存在本机，链接仅分享当天任务。') : '';
  }
  button.addEventListener('click', () => {
    const day = active();
    if (done.has(day)) done.delete(day); else done.add(day);
    try { localStorage.setItem(key, JSON.stringify([...done])); temporary = false; } catch { temporary = true; }
    updateDay();
  });
  const requested = new URLSearchParams(location.search).get('day');
  const step = tabs.find(el => el.dataset.day === requested) || tabs.find(el => !done.has(el.dataset.day));
  if (step) step.click();
  tabs.forEach(el => el.addEventListener('click', updateDay));
  document.addEventListener('languagechange',updateDay);
  updateDay();
})();

// Only coarse, in-page actions. No requests, persistent identifiers or user text.
(() => {
  const form = document.getElementById('inquiry');
  if (!form) return;
  const lang = () => document.documentElement.lang === 'en';
  const fromShare = new URLSearchParams(location.search).has('day');
  const source = fromShare ? 'shared-link' : !document.referrer ? 'direct' :
    document.referrer.startsWith(location.origin + '/') ? 'same-site' : 'referral';
  function step(event) {
    document.dispatchEvent(new CustomEvent('freekit:step', {
      detail: { product: 'FreeNAS', event, source, language: lang() ? 'en' : 'zh' }
    }));
  }
  step('view');
  let activated = false;
  function activate(event) {
    if (activated || !event.isTrusted || !event.target.closest('[data-day],#day-done,.day a')) return;
    if (event.type === 'click' && event.target.matches('input,select')) return;
    if (event.target.matches('input,select') && !event.target.validity.valid) return;
    activated = true;
    step('activate');
  }
  document.addEventListener('click', activate);
  document.addEventListener('submit', activate);
  document.addEventListener('change', activate);
  document.addEventListener('freekit:copied', () => step('share_copy'));
  const draft = document.getElementById('brief-draft');
  const note = document.getElementById('brief-status');
  const contact = document.getElementById('consult-scope');
  let edited = false;
  draft.addEventListener('input', () => { edited = true; note.textContent = ''; });
  const meta = [...document.querySelectorAll('meta[name="description"],meta[property="og:description"],meta[name="twitter:description"]')].map(el => [el,el.content]);
  function translate() {
    if (!edited) draft.value = lang()
      ? 'FreeNAS\n1. My role and stage\n2. Objective and deadline\n3. Current obstacle (e.g. testing a shared knowledge workflow)\n4. Preferred support (one session or follow-up)'
      : 'FreeNAS\n1. 我的角色和阶段\n2. 目标和时间范围\n3. 卡点（例如团队资料分散，想先验证一个检索场景）\n4. 希望单次咨询还是分阶段陪跑';
    note.textContent = '';
    for (const [el, original] of meta) el.content = lang() ? 'Follow a seven-day NAS learning plan, keep progress on this device and share one task at a time.' : original;
    const ogTitle = document.querySelector('meta[property="og:title"]');
    if (ogTitle) ogTitle.content = document.title;
    const ogLocale = document.querySelector('meta[property="og:locale"]');
    if (ogLocale) ogLocale.content = lang() ? 'en_US' : 'zh_CN';
  }
  translate();
  document.addEventListener('languagechange', translate);
  form.addEventListener('toggle', () => { if (form.open) step('brief_open'); });
  contact.addEventListener('click', () => step('consult_info'));
  document.getElementById('copy-brief').addEventListener('click', async () => {
    if (!draft.value.trim()) {
      note.textContent = lang() ? 'Add a goal before copying.' : '请先写下目标。';
      draft.focus();
      return;
    }
    try {
      await navigator.clipboard.writeText(draft.value.trim());
      note.textContent = lang() ? 'Copied. Nothing was sent.' : '提纲已复制，尚未发送。';
      step('brief_copy');
    } catch {
      draft.focus();
      draft.select();
      note.textContent = lang() ? 'Copy the selected text manually.' : '请手动复制已选中的提纲。';
    }
  });
})();
