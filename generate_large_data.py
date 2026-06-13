import csv
import random
import string

# ---------- Configuration ----------
total_urls = 100_000  # total URLs / dataset samples
chunk_size = 10_000   # write in chunks to avoid memory issues

safe_domains = ["example.com", "mysite.org", "secure.net"]
phish_domains = ["login.evil.com", "bank-fake.net", "malicious.org"]

# ---------- Generate input_urls.csv ----------
with open("input_urls.csv", "w", newline='') as f:
    writer = csv.writer(f)
    for start in range(0, total_urls, chunk_size):
        for _ in range(min(chunk_size, total_urls - start)):
            if random.random() < 0.7:
                domain = random.choice(safe_domains)
                path = ''.join(random.choices(string.ascii_lowercase + string.digits, k=random.randint(5,15)))
                url = f"https://{domain}/{path}"
            else:
                domain = random.choice(phish_domains)
                prefix = ''.join(random.choices(string.ascii_lowercase + string.digits, k=random.randint(3,10)))
                at_sign = "@" if random.random() < 0.5 else ""
                path = ''.join(random.choices(string.ascii_lowercase + string.digits, k=random.randint(3,10)))
                url = f"http://{prefix}{at_sign}{domain}/{path}"
            writer.writerow([url])
print(f"✅ Generated input_urls.csv with {total_urls} URLs")

# ---------- Generate dataset.csv ----------
with open("dataset.csv", "w", newline='') as f:
    writer = csv.writer(f)
    writer.writerow(["length", "has_at", "num_dots", "https", "label"])  # header
    for start in range(0, total_urls, chunk_size):
        for _ in range(min(chunk_size, total_urls - start)):
            if random.random() < 0.7:
                domain = random.choice(safe_domains)
                path = ''.join(random.choices(string.ascii_lowercase + string.digits, k=random.randint(5,15)))
                url = f"https://{domain}/{path}"
                label = 0
            else:
                domain = random.choice(phish_domains)
                prefix = ''.join(random.choices(string.ascii_lowercase + string.digits, k=random.randint(3,10)))
                at_sign = "@" if random.random() < 0.5 else ""
                path = ''.join(random.choices(string.ascii_lowercase + string.digits, k=random.randint(3,10)))
                url = f"http://{prefix}{at_sign}{domain}/{path}"
                label = 1
            length = len(url)
            has_at = 1 if "@" in url else 0
            num_dots = url.count(".")
            https = 1 if url.startswith("https") else 0
            writer.writerow([length, has_at, num_dots, https, label])
print(f"✅ Generated dataset.csv with {total_urls} samples")