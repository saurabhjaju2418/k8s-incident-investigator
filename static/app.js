"use strict";
const I18N = {
  en:{title:"K8s Incident Investigator",subtitle:"Read-only agent. Sample data. It suggests a fix, a human approves, nothing is executed.",badge:"MVP · sample data · not connected to a real cluster",language:"Language",theme:"Theme",pick:"1. Pick an incident",pickHint:"Select one incident, then run the investigation.",investigate:"Investigate (read-only)",needPick:"Pick an incident first — that is why this button is disabled.",ready:"Ready. The agent will only read sample pods, events and logs.",result:"2. Investigation result",cause:"Root cause",evidence:"Evidence (quoted from sample events/logs)",fix:"Suggested fix",risk:"Risk note",approveH:"3. Human approval gate",yourName:"Your name (for the audit log)",note:"Decision note (optional)",approve:"Approve fix",reject:"Reject fix",memory:"Memory and audit log",memoryHint:"Past investigations and decisions, stored locally in SQLite. Survives restart.",refresh:"Refresh",emptyMemory:"No investigations yet. Run one above and it will appear here.",recorded:"Decision recorded in the audit log. Nothing was executed — this agent is read-only.",restarts:"restarts"},
  hi:{title:"K8s घटना जांचकर्ता",subtitle:"केवल पढ़ने वाला एजेंट। सैंपल डेटा। यह समाधान सुझाता है, इंसान मंज़ूरी देता है, कुछ चलाया नहीं जाता।",badge:"MVP · सैंपल डेटा · असली क्लस्टर से जुड़ा नहीं",language:"भाषा",theme:"थीम",pick:"1. घटना चुनें",pickHint:"एक घटना चुनें, फिर जांच चलाएं।",investigate:"जांच करें (केवल पढ़ें)",needPick:"पहले घटना चुनें — इसलिए यह बटन बंद है।",ready:"तैयार। एजेंट केवल सैंपल पॉड, इवेंट और लॉग पढ़ेगा।",result:"2. जांच परिणाम",cause:"मूल कारण",evidence:"सबूत (सैंपल इवेंट/लॉग से)",fix:"सुझाया समाधान",risk:"जोखिम नोट",approveH:"3. इंसानी मंज़ूरी",yourName:"आपका नाम (ऑडिट लॉग के लिए)",note:"निर्णय नोट (वैकल्पिक)",approve:"समाधान मंज़ूर करें",reject:"समाधान अस्वीकार करें",memory:"मेमोरी और ऑडिट लॉग",memoryHint:"पिछली जांच और निर्णय, स्थानीय SQLite में। रीस्टार्ट के बाद भी रहते हैं।",refresh:"ताज़ा करें",emptyMemory:"अभी कोई जांच नहीं। ऊपर एक चलाएं, यहां दिखेगी।",recorded:"निर्णय ऑडिट लॉग में दर्ज। कुछ चलाया नहीं गया — एजेंट केवल पढ़ता है।",restarts:"रीस्टार्ट"},
  mr:{title:"K8s घटना तपासनीस",subtitle:"फक्त वाचणारा एजंट. सॅम्पल डेटा. तो उपाय सुचवतो, माणूस मंजुरी देतो, काहीही चालवले जात नाही.",badge:"MVP · सॅम्पल डेटा · खऱ्या क्लस्टरशी जोडलेले नाही",language:"भाषा",theme:"थीम",pick:"1. घटना निवडा",pickHint:"एक घटना निवडा, मग तपास चालवा.",investigate:"तपास करा (फक्त वाचा)",needPick:"आधी घटना निवडा — म्हणून हे बटण बंद आहे.",ready:"तयार. एजंट फक्त सॅम्पल पॉड, इव्हेंट आणि लॉग वाचेल.",result:"2. तपास निकाल",cause:"मूळ कारण",evidence:"पुरावा (सॅम्पल इव्हेंट/लॉगमधून)",fix:"सुचवलेला उपाय",risk:"धोका नोंद",approveH:"3. मानवी मंजुरी",yourName:"तुमचे नाव (ऑडिट लॉगसाठी)",note:"निर्णय नोंद (ऐच्छिक)",approve:"उपाय मंजूर करा",reject:"उपाय नाकारा",memory:"मेमरी आणि ऑडिट लॉग",memoryHint:"मागील तपास आणि निर्णय, स्थानिक SQLite मध्ये. रीस्टार्टनंतरही राहतात.",refresh:"रिफ्रेश",emptyMemory:"अजून तपास नाही. वर एक चालवा, इथे दिसेल.",recorded:"निर्णय ऑडिट लॉगमध्ये नोंदवला. काहीही चालवले नाही — एजंट फक्त वाचतो.",restarts:"रीस्टार्ट"},
  ar:{title:"محقق حوادث K8s",subtitle:"وكيل للقراءة فقط. بيانات تجريبية. يقترح إصلاحًا، والإنسان يوافق، ولا يتم تنفيذ شيء.",badge:"MVP · بيانات تجريبية · غير متصل بمجموعة حقيقية",language:"اللغة",theme:"السمة",pick:"1. اختر حادثة",pickHint:"اختر حادثة واحدة ثم شغّل التحقيق.",investigate:"تحقيق (قراءة فقط)",needPick:"اختر حادثة أولًا — لهذا الزر معطّل.",ready:"جاهز. سيقرأ الوكيل فقط البيانات التجريبية.",result:"2. نتيجة التحقيق",cause:"السبب الجذري",evidence:"الأدلة (من الأحداث/السجلات التجريبية)",fix:"الإصلاح المقترح",risk:"ملاحظة المخاطر",approveH:"3. موافقة الإنسان",yourName:"اسمك (لسجل التدقيق)",note:"ملاحظة القرار (اختياري)",approve:"الموافقة على الإصلاح",reject:"رفض الإصلاح",memory:"الذاكرة وسجل التدقيق",memoryHint:"التحقيقات والقرارات السابقة، محفوظة محليًا في SQLite.",refresh:"تحديث",emptyMemory:"لا تحقيقات بعد. شغّل واحدًا أعلاه وسيظهر هنا.",recorded:"تم تسجيل القرار. لم يتم تنفيذ شيء — الوكيل للقراءة فقط.",restarts:"إعادة تشغيل"},
  ur:{title:"K8s واقعہ تفتیش کار",subtitle:"صرف پڑھنے والا ایجنٹ۔ نمونہ ڈیٹا۔ یہ حل تجویز کرتا ہے، انسان منظور کرتا ہے، کچھ چلایا نہیں جاتا۔",badge:"MVP · نمونہ ڈیٹا · اصل کلسٹر سے منسلک نہیں",language:"زبان",theme:"تھیم",pick:"1. واقعہ منتخب کریں",pickHint:"ایک واقعہ منتخب کریں، پھر تفتیش چلائیں۔",investigate:"تفتیش کریں (صرف پڑھیں)",needPick:"پہلے واقعہ منتخب کریں — اسی لیے یہ بٹن بند ہے۔",ready:"تیار۔ ایجنٹ صرف نمونہ ڈیٹا پڑھے گا۔",result:"2. تفتیش کا نتیجہ",cause:"بنیادی وجہ",evidence:"ثبوت (نمونہ ایونٹس/لاگز سے)",fix:"تجویز کردہ حل",risk:"خطرے کا نوٹ",approveH:"3. انسانی منظوری",yourName:"آپ کا نام (آڈٹ لاگ کے لیے)",note:"فیصلے کا نوٹ (اختیاری)",approve:"حل منظور کریں",reject:"حل مسترد کریں",memory:"میموری اور آڈٹ لاگ",memoryHint:"پچھلی تفتیشات اور فیصلے، مقامی SQLite میں محفوظ۔",refresh:"تازہ کریں",emptyMemory:"ابھی کوئی تفتیش نہیں۔ اوپر ایک چلائیں، یہاں نظر آئے گی۔",recorded:"فیصلہ آڈٹ لاگ میں درج۔ کچھ چلایا نہیں گیا — ایجنٹ صرف پڑھتا ہے۔",restarts:"ری اسٹارٹ"}
};
let lang = "en"; // English default, never auto-switched from device locale
let selectedIncident = null;
let currentInvestigation = null;
const $ = (id) => document.getElementById(id);
const t = (k) => (I18N[lang] && I18N[lang][k]) || I18N.en[k] || k;

function applyI18n() {
  document.querySelectorAll("[data-i18n]").forEach((el) => { el.textContent = t(el.dataset.i18n); });
  document.documentElement.lang = lang;
  document.documentElement.dir = (lang === "ar" || lang === "ur") ? "rtl" : "ltr";
  $("investigate-reason").textContent = selectedIncident ? t("ready") : t("needPick");
}

async function loadIncidents() {
  const res = await fetch("/api/v1/incidents");
  const data = await res.json();
  const box = $("incidents");
  box.innerHTML = "";
  data.incidents.forEach((inc) => {
    const b = document.createElement("button");
    b.className = "incident"; b.type = "button"; b.setAttribute("role", "radio");
    b.setAttribute("aria-checked", "false"); b.dataset.id = inc.id;
    b.innerHTML = "";
    b.append(document.createTextNode(inc.title));
    const meta = document.createElement("span");
    meta.className = "meta";
    meta.textContent = `${inc.namespace} · ${inc.pod} · ${inc.status} · ${inc.restarts} ${t("restarts")}`;
    b.append(meta);
    b.addEventListener("click", () => {
      selectedIncident = inc.id;
      box.querySelectorAll(".incident").forEach((x) =>
        x.setAttribute("aria-checked", String(x.dataset.id === inc.id)));
      $("investigate").disabled = false;
      applyI18n();
    });
    box.append(b);
  });
}

async function investigate() {
  if (!selectedIncident) return;
  const res = await fetch(`/api/v1/incidents/${selectedIncident}/investigate`, {method: "POST"});
  const r = await res.json();
  currentInvestigation = r.investigation_id;
  $("result-panel").hidden = false;
  $("steps").innerHTML = "";
  r.steps.forEach((s) => {
    const li = document.createElement("li");
    const b = document.createElement("b"); b.textContent = s.step.replaceAll("_", " ") + ": ";
    li.append(b, document.createTextNode(s.detail));
    $("steps").append(li);
  });
  $("cause").textContent = r.root_cause;
  $("evidence").textContent = r.evidence.join("\n") || "—";
  $("fix").textContent = r.suggested_fix;
  $("risk").textContent = r.risk;
  $("decision-status").textContent = "";
  $("approve").disabled = false; $("reject").disabled = false;
  $("result-panel").scrollIntoView({behavior: "smooth", block: "start"});
  loadMemory();
}

async function decide(decision) {
  if (!currentInvestigation) return;
  const res = await fetch(`/api/v1/investigations/${currentInvestigation}/decision`, {
    method: "POST", headers: {"Content-Type": "application/json"},
    body: JSON.stringify({decision, note: $("note").value,
                          decided_by: $("decided-by").value || "operator"})
  });
  const r = await res.json();
  $("decision-status").textContent = res.ok ? t("recorded") : (r.error || "Error");
  if (res.ok) { $("approve").disabled = true; $("reject").disabled = true; }
  loadMemory();
}

async function loadMemory() {
  const res = await fetch("/api/v1/memory");
  const data = await res.json();
  const box = $("memory-list");
  box.innerHTML = "";
  if (!data.investigations.length && !data.decisions.length) {
    const p = document.createElement("p"); p.className = "muted";
    p.textContent = t("emptyMemory"); box.append(p); return;
  }
  data.investigations.forEach((i) => {
    const d = document.createElement("div"); d.className = "memory-item";
    d.textContent = `#${i.id} · ${i.incident_id} · ${i.created_at} — ${i.root_cause}`;
    box.append(d);
  });
  data.decisions.forEach((i) => {
    const d = document.createElement("div"); d.className = "memory-item";
    d.textContent = `Decision #${i.id} · investigation ${i.investigation_id} · ${i.decision} · ${i.decided_by} · ${i.created_at}${i.note ? " — " + i.note : ""}`;
    box.append(d);
  });
}

$("lang").addEventListener("change", (e) => { lang = e.target.value; applyI18n(); loadIncidents(); loadMemory(); });
$("theme").addEventListener("change", (e) => { document.documentElement.dataset.theme = e.target.value; });
$("investigate").addEventListener("click", investigate);
$("approve").addEventListener("click", () => decide("approve"));
$("reject").addEventListener("click", () => decide("reject"));
$("refresh-memory").addEventListener("click", loadMemory);
applyI18n(); loadIncidents(); loadMemory();
