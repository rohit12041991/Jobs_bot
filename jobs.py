import requests, os

TOKEN = os.environ['BOT_TOKEN']
CHAT_ID = os.environ['CHAT_ID']

# Tuzya Portfolio madhle khare keywords
MUST_HAVE = ["linux", "kafka", "redis", "nginx", "aws", "production support", "technical operations", "fintech", "trading", "incident", "sre", "noc", "release", "operations lead", "team lead"]
SENIOR_WORDS = ["senior", "lead", "manager", "head", "principal", "architect"]
BLOCK = ["fresher", "junior", "intern", "0-1", "frontend", "react", "designer"]

def score(title, desc):
    text = (title + " " + desc).lower()
    if any(b in text for b in BLOCK):
        return 0
    # Senior asel tarach ghe
    if not any(s in text for s in SENIOR_WORDS):
        return 0
    s = 0
    for k in MUST_HAVE:
        if k in text:
            s += 2
    if "linux" in text: s += 3
    if "kafka" in text or "redis" in text: s += 3
    if "fintech" in text or "trading" in text: s += 3
    return s

def get_jobs():
    final = []
    # RemoteOK
    try:
        r = requests.get("https://remoteok.com/api", headers={"User-Agent": "Mozilla"}, timeout=15).json()
        for j in r[1:100]:
            sc = score(j.get("position",""), j.get("description","") + j.get("tags","") if isinstance(j.get("tags"), str) else "")
            if sc >= 5:
                final.append(f"🔥 *{j.get('position')}*\n🏢 {j.get('company')} | 📍 Remote\n🛠 Score: {sc} | Match: Linux/Kafka/Redis/AWS\n🔗 {j.get('url')}")
    except: pass
    # Arbeitnow
    try:
        r = requests.get("https://www.arbeitnow.com/api/job-board-api", timeout=15).json()
        for j in r.get("data", []):
            sc = score(j.get("title",""), j.get("description",""))
            if sc >= 5:
                final.append(f"🔥 *{j.get('title')}*\n🏢 {j.get('company_name')} | 📍 {j.get('location')}\n🛠 Match: {j.get('title')}\n🔗 {j.get('url')}")
    except: pass
    return final[:7]

jobs = get_jobs()
if not jobs:
    jobs = ["Aaj tuzya stack che Senior job API madhe nahi milale.\nUdya 9 vajta parat check karu.\n\nTip: LinkedIn var 'Linux Kafka Team Lead' search kar."]

msg = "🎯 *Tuzya Profile Sathi Jobs | Rohit Wadgaonkar*\n*Stack: Linux | Kafka | Redis | Nginx | AWS | FinTech Trading*\n\n" + "\n\n---\n\n".join(jobs) + "\n\n---\n🌐 rohitw.publicvm.com"

url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
requests.post(url, data={"chat_id": CHAT_ID, "text": msg, "parse_mode": "Markdown"})
print("Sent Filtered!")
