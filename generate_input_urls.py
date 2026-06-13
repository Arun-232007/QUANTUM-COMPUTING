import csv
import random
import string

num_urls = 100000  # Number of URLs you want

safe_domains = ["example.com", "mysite.org", "secure.net"]
phish_domains = ["login.evil.com", "bank-fake.net", "malicious.org"]

urls = []
for _ in range(num_urls):
    if random.random() < 0.7:  # 70% safe
        domain = random.choice(safe_domains)
        path = ''.join(random.choices(string.ascii_lowercase + string.digits, k=random.randint(5,15)))
        url = f"https://{domain}/{path}"
    else:  # 30% phishing-looking
        domain = random.choice(phish_domains)
        prefix = ''.join(random.choices(string.ascii_lowercase + string.digits, k=random.randint(3,10)))
        at_sign = "@" if random.random() < 0.5 else ""
        path = ''.join(random.choices(string.ascii_lowercase + string.digits, k=random.randint(3,10)))
        url = f"http://{prefix}{at_sign}{domain}/{path}"
    urls.append(url)

# Save to CSV
with open("input_urls.csv", "w", newline='') as f:
    writer = csv.writer(f)
    for u in urls:
        writer.writerow([u])

print(f"✅ Generated {num_urls} URLs in input_urls.csv")
