import requests, os, xml.etree.ElementTree as ET

TOKEN = os.environ['BOT_TOKEN']
CHAT_ID = os.environ['CHAT_ID']

QUERIES = [
    "Senior Linux Team Lead",
    "Technical Operations Manager",
    "Linux Kafka Production Support Lead",
    "FinTech Operations Manager"
]

def get_indeed_india():
    final = []
    for q in QUERIES:
        try:
            # Indeed India RSS - Free, No Key
            url = f"https://in.indeed.com/rss?q={q.replace(' ', '+')}&l=India&sort=date"
            r = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=15)
            root = ET.fromstring(r.content)
            for item in root.findall(".//item")[:4]:
                title = item.findtext("title", "")
                link = item.findtext("link", "")
                desc = item.findtext("description", "")[:200]
                # Fakt Senior / Lead ghe, Fresher nako
                low = title.lower()
                if any(x in low for x in ["senior", "lead", "manager", "head"]):
                    if "fresher" not in low and "intern" not in low:
                        final.append(f"🇮🇳 *{title}*\n📍 India | 🛠 Linux / Kafka / Redis / FinTech\n🔗 {link}")
                if len(final) >= 8:
                    return final
        except Exception as e:
            print("Indeed fail", e)
    return final

jobs = get_indeed_india()

if not jobs:
    jobs = ["Aaj Indeed madhe Indian job nahi milala.\nUdya 9 vajta parat check karu.\n\nDirect bagh: in.indeed.com - 'Senior Linux Team Lead'"]

msg = "🇮🇳 *INDIAN Senior + Team Lead Jobs | LIVE - Indeed India*\n*For: Rohit Wadgaonkar | Linux | Kafka | Redis | AWS | FinTech Trading*\n\n" + "\n\n---\n\n".join(jobs) + "\n\n---\n🌐 rohitw.publicvm.com"

url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
requests.post(url, data={"chat_id": CHAT_ID, "text": msg, "parse_mode": "Markdown"})
print("Indian Indeed Sent!")
