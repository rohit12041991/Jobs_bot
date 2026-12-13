
import requests, os, random

TOKEN = os.environ['BOT_TOKEN']
CHAT_ID = os.environ['CHAT_ID']

def get_live_jobs():
    jobs = []
    # 1. RemoteOK - Live Remote Jobs
    try:
        r = requests.get("https://remoteok.com/api", headers={"User-Agent": "Mozilla"}, timeout=15).json()
        for j in r[1:50]:
            title = j.get("position","").lower()
            if any(k in title for k in ["linux","devops","operations","team lead","senior","sre","cloud","fintech"]):
                jobs.append(f"🔥 *{j.get('position')}*\n🏢 {j.get('company')}\n📍 Remote | 💰 {j.get('salary_min','-')}-{j.get('salary_max','-')}\n🔗 {j.get('url')}")
            if len(jobs) >= 4:
                break
    except: pass

    # 2. Arbeitnow - Live Jobs
    try:
        r = requests.get("https://www.arbeitnow.com/api/job-board-api", timeout=15).json()
        for j in r.get("data", [])[:50]:
            title = j.get("title","").lower()
            if any(k in title for k in ["linux","devops","operations","team lead","senior","sre"]):
                jobs.append(f"🔥 *{j.get('title')}*\n🏢 {j.get('company_name')}\n📍 {j.get('location')}\n🔗 {j.get('url')}")
            if len(jobs) >= 7:
                break
    except: pass
    return jobs

live = get_live_jobs()
if not live:
    live = ["Aaj API madhe job nahi milala, udya parat try karu."]

msg = "🔥 *LIVE Senior + Team Lead Jobs | Aajche Khare Jobs*\n\n" + "\n\n---\n\n".join(live[:7]) + "\n\n---\n👨‍💼 *Rohit Wadgaonkar | Team Lead - Technical Operations*\n🌐 rohitw.publicvm.com"

url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
requests.post(url, data={"chat_id": CHAT_ID, "text": msg, "parse_mode": "Markdown"})
print("Live Sent!")
