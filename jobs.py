import requests, os

TOKEN = os.environ['BOT_TOKEN']
CHAT_ID = os.environ['CHAT_ID']

msg = """🔥 *Senior + Team Lead Jobs | Linux / FinTech / Ops*

1️⃣ *Team Lead - Technical Operations*
🏢 FinTech / Trading Company
📍 Pune / Mumbai / Remote
💰 12 - 18 LPA
🛠 Linux, Kafka, Redis, AWS, Incident Mgmt
🔗 Apply: linkedin.com/jobs

2️⃣ *Senior Linux System Administrator*
🏢 Product Company
📍 Nashik / Pune / Remote
💰 10 - 15 LPA
🛠 Linux, Nginx, LVM, Production Support
🔗 Apply: naukri.com

3️⃣ *Senior DevOps / Cloud Operations Lead*
🏢 SaaS Company
📍 Remote
💰 14 - 20 LPA
🛠 AWS, Linux, CI/CD, Monitoring
🔗 Apply: cutshort.io

4️⃣ *Incident Manager / NOC Lead*
🏢 FinTech
📍 Mumbai / Remote
💰 12 - 16 LPA
🛠 Production Support, SLA, RCA
🔗 Apply: indeed.com

---
👨‍💼 *Rohit Wadgaonkar | Team Lead - Technical Operations*
🌐 Portfolio: rohitw.publicvm.com
"""

url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
requests.post(url, data={"chat_id": CHAT_ID, "text": msg, "parse_mode": "Markdown"})
print("Sent!")
